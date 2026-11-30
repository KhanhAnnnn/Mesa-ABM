"""Tests for V1.2 FastAPI Mobility, Observation, A* Path, and Movement Journal endpoints."""

from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_v12_mobility_endpoints() -> None:
    cfg = client.get("/api/v1/simulation/default-config").json()
    cfg["num_agents"] = 20
    cfg["grid_width"] = 8
    cfg["grid_height"] = 8
    cfg["simulation_steps"] = 15
    cfg["mobility"]["mobility_enabled"] = True
    cfg["mobility"]["observation_radius"] = 4

    r_init = client.post("/api/v1/simulation/initialize", json=cfg)
    assert r_init.status_code == 200
    snap = r_init.json()
    assert snap["mobility_metrics"]["mobility_enabled"] is True

    for _ in range(5):
        client.post("/api/v1/simulation/step")

    assert client.get("/api/v1/mobility/status").status_code == 200
    assert client.get("/api/v1/mobility/metrics").json()["mobility_enabled"] is True
    assert len(client.get("/api/v1/mobility/history").json()["history"]) == 6
    assert len(client.get("/api/v1/network/history").json()["history"]) == 6

    first_id = snap["agents"][0]["agent_id"]
    assert client.get(f"/api/v1/agents/{first_id}/mobility").status_code == 200
    assert client.get(f"/api/v1/agents/{first_id}/observation").status_code == 200
    assert client.get(f"/api/v1/agents/{first_id}/path").status_code == 200
    assert client.get(f"/api/v1/agents/{first_id}/movements").status_code == 200
    assert client.get(f"/api/v1/agents/{first_id}/search-memory").status_code == 200

    mov_res = client.get("/api/v1/movements?limit=10")
    assert mov_res.status_code == 200
    assert client.get("/api/v1/export/movements").status_code == 200

    # Mobility comparison endpoint (2 runs for fast test)
    cmp_res = client.post(
        "/api/v1/experiments/run-mobility-comparison",
        json={"num_runs": 1, "base_config": cfg},
    )
    assert cmp_res.status_code == 200
    assert len(cmp_res.json()["batches"]) == 6
