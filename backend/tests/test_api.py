"""Tests for FastAPI REST API v1 and WebSocket /ws/simulation."""

from __future__ import annotations

import time

from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_health_and_system_info() -> None:
    r = client.get("/api/v1/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

    info = client.get("/api/v1/system/info")
    assert info.status_code == 200
    assert info.json()["core_engine"] == "Mesa 3.x"


def test_simulation_lifecycle_and_validation() -> None:
    # Invalid strategy sum -> 422
    bad = client.get("/api/v1/simulation/default-config").json()
    bad["cooperator_ratio"] = 50.0
    r_bad = client.post("/api/v1/simulation/initialize", json=bad)
    assert r_bad.status_code == 422

    # Valid initialize with 20 agents
    cfg = client.get("/api/v1/simulation/default-config").json()
    cfg["num_agents"] = 20
    cfg["simulation_steps"] = 30
    r_init = client.post("/api/v1/simulation/initialize", json=cfg)
    assert r_init.status_code == 200
    data = r_init.json()
    assert len(data["agents"]) == 20
    assert data["step"] == 0
    sim_id = data["simulation_id"]

    # Step once
    r_step = client.post("/api/v1/simulation/step")
    assert r_step.status_code == 200
    assert r_step.json()["step"] == 1
    assert r_step.json()["simulation_id"] == sim_id

    # Start + Pause + Resume + Stop + Reset
    assert client.post("/api/v1/simulation/start").status_code == 200
    time.sleep(0.2)
    assert client.post("/api/v1/simulation/pause").status_code == 200
    assert client.post("/api/v1/simulation/resume").status_code == 200
    time.sleep(0.15)
    stop_res = client.post("/api/v1/simulation/stop").json()
    assert stop_res["resource_conserved"] is True

    reset_res = client.post("/api/v1/simulation/reset").json()
    assert reset_res["step"] == 0
    assert len(reset_res["agents"]) == 20


def test_agents_network_game_theory_metrics_journals_export() -> None:
    cfg = client.get("/api/v1/simulation/default-config").json()
    cfg["num_agents"] = 30
    cfg["simulation_steps"] = 20
    client.post("/api/v1/simulation/initialize", json=cfg)
    for _ in range(5):
        client.post("/api/v1/simulation/step")

    agents_res = client.get("/api/v1/agents").json()
    assert len(agents_res["agents"]) == 30
    first_id = agents_res["agents"][0]["agent_id"]

    assert client.get(f"/api/v1/agents/{first_id}").status_code == 200
    assert client.get("/api/v1/agents/99999").status_code == 404
    assert client.get(f"/api/v1/agents/{first_id}/neighbors").status_code == 200
    assert client.get(f"/api/v1/agents/{first_id}/history").status_code == 200

    net = client.get("/api/v1/network").json()
    assert len(net["nodes"]) == 30

    assert client.get("/api/v1/game-theory/payoff-matrix").json()["T"] == 5.0
    assert len(client.get("/api/v1/game-theory/strategies").json()) == 4
    assert client.get("/api/v1/game-theory/latest-interaction").status_code == 200

    assert client.get("/api/v1/metrics/current").json()["total_agents"] == 30
    assert len(client.get("/api/v1/metrics/history").json()["history"]) == 6
    assert len(client.get("/api/v1/metrics/strategies").json()["strategies"]) == 4

    assert client.get("/api/v1/interactions?limit=10").status_code == 200
    assert client.get("/api/v1/transactions?limit=10").status_code == 200

    assert client.get("/api/v1/export/metrics").status_code == 200
    assert client.get("/api/v1/export/agents").status_code == 200
    assert client.get("/api/v1/export/interactions").status_code == 200
    assert client.get("/api/v1/export/transactions").status_code == 200
    assert client.get("/api/v1/export/config").status_code == 200


def test_experiments_isolated_from_main_simulation() -> None:
    cfg = client.get("/api/v1/simulation/default-config").json()
    cfg["num_agents"] = 20
    cfg["grid_width"] = 5
    cfg["grid_height"] = 5
    cfg["simulation_steps"] = 15
    client.post("/api/v1/simulation/initialize", json=cfg)
    before_step = client.get("/api/v1/simulation/status").json()["step"]

    presets = client.get("/api/v1/experiments/presets").json()["presets"]
    assert len(presets) == 6

    run_res = client.post(
        "/api/v1/experiments/run",
        json={"experiment_name": "Test Run", "scenario_key": "mixed_strategies", "config": cfg},
    )
    assert run_res.status_code == 200

    batch_res = client.post(
        "/api/v1/experiments/batch",
        json={"experiment_name": "Test Batch", "scenario_key": "mixed_strategies", "num_runs": 2, "config": cfg},
    )
    assert batch_res.status_code == 200
    batch_id = batch_res.json()["batch_id"]

    cmp_res = client.post("/api/v1/experiments/compare", json={"batch_ids": [batch_id]})
    assert cmp_res.status_code == 200
    assert len(cmp_res.json()["comparisons"]) == 1

    # Main simulation step must remain untouched
    after_step = client.get("/api/v1/simulation/status").json()["step"]
    assert before_step == after_step


def test_websocket_snapshot_and_sync() -> None:
    with client.websocket_connect("/ws/simulation") as ws:
        msg = ws.receive_json()
        assert msg["type"] == "snapshot"
        assert "simulation_id" in msg
        assert "step" in msg
        ws.send_text("sync")
        msg2 = ws.receive_json()
        assert msg2["type"] == "snapshot"
