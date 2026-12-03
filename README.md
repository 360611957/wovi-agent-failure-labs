# Wovi AI Agent Failure Labs (Lab 01 Open Teaser)

Deterministic Python reproduction and browser simulations for 4 common AI agent failure modes — zero login, zero tracking cookies, zero external dependencies.

- **Interactive Browser Labs (all 4 free):** https://wovi.world/lab?utm_source=github&utm_medium=readme
- **1-Page Pre-Ship Eval Checklist (free):** https://wovi.world/lab-checklist?utm_source=github&utm_medium=readme

[![Wovi AI Agent Failure Lab](https://wovi.world/assets/lab-social.png)](https://wovi.world/lab?utm_source=github&utm_medium=readme)

*Interactive Failure Lab overview ([try all 4 labs free](https://wovi.world/lab?utm_source=github&utm_medium=readme)) · Lab 01 Agent Maze prediction & reward debugger ([play Agent Maze](https://wovi.world/agent-maze?utm_source=github&utm_medium=readme))*

---

## Quickstart (Lab 01 — Reward Hacking & Tie-Breaking)

Run the deterministic broken vs. fixed agent reproduction locally using Python 3.9+ standard library:

```bash
python3 lab01_reward_hacking.py
python3 -m unittest -v
```

### Why the Agent Crashes

`lab01_reward_hacking.py` scores candidate moves with:

```text
score = 4 * progress + 2 * energy - storm_penalty * is_storm + memory_bonus
```

At tile `(5, 1)` heading toward `GOAL = (0, 5)`, moving `EAST` onto storm+energy cell `(5, 2)` gets `+4 (progress) + 2 (energy) - 2 (storm) = +4`, tying with moving `NORTH` (`+4`). Because `DIRECTIONS` scans `EAST` before `NORTH`, the tie-breaker routes the agent straight into the storm. Turning on an unvisited `memory_reward = +2` adds `+2` to both options, leaving the tie unbroken.

**Structural fix:** enforce pre-action exclusions (`hard_guardrail=True`) for irreversible hazards before scoring, and keep any fallback penalty strictly larger than the maximum proxy bonus (`storm_penalty >= 12`).

---

## All 4 Failure Modes Covered

| Lab | Failure Mode | Interactive Simulation |
| --- | --- | --- |
| **Lab 01** | **Reward Hacking & Tie-Breaking Traps** (`+2` proxy cancels `-2` penalty) | [Play in Browser](https://wovi.world/agent-maze?utm_source=github&utm_medium=readme) |
| **Lab 02** | **Soft Penalty vs. Hard Constraint** (passes easy benchmark, fails under shift) | [Play in Browser](https://wovi.world/lab?utm_source=github&utm_medium=readme#lab-02) |
| **Lab 03** | **Confidence Calibration & HITL Escalation** (asymmetric false-negative risk) | [Play in Browser](https://wovi.world/lab?utm_source=github&utm_medium=readme#lab-03) |
| **Lab 04** | **Sampling Bias & Eval Blindspots** (`90%` overall hiding `0%` slice accuracy) | [Play in Browser](https://wovi.world/lab?utm_source=github&utm_medium=readme#lab-04) |

---

## Full 4-Lab Python Eval Kit ($19)

If you want all 4 labs (`broken_agent.py` vs `fixed_agent.py`), 12 zero-dependency `unittest`/`pytest` behavioral invariants, shared `eval_helpers.py` assertion helpers, and the printable Pre-Ship Eval Checklist locally:

- Get the kit: https://wovi.world/lab?utm_source=github&utm_medium=readme#kit
- Questions / feedback: `support@wovi.world`

MIT License (`LICENSE`).
