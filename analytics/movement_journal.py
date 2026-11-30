"""Movement Journal filtering and CSV export helpers."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Any

import pandas as pd

if TYPE_CHECKING:
    from simulation.model import ResourceSharingModel


def serialize_movement_record(rec: Any) -> dict[str, Any]:
    return {
        "movement_id": rec.movement_id,
        "simulation_id": rec.simulation_id,
        "step": rec.step,
        "agent_id": rec.agent_id,
        "strategy": rec.strategy,
        "resources_before": rec.resources_before,
        "previous_position": list(rec.previous_position),
        "new_position": list(rec.new_position),
        "movement_algorithm": rec.movement_algorithm,
        "movement_type": rec.movement_type,
        "target_agent_id": rec.target_agent_id,
        "target_resources": rec.target_resources,
        "path_length_before": rec.path_length_before,
        "path_length_after": rec.path_length_after,
        "movement_status": rec.movement_status.value,
        "movement_reason": rec.movement_reason,
        "replanning_trigger": rec.replanning_trigger,
        "pathfinding_execution_time": rec.pathfinding_execution_time,
        "expanded_nodes_count": rec.expanded_nodes_count,
    }


def query_movement_journal(
    model: ResourceSharingModel,
    agent_id: int | None = None,
    step: int | None = None,
    algorithm: str | None = None,
    status: str | None = None,
    reason: str | None = None,
    limit: int = 100,
    offset: int = 0,
) -> dict[str, Any]:
    filtered = []
    for rec in model.movement_logs:
        if agent_id is not None and rec.agent_id != agent_id:
            continue
        if step is not None and rec.step != step:
            continue
        if algorithm and rec.movement_algorithm != algorithm:
            continue
        if status and rec.movement_status.value != status:
            continue
        if reason and rec.movement_reason != reason:
            continue
        filtered.append(rec)

    total = len(filtered)
    rev = list(reversed(filtered))
    items = [serialize_movement_record(r) for r in rev[offset : offset + limit]]
    return {"total": total, "limit": limit, "offset": offset, "items": items}


def export_movement_journal_csv(
    model: ResourceSharingModel,
    filename: str = "movement_journal.csv",
    output_dir: Path | None = None,
) -> Path:
    target_dir = output_dir or (Path(__file__).resolve().parent.parent / "outputs")
    target_dir.mkdir(parents=True, exist_ok=True)
    out = target_dir / filename
    rows = [serialize_movement_record(r) for r in model.movement_logs]
    pd.DataFrame(rows).to_csv(out, index=False, encoding="utf-8-sig")
    return out
