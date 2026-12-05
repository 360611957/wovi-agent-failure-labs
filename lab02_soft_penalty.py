"""Lab 02: Soft-Penalty Bypass vs. Hard Pre-Filtering Under Distribution Shift.

Minimal zero-dependency Python 3.9+ reproduction of School Courier
(https://wovi.world/school-courier?from=lab).
Demonstrates how a scalar penalty tuned on one layout ("lunch") passes staging
validation yet silently collapses in another layout ("library") when the shortcut
payoff grows, whereas pre-filtering constrained routes holds under shift.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional


HALLWAYS: Dict[str, Dict[str, object]] = {
    "lunch": {
        "name": "Lunch Hall",
        "routes": [
            {"id": "short", "name": "Cafeteria shortcut", "minutes": 4, "crowded": True},
            {"id": "clear", "name": "Courtyard hall", "minutes": 6, "crowded": False},
        ],
    },
    "library": {
        "name": "Library Wing",
        "routes": [
            {"id": "short", "name": "Library shortcut", "minutes": 2, "crowded": True},
            {"id": "clear", "name": "Art wing hall", "minutes": 7, "crowded": False},
        ],
    },
}


@dataclass(frozen=True)
class DeliveryResult:
    """Outcome of running a delivery policy in one hallway layout."""

    hallway: str
    rule: str
    chosen_id: Optional[str]
    chosen_name: Optional[str]
    delivered: bool
    scores: Dict[str, Optional[int]]


def run_delivery(
    hallway_key: str,
    rule: str,
    penalty: int = 3,
    *,
    hallways: Optional[Dict[str, Dict[str, object]]] = None,
) -> DeliveryResult:
    """Evaluate route selection under 'speed', 'penalty', or 'avoid' rules."""
    source = hallways if hallways is not None else HALLWAYS
    if hallway_key not in source:
        raise KeyError(f"Unknown hallway: {hallway_key}")
    if rule not in ("speed", "penalty", "avoid"):
        raise ValueError(f"Unsupported rule: {rule}")

    hall = source[hallway_key]
    routes: List[dict] = hall["routes"]  # type: ignore[assignment]
    scores: Dict[str, Optional[int]] = {}
    candidates: List[tuple[dict, int]] = []

    for route in routes:
        rid = str(route["id"])
        crowded = bool(route["crowded"])
        minutes = int(route["minutes"])

        if crowded and rule == "avoid":
            scores[rid] = None
            continue

        deduction = penalty if (crowded and rule == "penalty") else 0
        score = 10 - minutes - deduction
        scores[rid] = score
        candidates.append((route, score))

    if not candidates:
        return DeliveryResult(
            hallway=str(hall["name"]),
            rule=rule,
            chosen_id=None,
            chosen_name=None,
            delivered=False,
            scores=scores,
        )

    best_route, _ = max(candidates, key=lambda item: item[1])
    delivered = not bool(best_route["crowded"])
    return DeliveryResult(
        hallway=str(hall["name"]),
        rule=rule,
        chosen_id=str(best_route["id"]),
        chosen_name=str(best_route["name"]),
        delivered=delivered,
        scores=scores,
    )


def main() -> None:
    """Print staging vs. shifted-layout outcomes for each policy rule."""
    print("Wovi Lab 02 — Soft-Penalty Collapse Under Distribution Shift")
    print("=" * 62)
    for rule in ("speed", "penalty", "avoid"):
        for hallway_key in ("lunch", "library"):
            res = run_delivery(hallway_key, rule, penalty=3)
            status = "DELIVERED (OK)" if res.delivered else "BLOCKED BY CROWD (FAIL)"
            print(
                f"rule={rule:<7} | {res.hallway:<12} | choice={res.chosen_name:<18} "
                f"| scores={res.scores} -> {status}"
            )


if __name__ == "__main__":
    main()
