"""Optional Resource Search Memory independent of Tit-for-Tat Opponent Memory."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class SearchMemoryEntry:
    """Tracks resource-seeking outcomes with a specific target agent."""

    successful_requests: int = 0
    failed_requests: int = 0
    consecutive_refusals: int = 0
    last_interaction_step: int | None = None
    last_successful_transfer_step: int | None = None
    avoid_until_step: int | None = None


@dataclass
class SearchMemory:
    """Per-agent memory of resource-seeking successes and refusals."""

    entries: dict[int, SearchMemoryEntry] = field(default_factory=dict)

    def is_avoided(self, target_id: int, current_step: int) -> bool:
        entry = self.entries.get(target_id)
        if entry is None or entry.avoid_until_step is None:
            return False
        return current_step < entry.avoid_until_step

    def record_success(self, target_id: int, step: int) -> None:
        entry = self.entries.setdefault(target_id, SearchMemoryEntry())
        entry.successful_requests += 1
        entry.consecutive_refusals = 0
        entry.last_interaction_step = step
        entry.last_successful_transfer_step = step
        entry.avoid_until_step = None

    def record_refusal(
        self,
        target_id: int,
        step: int,
        failed_request_limit: int,
        cooldown_steps: int,
    ) -> None:
        entry = self.entries.setdefault(target_id, SearchMemoryEntry())
        entry.failed_requests += 1
        entry.consecutive_refusals += 1
        entry.last_interaction_step = step
        if entry.consecutive_refusals >= failed_request_limit:
            entry.avoid_until_step = step + cooldown_steps

    def to_dict(self) -> dict[int, dict[str, int | None]]:
        return {
            tid: {
                "successful_requests": e.successful_requests,
                "failed_requests": e.failed_requests,
                "consecutive_refusals": e.consecutive_refusals,
                "last_interaction_step": e.last_interaction_step,
                "last_successful_transfer_step": e.last_successful_transfer_step,
                "avoid_until_step": e.avoid_until_step,
            }
            for tid, e in sorted(self.entries.items())
        }
