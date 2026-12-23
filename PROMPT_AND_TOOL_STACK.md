# 4 Anti-Hallucination Prompt Guardrails & The $0 Multi-Tool AI Stack

Interactive zero-code prompt workbench & 32-tool comparison radar:
- **Use AI Workbench (Zero-Code Prompt Simulator):** https://wovi.world/use-ai?utm_source=github&utm_medium=prompt_guide
- **Curated AI Tools & $0 Alternatives Radar (32 Tools + 30s Matcher):** https://wovi.world/ai-tools?utm_source=github&utm_medium=prompt_guide
- **Full $0 Specialist & Offline AI Stack Guide:** https://wovi.world/free-local-ai-alternatives?utm_source=github&utm_medium=prompt_guide
- **Zero-Terminal Local AI Runners (LM Studio vs. Ollama vs. Jan.ai):** https://wovi.world/lm-studio-vs-ollama-vs-jan?utm_source=github&utm_medium=prompt_guide
- **Office AI Stack (Notion AI vs. NotebookLM vs. Claude & Gamma):** https://wovi.world/notion-ai-vs-notebooklm-vs-claude?utm_source=github&utm_medium=prompt_guide

---

## 1. The $0 Multi-Tool Specialist Routing Table

Instead of paying $95–$110/month across five overlapping cloud chatbots (and scattering private files across five servers), route each workflow to its specialist:

| Daily Workflow | $0 Cloud Specialist | $0 100% Offline Local Alternative | Key Failure Mode to Guard |
| --- | --- | --- | --- |
| **Natural writing, editing & 1-file HTML widgets** | **Claude Free** (+ **DeepSeek** overflow) | **LM Studio** or **Jan.ai** (no-code GUI) | Wholesale rewrites erase your voice unless given few-shot samples |
| **Studying 20+ PDFs, contracts & textbooks** | **Google NotebookLM ($0)** | **Open WebUI** + **Ollama** Local RAG | Refuses outside web speculation by design |
| **Live web search & peer-reviewed papers** | **Perplexity Free** + **Consensus** | Download verified PDFs -> local RAG | Always click numbered footnotes to filter thin SEO blogs |
| **Confidential meeting & lecture transcription** | NotebookLM Audio Import | **Whisper** (`MacWhisper` / `Vibe`) | Enable local speaker diarization if multi-speaker labels matter |
| **Private image generation (no public gallery)** | ChatGPT Free daily tier | **FLUX.1 Schnell** (`Draw Things`) | Midjourney Basic/Standard galleries are public by default |

---

## 1b. Laptop RAM → Offline Quantized Model Sizing (`Q4_K_M`)

Always leave ~4 GB of RAM free for macOS/Windows and your browser tabs. Use 4-bit quantized `Q4_K_M` weights (~97% of full accuracy at ~30% of raw memory size). Full runner comparison (`LM Studio` vs. `Jan.ai` vs. `Ollama + Open WebUI`): https://wovi.world/lm-studio-vs-ollama-vs-jan?utm_source=github&utm_medium=prompt_guide

| Your Laptop RAM | Safe Model Size | Download Size (`Q4_K_M`) | Recommended Open-Weight Models | Smooth Offline Workflows |
| --- | --- | --- | --- | --- |
| **8 GB RAM** | `3B – 4B` | `~2.0 – 2.6 GB` | `Llama 3.2 3B`, `Qwen 2.5 3B`, `Gemma 2 2B` | Email polishing, bullet briefs, private rewriting, quick translation |
| **16 GB RAM** | `7B – 8B` | `~4.5 – 5.2 GB` | `Qwen 2.5 7B`, `Llama 3.1 8B`, `Mistral 7B` | Contract checks, Excel formulas, Python scripts + local Whisper audio |
| **24 – 32 GB+ RAM** | `14B – 32B` | `~9.0 – 19.5 GB` | `Qwen 2.5 14B / 32B`, `DeepSeek-R1 Distill 14B` | Multi-step logic, local repo refactoring, long-document synthesis |

---

## 2. Four Structural Prompt Guardrails (Model-Agnostic)

### Guardrail A — Flip the Script ("Interview Me First")
Stop models from guessing 15 unstated assumptions on complex plans:

```text
Goal: [2-sentence objective]
Starting Point & Constraints: [Current skill/tools, weekly time/budget, out-of-scope items]

Step 1 (STOP HERE FIRST):
Ask me the 4 most important clarifying questions whose answers would completely change your recommendation. Wait for my answers before generating the plan.
```

### Guardrail B — Open-Book RAG Evidence Lock
Eliminate fabricated contract clauses, fake paper DOIs, and invented statistics:

```text
Answer STRICTLY using facts inside <source>...</source>.
1. Do NOT supplement missing figures from outside industry norms or training memory.
2. End every factual claim with [Section — Verbatim Quote: "..."].
3. If the answer is not in <source>, output:
   "NOT SPECIFIED IN DOCUMENT" + the exact follow-up question to ask.

<source>
[Paste reference text]
</source>
```

### Guardrail C — Few-Shot Surgical Diff Editor (De-AI Your Prose)
Keep your own sentence rhythm instead of robotic brochure clichés:

```text
<my_voice_samples>
1. "[2–3 sentences you genuinely wrote]"
2. "[Another short paragraph in your natural voice]"
</my_voice_samples>

Act as a surgical line editor — keep >=80% of my original words and concrete nouns intact.
Ban clichés ("delve", "tapestry", "crucial", "fast-paced landscape", "testament", "moreover").
Output the trimmed draft + 3 bullets: [What was cut -> Why].
```

### Guardrail D — Safe Non-Coder Automation (`--dry-run` + Zero PII)
- **Spreadsheets:** Never paste thousands of customer emails or ask LLMs to sum rows mentally. Paste **column headers + 3 synthetic rows** and request exact Excel/Sheets formulas + a 1-cell reconciliation check.
- **Local file scripts (Cursor / Claude Code / ChatGPT):** Require a **read-only input folder**, write outputs to a separate folder with `_2/_3` collision suffixes, read secrets from environment variables, and default to `--dry-run` preview before `--apply`.
