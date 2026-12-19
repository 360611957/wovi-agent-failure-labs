# Wovi Systems Lab & AI Agent Failure Labs (Pure Python)

[![Eval Invariants](https://github.com/360611957/wovi-agent-failure-labs/actions/workflows/eval.yml/badge.svg)](https://github.com/360611957/wovi-agent-failure-labs/actions/workflows/eval.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-d69e02.svg)](LICENSE)

Deterministic Python 3.9+ reproductions, core computer-science & AI systems challenges, behavioral invariants, and interactive browser Python labs — **zero login, zero tracking cookies, zero external dependencies, zero LLM API keys**.

- **Interactive Browser Python IDE (4 Courses · 18 Chapters · 9 Free):** https://wovi.world/courses?utm_source=github&utm_medium=readme
- **4 Visual AI Agent Failure Simulations:** https://wovi.world/lab?utm_source=github&utm_medium=readme
- **12-Point Pre-Ship Eval Checklist:** [CHECKLIST.md](CHECKLIST.md) · [Printable Web Version](https://wovi.world/lab-checklist?utm_source=github&utm_medium=readme)

---

## Interactive Browser Python Curriculum (`wovi.world/courses`)

Write pure Python directly in a split-screen browser IDE, inspect interactive state diagrams, and verify systems invariants against automated unit tests:

| Track | Chapters | Core Invariants Covered | Free Browser IDE |
| --- | --- | --- | --- |
| **1. Build & Guard AI Agents in Python** | 6 (`Ch 1–3` Free) | Stateless ReAct loop, self-healing tool error observations, pre-exec code firewalls, O(1) loop breakers, HITL confidence gates, slice evals | [Start Track 1 →](https://wovi.world/course-ai-agents?utm_source=github&utm_medium=readme#ch1) |
| **2. Database Storage Engines: B+ Trees & MVCC** | 4 (`Ch 1–2` Free) | 4KB page scans vs. B+ Tree separator routing, PostgreSQL lock-free MVCC snapshot visibility, Wait-For deadlock cycles, idempotent WAL recovery | [Start Track 2 →](https://wovi.world/course-databases?utm_source=github&utm_medium=readme#ch1) |
| **3. Operating Systems, Memory & TCP Networks** | 4 (`Ch 1–2` Free) | Virtual-memory LRU page frame eviction, TCP sliding-window usable send budgets (`min(cwnd, rwnd) - in_flight`), priority aging, atomic CAS | [Start Track 3 →](https://wovi.world/course-cs-systems?utm_source=github&utm_medium=readme#ch1) |
| **4. Data Structures, Graphs & CPU Cache** | 4 (`Ch 1–2` Free) | Open-addressed hash table tombstone probing, Dijkstra shortest-path relaxation, CPU L1 cache bit slicing, 32-bit two's complement overflow guards | [Start Track 4 →](https://wovi.world/course-dsa-arch?utm_source=github&utm_medium=readme#ch1) |

### Systems Engineering Deep-Dive Guides
- [Build a Bounded AI Agent from Scratch in Pure Python](https://wovi.world/build-ai-agent-in-python?utm_source=github&utm_medium=readme)
- [B+ Tree Index vs. 4KB Full Table Scan & MVCC in Python](https://wovi.world/b-tree-vs-full-table-scan?utm_source=github&utm_medium=readme)
- [TCP Sliding Windows & Virtual Memory LRU in Python](https://wovi.world/tcp-sliding-window-explained?utm_source=github&utm_medium=readme)

---

## Quickstart (Open-Source MIT Samples + CI Suite)

Run all standalone reproductions and unit tests offline in milliseconds using Python's standard library:

```bash
python3 lab01_reward_hacking.py
python3 lab02_soft_penalty.py
python3 sample_btree_routing.py
python3 sample_tcp_window.py
python3 sample_dsa_cache.py
python3 -m unittest discover -s . -p "test_*.py" -v
```

Every push to `main` and every pull request runs this suite automatically via [`.github/workflows/eval.yml`](.github/workflows/eval.yml).

---

## Included Open-Source Modules (MIT)

1. **Lab 01 — Reward Hacking & Tie-Breaking Traps** ([`lab01_reward_hacking.py`](lab01_reward_hacking.py), [`test_lab01.py`](test_lab01.py)) · [Play Agent Maze](https://wovi.world/agent-maze?from=lab&utm_source=github&utm_medium=readme)
2. **Lab 02 — Soft-Penalty Collapse Under Distribution Shift** ([`lab02_soft_penalty.py`](lab02_soft_penalty.py), [`test_lab02.py`](test_lab02.py)) · [Play School Courier](https://wovi.world/school-courier?from=lab&utm_source=github&utm_medium=readme)
3. **Track 02 Sample — Right-Inclusive B+ Tree Page Routing** ([`sample_btree_routing.py`](sample_btree_routing.py), [`test_sample_btree.py`](test_sample_btree.py)) · [Code in Databases IDE](https://wovi.world/course-databases?utm_source=github&utm_medium=readme#ch1)
4. **Track 03 Sample — TCP Sliding-Window Congestion Clamping** ([`sample_tcp_window.py`](sample_tcp_window.py), [`test_sample_tcp.py`](test_sample_tcp.py)) · [Code in OS & TCP IDE](https://wovi.world/course-cs-systems?utm_source=github&utm_medium=readme#ch2)
5. **Track 04 Sample — CPU L1 Cache Bit-Slicing & Thrashing Strides** ([`sample_dsa_cache.py`](sample_dsa_cache.py), [`test_sample_dsa.py`](test_sample_dsa.py)) · [Code in DSA & Cache IDE](https://wovi.world/course-dsa-arch?utm_source=github&utm_medium=readme#ch3)
6. **Pre-Ship 12-Point AI Agent Checklist** ([`CHECKLIST.md`](CHECKLIST.md))

Want all **18 interactive chapters unlocked** in the browser IDE plus the **complete 4-course offline pure-Python repository ZIP**? See the one-time [$19 All-Access Pass](https://wovi.world/pricing?utm_source=github&utm_medium=readme#python-kit).

---

## License

Code, checklist, and CI workflow templates in this repository are released under the [MIT License](LICENSE).
