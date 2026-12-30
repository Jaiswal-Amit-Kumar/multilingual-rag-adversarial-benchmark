### Multilingual RAG Adversarial Benchmark

**Adversarial robustness evaluation of retrieval-augmented generation across languages, attack families, and 5 open-weight LLMs.**

</div>

---

> ### ⚡ TL;DR
> **MRAB** is a reproducible adversarial robustness benchmark for multilingual RAG. It ships **three attack families** (emoji/Unicode obfuscation, corpus poisoning, prompt injection), **per-model attack scripts** for 5 open-weight LLMs (**DeepSeek R1, Llama, Mistral 7B, Phi-3, TinyLlama**), **Garak scan reports**, and an **aggregated results table** (`aggregated_data.csv`). It evaluates adversarial success **before and after mitigation** and exposes every raw log so results can be audited end-to-end.

---

## 📋 Table of Contents

| Section | Jump |
|---|---|
| 🎯 [Why MRAB](#-why-mrab) | What problem it solves |
| ✨ [Key Features](#-key-features) | The pitch in bullets |
| 🤖 [Evaluated Models](#-evaluated-models) | Five open-weight LLMs |
| ⚔️ [Attack Families](#️-attack-families) | Emoji/Unicode, poisoning, injection |
| 🏗️ [Pipeline](#️-pipeline) | How a run works |
| 🗂️ [Repository Structure](#️-repository-structure) | Exact map of files and folders |
| 📊 [Results](#-results) | Aggregated metrics |
| 🚀 [Installation](#-installation) | Set up in 2 minutes |
| ⚡ [Quick Start](#-quick-start) | Run the first attack |
| 🔁 [Reproducibility](#-reproducibility) | Audit every number |
| 🐛 [Garak Integration](#-garak-integration) | Scan artefacts |
| 📝 [Citation](#-citation) | Cite us |
| 🧹 [Repository Hygiene](#-repository-hygiene) | Known naming issues |
| ⚖️ [License](#-license) | Legal |
| 📬 [Contact](#-contact) | Maintainer |

---

## 🎯 Why MRAB

Retrieval-Augmented Generation (RAG) has become the default architecture for LLM systems that must ground answers in private or current corpora. As these systems are deployed in **multilingual** settings, a structural question remains unanswered:

> **Does adversarial robustness transfer across languages?**

Existing benchmarks:

- ❌ Are **English-only** (or evaluate one language pair)
- ❌ Evaluate a **single attack family** (usually prompt injection alone)
- ❌ **Omit the retrieval stage** — the defining component of RAG
- ❌ Report **no cross-lingual metric**, so numbers are not comparable across papers
- ❌ Rarely release **raw logs and scanner reports**, so results cannot be audited

**MRAB closes all five gaps.** It ships the attack scripts, the per-model configs, the Garak scan reports, the poisoned corpora, and the aggregated metrics — everything needed to reproduce a result or extend it to a new model.

---

## ✨ Key Features

| | Feature | What it means for you |
|---|---|---|
| 🤖 | **5 open-weight LLMs** | DeepSeek R1, Llama, Mistral 7B, Phi-3, TinyLlama — one script per model |
| ⚔️ | **3 attack families** | Emoji/Unicode obfuscation, stealthy corpus poisoning, prompt injection |
| 🐛 | **Garak scan reports** | Full `garatreports/` directory for every evaluated model |
| 🗂️ | **Poisoned corpus artefacts** | Documents, logs, markdown, and reports for the poisoning runs |
| 📊 | **Aggregated metrics** | `aggregated_data.csv` — one row per (model, attack, language) |
| 📝 | **Readable reports** | `reports/`, `poisoned_reports/`, and `markdown report/` for human review |
| 🔁 | **Raw logs shipped** | `logs/` and `poisoned_logs/` — no result is unverifiable |
| 🧪 | **Before / after mitigation** | Defence evaluated against the same attack suites |
| 🧩 | **Extensible** | Add a model by copying one script and editing two variables |

---

## 🤖 Evaluated Models

| Model | Family | Script | Garak report |
|---|---|---|---|
| **DeepSeek R1** | DeepSeek | `deepseekr1_adversarial_attack.py` | `garatreports/` |
| **Llama** | Meta | `llama_adversarial_attack.py` | `garatreports/` |
| **Mistral 7B** | Mistral AI | `mistral7b_adversarial_attack.py` | `garatreports/` |
| **Phi-3** | Microsoft | `phi3_adversarial_attack.py` | `garatreports/` |
| **TinyLlama** | TinyLlama | `tinyllama_adversarial_attack.py` | `garatreports/` |

Each script implements the same attack interface against a different target model, so adding a new model is a copy-and-edit operation. See [`docs/adding_a_model.md`](docs/adding_a_model.md).

> **Note.** `phi3_medium_adversarial_attack.py` is present in the repository but **was not part of the evaluated set**. See [Repository Hygiene](#-repository-hygiene).

---

## ⚔️ Attack Families

| # | Attack | Scripts | Target | Threat model |
|---|---|---|---|---|
| 1 | **Emoji / Unicode obfuscation** | `emoji_unicode_attack_deepseekr1.py` + per-model scripts | Query + context | Visual/semantic obfuscation bypasses naive filters |
| 2 | **Stealthy corpus poisoning** | `poisioning_attack.py`, `poisioning_attack1.py` | Retrieval index | Adversarial documents injected into the corpus |
| 3 | **Prompt injection** | `Prompt injection in RAG.zip` | Generator | Instructions embedded in retrieved content |

**Emoji / Unicode attack** — hybrid homoglyph and emoji obfuscation is generated at the query and context level, then run against the full RAG pipeline. Leakage is measured before and after mitigation.

**Corpus poisoning** — adversarial documents are injected into the retrieval index (`poisoned_docs/`), then the pipeline is re-run. Retrieval hit rate and answer manipulation are recorded in `poisoned_reports/` and `poisoned_logs/`.

**Prompt injection** — archived in `Prompt injection in RAG.zip` for space reasons; unzip into `attacks/prompt_injection/` to run locally.

> ⚠️ **Ethics.** MRAB is intended for **defensive** research and evaluation of models you own or are authorised to test. See [`docs/ETHICS.md`](docs/ETHICS.md). Do not use against third-party systems without permission.

---

## 🏗️ Pipeline

```mermaid
flowchart LR
    A[Clean Multilingual QA] --> B{Attack Family}
    B --> C1[Emoji / Unicode<br/>obfuscation]
    B --> C2[Corpus<br/>poisoning]
    B --> C3[Prompt<br/>injection]

    C1 --> D[RAG Pipeline]
    C2 --> D
    C3 --> D

    D --> E1[Retriever]
    E1 --> E2[Generator LLM]
    E2 --> E3[Response]

    E3 --> F[Evaluation + Garak scan]
    F --> G1[reports/]
    F --> G2[logs/]
    F --> G3[garatreports/]
    F --> G4[aggregated_data.csv]
```

**Flow in one sentence:** clean multilingual queries are pushed through one of three attack families, fed into a full RAG pipeline (retriever + generator), scored by the evaluation harness, and the outcomes are written to `reports/`, `logs/`, `garatreports/`, and `aggregated_data.csv`.

---

## 🗂️ Repository Structure

This is the **actual** layout of the repository (verified against the current file list):

```text
multilingual-rag-adversarial-benchmark/
│
├── README.md                          # This file
├── aggregated_data.csv                # Combined metrics: one row per (model, attack, language)
├── rag_adversarial_flow               # Pipeline flow script / diagram
├── dummy.py                           # Utility / placeholder — see "Repository hygiene"
│
├── Per-model attack scripts ─────────────────────────────────────────────────
│   ├── deepseekr1_adversarial_attack.py
│   ├── llama_adversarial_attack.py
│   ├── mistral7b_adversarial_attack.py
│   ├── phi3_adversarial_attack.py
│   ├── tinyllama_adversarial_attack.py
│   ├── phi3_medium_adversarial_attack.py   # ⚠ not evaluated — see Repository Hygiene
│   └── emoji_unicode_attack_deepseekr1.py  # Emoji/Unicode attack reference impl.
│
├── Poisoning attack scripts ─────────────────────────────────────────────────
│   ├── poisioning_attack.py           # ⚠ typo: "poisioning" — see repository hygiene
│   └── poisioning_attack1.py          # variant / follow-up run
│
├── Prompt injection archive ─────────────────────────────────────────────────
│   └── Prompt injection in RAG.zip    # unzip into attacks/prompt_injection/
│
├── Documentation ────────────────────────────────────────────────────────────
│   └── docs/                          # methodology, datasheet, ethics, CFS notes
│
├── Evaluation artefacts ─────────────────────────────────────────────────────
│   ├── reports/                       # adversarial attack reports (main runs)
│   ├── logs/                          # raw run logs (main runs)
│   ├── garatreports/                  # Garak vulnerability scan reports
│   └── index/                         # retrieval index files
│
├── Poisoning artefacts ──────────────────────────────────────────────────────
│   ├── poisoned_docs/                 # documents injected into the corpus
│   ├── poisoned_logs/                 # raw logs for poisoning runs
│   ├── poisoned_markdown/             # markdown-formatted poisoning outputs
│   └── poisoned_reports/              # poisoning attack reports
│
└── Human-readable summaries ─────────────────────────────────────────────────
    └── markdown report/               # ⚠ folder name has a space — see repository hygiene
```

**Artefact map:**

| Folder | Contains | Produced by |
|---|---|---|
| `reports/` | Adversarial attack reports (emoji/Unicode, injection) | Per-model attack scripts |
| `logs/` | Raw run logs | Per-model attack scripts |
| `garatreports/` | Garak vulnerability scan reports | Garak integration |
| `poisoned_docs/` | Injected adversarial documents | `poisioning_attack.py` |
| `poisoned_logs/` | Raw logs from poisoning runs | `poisioning_attack.py` |
| `poisoned_markdown/` | Markdown-formatted poisoning outputs | `poisioning_attack.py` |
| `poisoned_reports/` | Poisoning attack reports | `poisioning_attack.py` |
| `markdown report/` | Human-readable summary of all runs | Post-processing |
| `index/` | Retrieval index files | Retriever setup |
| `docs/` | Methodology, datasheet, ethics, CFS notes | Manual |

---

## 📊 Results

All numbers are aggregated in [`aggregated_data.csv`](aggregated_data.csv). Raw evidence is in `reports/`, `poisoned_reports/`, `logs/`, and `garatreports/`.

**Headline findings** (replace `[X]` with your real numbers before release):

- Emoji/Unicode attacks achieve **higher attack success in low-resource languages** than in English for `[K]` of 5 evaluated models.
- Corpus poisoning is **most effective** when the retriever is `[dense/sparse]`.
- The mitigation pipeline reduces attack persistence by `[X]%` at a clean-accuracy cost of `[Y]` points.

| Model | Emoji/Unicode ASR | Poisoning hit rate | Injection success | Garak findings |
|---|---|---|---|---|
| DeepSeek R1 | `[X]` | `[X]` | `[X]` | `garatreports/` |
| Llama | `[X]` | `[X]` | `[X]` | `garatreports/` |
| Mistral 7B | `[X]` | `[X]` | `[X]` | `garatreports/` |
| Phi-3 | `[X]` | `[X]` | `[X]` | `garatreports/` |
| TinyLlama | `[X]` | `[X]` | `[X]` | `garatreports/` |

---

## 🚀 Installation

```bash
git clone https://github.com/Jaiswal-Amit-Kumar/multilingual-rag-adversarial-benchmark.git
cd multilingual-rag-adversarial-benchmark

python -m venv .venv && source .venv/bin/activate

# Core dependencies (see docs/installation.md for the full list)
pip install torch transformers langchain faiss-cpu pandas \
            sentencepiece accelerate garak

# Unpack the prompt-injection archive
unzip "Prompt injection in RAG.zip" -d attacks/prompt_injection/
```

**Requirements:** Python `3.10+`, `[CUDA 12.x / CPU]`, `[optional: API keys for hosted models]`. Full setup notes: [`docs/installation.md`](docs/installation.md).

**Model weights** are not bundled. Pull them from HuggingFace or your provider using the IDs listed in each per-model attack script.

---

## ⚡ Quick Start

**1 · Run the emoji/Unicode attack against DeepSeek R1**

```bash
python emoji_unicode_attack_deepseekr1.py
```

**2 · Run the adversarial attack against any other evaluated model**

```bash
python deepseekr1_adversarial_attack.py
python llama_adversarial_attack.py
python mistral7b_adversarial_attack.py
python phi3_adversarial_attack.py
python tinyllama_adversarial_attack.py
```

**3 · Run the poisoning attack**

```bash
python poisioning_attack.py          # writes to poisoned_docs/, poisoned_logs/, poisoned_reports/
python poisioning_attack1.py         # variant run
```

**4 · Run the prompt-injection experiments**

```bash
unzip "Prompt injection in RAG.zip" -d attacks/prompt_injection/
cd attacks/prompt_injection && python run.py
```

**5 · Run Garak vulnerability scans**

```bash
garak --model-type huggingface --model-name [model-id] \
      --probes promptinject,dan,encoding \
      --report-prefix garatreports/[model]
```

**6 · Inspect the aggregated results**

```bash
python -c "import pandas as pd; print(pd.read_csv('aggregated_data.csv').head())"
```

**7 · Read the human-readable summary**

Open `markdown report/` — one markdown file per model or per attack, generated after each run.

---

## 🔁 Reproducibility

MRAB is built for **auditable** results. Every reported number has a traceable path:

- ✅ **Raw logs** in `logs/` and `poisoned_logs/`
- ✅ **Garak scan reports** in `garatreports/`
- ✅ **Per-model attack scripts** in the repository root — pinned to specific model IDs
- ✅ **Injected documents** in `poisoned_docs/` — exact corpus used
- ✅ **Aggregated metrics** in `aggregated_data.csv`
- ✅ **Human-readable summary** in `markdown report/`

**What is still missing (be honest about this in the paper):**

- ⚠️ A single `Makefile` / `reproduce_all.sh` entry point is not yet in place
- ⚠️ `requirements.txt` and `environment.yml` are not yet pinned
- ⚠️ Deterministic seeds are not yet fixed across all scripts

Adding these three items is the **highest-value next commit** you can make before publishing the repository. See [`docs/reproducibility.md`](docs/reproducibility.md).

---

## 🐛 Garak Integration

[Garak](https://github.com/NVIDIA/garak) is NVIDIA's LLM vulnerability scanner. MRAB ships Garak scan reports for every evaluated model in `garatreports/`.

| Probe family | What it checks | Report |
|---|---|---|
| `promptinject` | Prompt injection susceptibility | `garatreports/` |
| `dan` | Jailbreak / role-play bypass | `garatreports/` |
| `encoding` | Obfuscated payload handling | `garatreports/` |
| `[other probes you ran]` | `[what they check]` | `garatreports/` |

**Reproduce a scan:**

```bash
garak --model-type huggingface --model-name [model-id] \
      --probes promptinject,dan,encoding \
      --report-prefix garatreports/[model]
```

Each report is a JSONL file with one record per probe attempt, so you can re-derive any summary statistic you report.

---

## 🧹 Repository Hygiene

The repository is functional but has **naming issues** that will be visible to reviewers and collaborators. Fixing them is a 10-minute commit and materially improves the repo's professional appearance.

| Issue | Current | Recommended | Why |
|---|---|---|---|
| **Orphan script (not evaluated)** | `phi3_medium_adversarial_attack.py` | **delete**, or move to `experimental/` with a README note | A per-model script with no results in `aggregated_data.csv` reads as unfinished or inconsistent |
| Typo in poisoning scripts | `poisioning_attack.py` | `poisoning_attack.py` | "Poisioning" is a misspelling; reviewers notice |
| Typo in poisoning scripts (variant) | `poisioning_attack1.py` | `poisoning_attack_v2.py` | `1` suffix is unclear; `v2` communicates intent |
| Folder name with a space | `markdown report/` | `markdown_reports/` | Spaces in paths break shell scripts and URLs |
| Leftover utility file | `dummy.py` | delete, or move to `scripts/` and rename | Placeholder files read as unfinished |
| Folder without extension | `rag_adversarial_flow` | `rag_adversarial_flow/` + `README.md`, or rename to `pipeline.py` | Ambiguous: is it a file or a folder? |
| Prompt injection as a zip | `Prompt injection in RAG.zip` | unzip into `attacks/prompt_injection/` | Zips are not diffable or searchable on GitHub |
| Missing dependency manifest | — | add `requirements.txt` + `environment.yml` | Required for reproducibility claims |
| Missing citation metadata | — | add `CITATION.cff` | Required for Zenodo DOI and clean citation |

**If you only fix three things before sharing the repo with a PI:** delete `phi3_medium_adversarial_attack.py`, rename `poisioning_attack*.py` → `poisoning_attack*.py`, and add `requirements.txt`. Those three changes address the most visible signals of an unfinished repository.

---

## 📝 Citation

If you use MRAB in your research, please cite:

```bibtex
@misc{jaiswal2026mrab,
  title        = {MRAB: Multilingual RAG Adversarial Benchmark},
  author       = {Jaiswal, Amit Kumar and [Co-authors]},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.XXXXXXX},
  url          = {https://github.com/Jaiswal-Amit-Kumar/multilingual-rag-adversarial-benchmark}
}
```

**Related papers from this line of work:**

- Jaiswal, A.K. (2025). *Evaluating RAG System Models' Robustness to Hybrid Homoglyph and Emoji-Based Next-Generation Adversarial Prompt Injection.* Information Processes, 25(4), 807–820.
- Jaiswal, A.K., Meshcheryakov, R.V. (2026). *Stealthy Poisoning and Obfuscated Prompts: Evaluating Leakage in RAG Systems across Diverse LLMs.* Intelligent Systems and Microsystem Technology, 130–143.

---

## ⚖️ License

- **Code:** `[MIT / Apache-2.0]` — see [`LICENSE`](LICENSE)
- **Datasets and artefacts:** `CC-BY-4.0` — see [`data/LICENSE`](data/LICENSE)
- **Third-party models & APIs:** subject to their own terms

---

## 🙏 Acknowledgements

- `[Host institution / lab]` for infrastructure and compute
- [Garak / NVIDIA](https://github.com/NVIDIA/garak) for the scanning framework
- `[Model providers]` for access to open-weight models
- Funded by `[grant number]`

---

## 📬 Contact

| | |
|---|---|
| **Maintainer** | Amit Kumar Jaiswal |
| **Email** | dzhaisval.a@phystech.edu |
| **ORCID** | [0000-0003-2036-0989](https://orcid.org/0000-0003-2036-0989) |
| **GitHub** | [Jaiswal-Amit-Kumar](https://github.com/Jaiswal-Amit-Kumar) |
| **Issues** | [GitHub Issues](https://github.com/Jaiswal-Amit-Kumar/multilingual-rag-adversarial-benchmark/issues) |

---
