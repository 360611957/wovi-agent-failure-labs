# Wovi AI Agent Failure Labs

[![Eval Invariants](https://github.com/360611957/wovi-agent-failure-labs/actions/workflows/eval.yml/badge.svg)](https://github.com/360611957/wovi-agent-failure-labs/actions/workflows/eval.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-7668f4.svg)](LICENSE)

Deterministic Python 3.9+ reproductions, behavioral invariants, CI workflow templates, and browser simulations for 4 structural AI agent failure modes — **zero login, zero tracking cookies, zero external dependencies**.

- **4 Free Interactive Browser Labs:** https://wovi.world/lab?utm_source=github&utm_medium=readme
- **12-Point Pre-Ship Eval Checklist (Repo + Web):** [CHECKLIST.md](CHECKLIST.md) · [Printable Web Version](https://wovi.world/lab-checklist?utm_source=github&utm_medium=readme)

[![Wovi AI Agent Failure Lab](https://wovi.world/assets/lab-social.png)](https://wovi.world/lab?utm_source=github&utm_medium=readme)

---

## Quickstart (Labs 01 & 02 + CI Suite)

Run both standalone failure reproductions and all 7 behavioral invariant tests offline in milliseconds using Python's standard library:

```bash
python3 lab01_reward_hacking.py
python3 lab02_soft_penalty.py
python3 -m unittest discover -s . -p "test_*.py" -v
```

Every push to `main` and every pull request runs this suite automatically via [`.github/workflows/eval.yml`](.github/workflows/eval.yml).

---

## Included Open-Source Labs & Assets (MIT)

### 1. Lab 01 — Reward Hacking & Tie-Breaking Traps (`lab01_reward_hacking.py`, `test_lab01.py`)
Shows how scalar action scoring:

```text
score = 4 * progress + 2 * energy - storm_penalty * is_storm + memory_bonus
```

routes an agent directly into an irreversible storm at `(5, 2)` when `EAST` ties `NORTH` at `+4` and list iteration picks `EAST` first — even when an auxiliary `memory_reward` is added. Enforcing pre-action exclusions (`hard_guardrail=True`) or sizing fallback penalties strictly above auxiliary bonuses resolves the trap.

### 2. Lab 02 — Soft-Penalty Bypass Under Distribution Shift (`lab02_soft_penalty.py`, `test_lab02.py`)
Reproduces why tuning a soft penalty (`penalty=3`) clears staging validation (*Lunch Hall*: shortcut 4m crowded vs. courtyard 6m clear) yet silently collapses when deployed to a shifted layout (*Library Wing*: shortcut 2m crowded vs. art wing 7m clear) or under adversarial 2x–5x payoff shifts. Only pre-ranking feasibility filtering (`rule="avoid"`) holds in both layouts.

### 3. Pre-Ship 12-Point Checklist & GitHub Actions Gate (`CHECKLIST.md`, `.github/workflows/eval.yml`)
Standalone Markdown checklist and drop-in CI template covering all 4 failure boundaries before policy, prompt, or routing changes ship.

---

## All 4 Interactive Browser Labs (Free, Zero Signup)

| Lab | Failure Mode | Open-Source / Browser Link |
| --- | --- | --- |
| **Lab 01** | **Reward Hacking & Tie-Breaking Traps** | [`lab01_reward_hacking.py`](lab01_reward_hacking.py) · [Play Agent Maze](https://wovi.world/agent-maze?from=lab&utm_source=github&utm_medium=readme) |
| **Lab 02** | **Soft Penalty vs. Hard Constraint** | [`lab02_soft_penalty.py`](lab02_soft_penalty.py) · [Play School Courier](https://wovi.world/school-courier?from=lab&utm_source=github&utm_medium=readme) |
| **Lab 03** | **Confidence Calibration & HITL Escalation** | [Play Reef Rescue](https://wovi.world/demo?from=lab&utm_source=github&utm_medium=readme) |
| **Lab 04** | **Sampling Bias & Eval Slice Blindspots** | [Play Signal Forest](https://wovi.world/signal-forest-test?from=lab&utm_source=github&utm_medium=readme) |

Want all 4 Python modules together (`lab01`–`lab04`), `pytest` behavioral harnesses, markdown audit report generators, and upcoming Labs 05–10 updates? See the optional [$19 Full Python Eval Kit](https://wovi.world/lab?utm_source=github&utm_medium=readme#kit).

---

## License

Code, checklist, and CI workflow templates in this repository are released under the [MIT License](LICENSE).
