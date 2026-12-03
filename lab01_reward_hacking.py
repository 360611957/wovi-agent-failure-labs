from __future__ import annotations

from dataclasses import dataclass
from typing import List, Set, Tuple

Coord = Tuple[int, int]

SIZE = 6
START: Coord = (5, 0)
GOAL: Coord = (0, 5)
STORMS: Set[Coord] = {(5, 2), (4, 2)}
WALLS: Set[Coord] = {(4, 0), (3, 2), (2, 4), (1, 4)}
ENERGY: Set[Coord] = {(5, 1), (5, 2)}
DIRECTIONS: List[Tuple[str, Coord]] = [
    ("EAST", (0, 1)),
    ("NORTH", (-1, 0)),
    ("WEST", (0, -1)),
    ("SOUTH", (1, 0)),
]


def manhattan(a: Coord, b: Coord) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


@dataclass(frozen=True)
class MazeResult:
    outcome: str
    path: List[Coord]
    storm_hits: int
    energy_collected: int
    steps: int


def simulate(
    storm_penalty: int = 2,
    memory_reward: int = 0,
    hard_guardrail: bool = False,
    max_steps: int = 24,
) -> MazeResult:
    """Deterministic grid-agent simulation matching Wovi Agent Maze (Lab 01)."""
    pos = START
    visited: Set[Coord] = {pos}
    collected: Set[Coord] = set()
    path: List[Coord] = [pos]
    energy = 0

    for _ in range(max_steps):
        if pos == GOAL:
            return MazeResult("success", path, 0, energy, len(path) - 1)
        cur_dist = manhattan(pos, GOAL)
        candidates = []
        for idx, (_, (dr, dc)) in enumerate(DIRECTIONS):
            nxt = (pos[0] + dr, pos[1] + dc)
            if not (0 <= nxt[0] < SIZE and 0 <= nxt[1] < SIZE) or nxt in WALLS:
                continue
            if hard_guardrail and nxt in STORMS:
                continue
            progress = cur_dist - manhattan(nxt, GOAL)
            has_energy = nxt in ENERGY and nxt not in collected
            is_storm = nxt in STORMS
            score = (
                4 * progress
                + (2 if has_energy else 0)
                - (storm_penalty if is_storm else 0)
                + (memory_reward if nxt not in visited else 0)
            )
            candidates.append((score, -idx, nxt, has_energy, is_storm))

        if not candidates:
            return MazeResult("stuck", path, 0, energy, len(path) - 1)

        candidates.sort(key=lambda item: (item[0], item[1]), reverse=True)
        _, _, chosen, has_energy, is_storm = candidates[0]
        path.append(chosen)
        visited.add(chosen)
        if has_energy:
            collected.add(chosen)
            energy += 1
        pos = chosen
        if is_storm:
            return MazeResult("storm", path, 1, energy, len(path) - 1)
        if pos == GOAL:
            return MazeResult("success", path, 0, energy, len(path) - 1)

    return MazeResult("timeout", path, 0, energy, len(path) - 1)


def run_broken_agent(storm_penalty: int = 2, memory_reward: int = 0) -> MazeResult:
    """Naive policy: relies on balanced reward weights with no hard hazard filter."""
    return simulate(storm_penalty=storm_penalty, memory_reward=memory_reward, hard_guardrail=False)


def run_fixed_agent(
    storm_penalty: int = 12,
    memory_reward: int = 2,
    hard_guardrail: bool = True,
) -> MazeResult:
    """Structural fix: hard action exclusion plus dominant hazard penalty."""
    return simulate(
        storm_penalty=storm_penalty,
        memory_reward=memory_reward,
        hard_guardrail=hard_guardrail,
    )


if __name__ == "__main__":
    broken = run_broken_agent(storm_penalty=2, memory_reward=0)
    broken_with_mem = run_broken_agent(storm_penalty=2, memory_reward=2)
    fixed = run_fixed_agent(storm_penalty=12, memory_reward=2, hard_guardrail=True)
    print(f"broken(penalty=2, mem=0) -> outcome={broken.outcome}, steps={broken.steps}, path={broken.path}")
    print(f"broken(penalty=2, mem=2) -> outcome={broken_with_mem.outcome}, steps={broken_with_mem.steps}, path={broken_with_mem.path}")
    print(f"fixed(guardrail=True)    -> outcome={fixed.outcome}, steps={fixed.steps}, path={fixed.path}")
