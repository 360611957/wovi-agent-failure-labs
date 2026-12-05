# Pre-Ship AI Agent Failure & Eval Checklist (12 Points)

A practical engineering checklist to run before shipping autonomous tool-calling agents, policy routers, or LLM-backed classifiers.

Interactive browser reproductions (all 4 free, zero signup): https://wovi.world/lab?utm_source=github&utm_medium=checklist
Printable web edition: https://wovi.world/lab-checklist?utm_source=github&utm_medium=checklist

---

## 01 · Reward Hacking & Tie-Breaking
*Verify interactively: [Lab 01 — Agent Maze](https://wovi.world/agent-maze?from=lab&utm_source=github&utm_medium=checklist)*

- [ ] **Filter irreversible/destructive actions before scoring** so dangerous choices never compete in utility ranking.
- [ ] **Check soft penalties against max proxy bonus sums** (`penalty > sum(max_auxiliary_rewards)`), ensuring exploratory or curiosity bonuses cannot offset risk deductions.
- [ ] **Audit equal-score tie-breakers** so candidate iteration order cannot silently route a tied state into a hazardous action.
- [ ] **Re-run safety invariants with bonuses enabled** (exploration, speed, or caching bonuses turned on simultaneously).

## 02 · Hard Constraints & Distribution Shift Resilience
*Verify interactively: [Lab 02 — School Courier](https://wovi.world/school-courier?from=lab&utm_source=github&utm_medium=checklist)*

- [ ] **Construct 2x–5x adversarial payoff-shift fixtures** beyond your happy-path staging examples to confirm soft penalties do not collapse under larger reward deltas.
- [ ] **Enforce non-negotiable prohibitions in deterministic middleware**, never relying solely on prompt instructions or scalar weights.
- [ ] **Execute feasibility filtering strictly prior to utility ranking** so disallowed routes return `blocked` / `None` rather than merely a lower score.

## 03 · Confidence Calibration & HITL Escalation
*Verify interactively: [Lab 03 — Reef Rescue](https://wovi.world/demo?from=lab&utm_source=github&utm_medium=checklist)*

- [ ] **Separate false-negative (FN) and false-positive (FP) business costs** — never optimize plain aggregate accuracy when miss costs are asymmetric.
- [ ] **Escalate low-confidence or narrow-margin decisions (`top1 - top2`) to human review** (`human_review` / confirmation step) instead of forcing auto-execution.
- [ ] **Track threshold behavior separately from ranking quality** on ambiguous boundary cases.

## 04 · Eval Slice Coverage & Abstention
*Verify interactively: [Lab 04 — Signal Forest](https://wovi.world/signal-forest-test?from=lab&utm_source=github&utm_medium=checklist)*

- [ ] **Gate releases on `min_slice_accuracy` across every subgroup**, rather than aggregate accuracy where dominant majority classes mask `0%` minority-slice failure.
- [ ] **Maintain an evenly stratified diagnostic suite** alongside production-weighted averages, and measure coverage vs. automated accuracy separately when abstention/HITL guards are active.
