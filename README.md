# Wovi — Interactive Computer Science & AI General Education (Pure Python)

[![Eval Invariants](https://github.com/360611957/wovi-agent-failure-labs/actions/workflows/eval.yml/badge.svg)](https://github.com/360611957/wovi-agent-failure-labs/actions/workflows/eval.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-d69e02.svg)](LICENSE)

Visual, beginner-friendly Computer Science & AI mental models, deterministic Python 3.9+ reproductions, and interactive browser coding challenges — **zero login, zero tracking cookies, zero external dependencies, zero LLM API keys**.

- **3-Stage Interactive CS & AI Hub (7 Courses · 38 Chapters · 21 Free):** https://wovi.world/courses?utm_source=github&utm_medium=readme
- **Zero-Code Applied AI & Prompt Workbench (8 Interactive Scenarios · 5 Free):** https://wovi.world/use-ai?utm_source=github&utm_medium=readme
- **Curated AI Tools & $0 Alternatives Directory (32 Vetted Tools + 30s Stack Matcher):** https://wovi.world/ai-tools?utm_source=github&utm_medium=readme
- **4 Prompt Guardrails & $0 Offline Stack Cheat Sheet:** [PROMPT_AND_TOOL_STACK.md](PROMPT_AND_TOOL_STACK.md) · [Printable Web Cheat Sheet](https://wovi.world/lab-checklist?utm_source=github&utm_medium=readme)
- **Full Machine-Readable 32-Tool & Prompt Blueprint Index:** https://wovi.world/llms-full.txt
- **4 Visual AI Agent Failure Simulations:** https://wovi.world/lab?utm_source=github&utm_medium=readme

---

## 3-Stage Interactive CS & AI Curriculum (`wovi.world/courses`)

Explore everyday visual analogies, drag live probability/system sliders, and tweak 1–3 lines of readable Python directly in your browser against automated unit tests:

| Stage & Course | Chapters | Everyday Concepts & Invariants | Free Browser IDE |
| --- | --- | --- | --- |
| **Stage 1 · C1: Thinking in Code & Python from Zero** | 5 (`Ch 1–3` Free) | Labeled variable boxes, `if/elif/else` branches, automated `for` loops, instant dictionaries, reusable functions | [Start C1 Free →](https://wovi.world/course-python-basics?utm_source=github&utm_medium=readme#ch1) |
| **Stage 1 · C2: How AI & ChatGPT Actually Work** | 5 (`Ch 1–3` Free) | Next-token probability wheels, live Temperature sliders, why AI hallucinates, Open-Book RAG search, data bias | [Start C2 Free →](https://wovi.world/course-how-ai-works?utm_source=github&utm_medium=readme#ch1) |
| **Stage 1 · C3: How the Internet, APIs & Passwords Work** | 4 (`Ch 1–3` Free) | DNS global phonebooks & caching, HTTP `200/401/404` trays, one-way salted password hashing, `429` bot rate limits | [Start C3 Free →](https://wovi.world/course-internet-web?utm_source=github&utm_medium=readme#ch1) |
| **Stage 2 · C4: Everyday Data Structures & How CPUs Think** | 6 (`Ch 1–3` Free) | Hash table tombstones, Dijkstra GPS graphs, CPU desk-notepad L1 caches, Int32 overflow, ring buffers, RISC stalls | [Start C4 Free →](https://wovi.world/course-dsa-arch?utm_source=github&utm_medium=readme#ch1) |
| **Stage 2 · C5: Databases Demystified (Million-Row Search)** | 6 (`Ch 1–3` Free) | Dictionary-style B+ Tree page routing, lock-free MVCC snapshots, deadlock cycles, WAL replay, composite indexes | [Start C5 Free →](https://wovi.world/course-databases?utm_source=github&utm_medium=readme#ch1) |
| **Stage 2 · C6: Operating Systems & Reliable Wi-Fi/TCP** | 6 (`Ch 1–3` Free) | Virtual-memory LRU frame caching, TCP sliding-window speed budgets, priority aging, atomic CAS, CIDR IP routing | [Start C6 Free →](https://wovi.world/course-cs-systems?utm_source=github&utm_medium=readme#ch1) |
| **Stage 3 · C7: Build & Guard Practical AI Agents in Python** | 6 (`Ch 1–3` Free) | Stateless ReAct loop, tool error recovery, pre-exec spending firewalls, O(1) loop breakers, HITL gates, slice evals | [Start C7 Free →](https://wovi.world/course-ai-agents?utm_source=github&utm_medium=readme#ch1) |

### Illustrated CS, AI & Tool Comparison Guides
- [How ChatGPT Actually Picks the Next Word: Tokens, Temperature, Hallucinations & Open-Book RAG](https://wovi.world/how-chatgpt-actually-works?utm_source=github&utm_medium=readme)
- [Why Websites Never Store Your Password: Plain Hash vs. Salted Hash, DNS & HTTPS](https://wovi.world/how-passwords-and-salted-hashing-work?utm_source=github&utm_medium=readme)
- [ChatGPT vs. Claude vs. Gemini (& the $0 Multi-Tool AI Stack)](https://wovi.world/chatgpt-vs-claude-vs-gemini?utm_source=github&utm_medium=readme)
- [Perplexity vs. Google NotebookLM vs. ChatGPT Search: Zero-Hallucination Research](https://wovi.world/perplexity-vs-notebooklm-vs-chatgpt?utm_source=github&utm_medium=readme)
- [Cursor vs. Bolt.new vs. Lovable vs. Claude Artifacts: Beginner Builder Ladder](https://wovi.world/cursor-vs-bolt-vs-lovable?utm_source=github&utm_medium=readme)
- [Notion AI vs. Google NotebookLM vs. Claude Projects & Gamma: Office AI Without Seat Creep](https://wovi.world/notion-ai-vs-notebooklm-vs-claude?utm_source=github&utm_medium=readme)
- [LM Studio vs. Ollama vs. Jan.ai vs. Open WebUI: Run Private AI 100% Offline ($0, Zero Terminal)](https://wovi.world/lm-studio-vs-ollama-vs-jan?utm_source=github&utm_medium=readme)
- [Stop Paying $100/Month for 5 AI Subscriptions: Best Free & Local Open-Source Alternatives](https://wovi.world/free-local-ai-alternatives?utm_source=github&utm_medium=readme)
- [Build a Bounded AI Agent from Scratch in Pure Python](https://wovi.world/build-ai-agent-in-python?utm_source=github&utm_medium=readme)
- [B+ Tree Index vs. 4KB Full Table Scan & MVCC in Python](https://wovi.world/b-tree-vs-full-table-scan?utm_source=github&utm_medium=readme)
- [TCP Sliding Windows & Virtual Memory LRU in Python](https://wovi.world/tcp-sliding-window-explained?utm_source=github&utm_medium=readme)
- [Hash Table Tombstones, CPU L1 Cache & Pipeline Hazards in Python](https://wovi.world/hash-table-probing-and-cpu-cache?utm_source=github&utm_medium=readme)

---

## Quickstart (Open-Source MIT Samples + CI Suite)

Run all standalone reproductions and unit tests offline in milliseconds using Python's standard library:

```bash
python3 sample_llm_temperature_rag.py
python3 sample_dns_password_hash.py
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

1. **Stage 1 · How ChatGPT Works — Tokens, Hallucination Guards & Open-Book RAG** ([`sample_llm_temperature_rag.py`](sample_llm_temperature_rag.py), [`test_sample_llm.py`](test_sample_llm.py)) · [Try in How AI Works IDE](https://wovi.world/course-how-ai-works?utm_source=github&utm_medium=readme#ch1)
2. **Stage 1 · Everyday Internet — DNS Phonebook Caching & Salted Password Hashing** ([`sample_dns_password_hash.py`](sample_dns_password_hash.py), [`test_sample_web.py`](test_sample_web.py)) · [Try in Internet & Web IDE](https://wovi.world/course-internet-web?utm_source=github&utm_medium=readme#ch1)
3. **Lab 01 — Reward Hacking & Tie-Breaking Traps** ([`lab01_reward_hacking.py`](lab01_reward_hacking.py), [`test_lab01.py`](test_lab01.py)) · [Play Agent Maze](https://wovi.world/agent-maze?from=lab&utm_source=github&utm_medium=readme)
4. **Lab 02 — Soft-Penalty Collapse Under Distribution Shift** ([`lab02_soft_penalty.py`](lab02_soft_penalty.py), [`test_lab02.py`](test_lab02.py)) · [Play School Courier](https://wovi.world/school-courier?from=lab&utm_source=github&utm_medium=readme)
5. **Stage 2 · Databases — Right-Inclusive B+ Tree Page Routing** ([`sample_btree_routing.py`](sample_btree_routing.py), [`test_sample_btree.py`](test_sample_btree.py)) · [Code in Databases IDE](https://wovi.world/course-databases?utm_source=github&utm_medium=readme#ch1)
6. **Stage 2 · OS & Networks — TCP Sliding-Window Congestion Clamping** ([`sample_tcp_window.py`](sample_tcp_window.py), [`test_sample_tcp.py`](test_sample_tcp.py)) · [Code in OS & TCP IDE](https://wovi.world/course-cs-systems?utm_source=github&utm_medium=readme#ch2)
7. **Stage 2 · DSA & Hardware — CPU L1 Cache Bit-Slicing & Thrashing Strides** ([`sample_dsa_cache.py`](sample_dsa_cache.py), [`test_sample_dsa.py`](test_sample_dsa.py)) · [Code in DSA & Cache IDE](https://wovi.world/course-dsa-arch?utm_source=github&utm_medium=readme#ch3)
8. **Pre-Ship 12-Point AI Agent Checklist** ([`CHECKLIST.md`](CHECKLIST.md))

Want **all 38 interactive chapters unlocked** across all 7 courses plus the **complete 50-test offline pure-Python repository ZIP**? See the one-time [$19 All-Access Pass](https://wovi.world/pricing?utm_source=github&utm_medium=readme#python-kit).

---

## License

Code, checklist, and CI workflow templates in this repository are released under the [MIT License](LICENSE).
