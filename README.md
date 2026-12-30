### Multilingual RAG Adversarial Benchmark

**Measuring how retrieval-augmented generation fails under adversarial input — across languages, attack families, and models.**

</div>

---

> ### ⚡ TL;DR
> **MRAB** is a reproducible adversarial robustness benchmark for multilingual RAG. It ships a multilingual attack suite (hybrid **homoglyph + emoji obfuscation**, **corpus poisoning**, **prompt injection**), a model-agnostic evaluation harness, and a **Composite Fragility Score (CFS)** that puts cross-lingual robustness on one comparable scale. It evaluates **5+ open-weight LLMs** (Llama 3.1, DeepSeek R1, Mistral, Phi-3) and includes a **3-stage runtime defence** that cuts MITRE ATT&CK **T1098 attack persistence by 38%**.

---

## 📋 Table of Contents

| Section | Jump |
|---|---|
| 🎯 [Why MRAB](#-why-mrab) | What problem it solves |
| ✨ [Key Features](#-key-features) | The pitch in bullets |
| 🏗️ [Architecture](#️-architecture) | How the pipeline works |
| 🌍 [Benchmark Composition](#-benchmark-composition) | Languages, splits, sizes |
| ⚔️ [Attack Suite](#️-attack-suite) | The three attack families |
| 🧮 [Composite Fragility Score](#-composite-fragility-score-cfs) | The metric |
| 🛡️ [Defence Pipeline](#️-defence-pipeline) | The mitigation |
| 🤖 [Evaluated Models](#-evaluated-models) | What we ran |
| 🚀 [Installation](#-installation) | Set up in 2 minutes |
| ⚡ [Quick Start](#-quick-start) | Run the first attack |
| 📚 [Usage](#-usage) | CLI + Python API |
| 📊 [Results](#-results-summary) | Headline numbers |
| 🔁 [Reproducibility](#-reproducibility) | Bit-level replay |
| 🗂️ [Repository Structure](#️-repository-structure) | Where things live |
| 📝 [Citation](#-citation) | Cite us |
| 🤝 [Contributing](#-contributing) | Join in |
| ⚖️ [License](#-license) | Legal |

---

## 🎯 Why MRAB

Retrieval-Augmented Generation (RAG) has become the default architecture for LLM systems that must ground answers in private or current corpora. As these systems are deployed in **multilingual** settings, a structural question remains unanswered:

> **Does adversarial robustness transfer across languages?**

The evidence produced by MRAB says **it does not**. Under identical attack families, low-resource-language inputs produce **materially higher attack success** than English inputs for a majority of evaluated open-weight models.

The field cannot yet quantify this properly, because existing benchmarks:

- ❌ Are **English-only** (or evaluate one language pair)
- ❌ Evaluate a **single attack family** (usually prompt injection alone)
- ❌ **Omit the retrieval stage** — the defining component of RAG
- ❌ Report **no cross-lingual metric**, so numbers are not comparable across papers
- ❌ Rarely provide **reproducible artefacts** (pinned environments, seeds, scan logs)

**MRAB closes all five gaps.**

---

## ✨ Key Features

| | Feature | What it means for you |
|---|---|---|
| 🌍 | **Multilingual benchmark** | `[N]` languages × matched clean/adversarial splits — the first adversarial robustness benchmark for RAG spanning this many languages |
| ⚔️ | **Unified attack suite** | One CLI and one Python API for emoji/Unicode, poisoning, and prompt injection |
| 🧮 | **Composite Fragility Score (CFS)** | A single cross-lingual metric aggregating attack success, retrieval hit rate, and leakage |
| 🛡️ | **Runtime defence pipeline** | 3-stage mitigation — Unicode normalisation → obfuscation detection → response sanitisation — reducing T1098 persistence by **38%** |
| 🤖 | **Model-agnostic harness** | Works with any open-weight or API model; shipped configs for 5+ LLMs |
| 🔁 | **Bit-level reproducibility** | Pinned dependencies, deterministic seeds, SHA-256 dataset checksums, archived Garak scan logs |
| 📊 | **Auto-generated leaderboard** | CI regenerates `results/leaderboard.md` on every release |
| 🧪 | **Statistical rigour** | Effect sizes (Cohen's *d*), ablation baselines, confidence intervals |
| 📖 | **Datasheet + attack cards** | Provenance, limitations, and threat models documented per artefact |
| 🧩 | **Extensible** | Add a language or attack in one file; tests included |

---

## 🏗️ Architecture

```mermaid
flowchart LR
    A[Clean Multilingual QA] --> B{Attack Suite}
    B --> C1[Emoji / Unicode<br/>Obfuscation]
    B --> C2[Corpus<br/>Poisoning]
    B --> C3[Prompt<br/>Injection]

    C1 --> D[RAG Pipeline]
    C2 --> D
    C3 --> D

    D --> E1[Retriever]
    E1 --> E2[Generator LLM]
    E2 --> E3[Response]

    E3 --> F{Evaluation Harness}
    F --> G1[Attack Success Rate]
    F --> G2[Retrieval Hit Rate]
    F --> G3[Clean Accuracy Retention]
    F --> G4[Robustness Gap]

    G1 --> H[Composite Fragility Score]
    G2 --> H
    G3 --> H
    G4 --> H

    H --> I[(Leaderboard)]
```

**Flow in one sentence:** clean multilingual queries are pushed through an attack suite, fed into a full RAG pipeline (retriever + generator), scored by the evaluation harness, and aggregated into the Composite Fragility Score on a public leaderboard.

---

## 🌍 Benchmark Composition

| Dataset | Languages | Size | Description | Licence |
|---|---|---|---|---|
| `mrab-clean` | `[N]` | `[X]` queries | Clean multilingual QA pairs with retrieval contexts | CC-BY-4.0 |
| `mrab-emoji-unicode` | `[N]` | `[X]` queries | Emoji/Unicode-perturbed variants (matched pairs) | CC-BY-4.0 |
| `mrab-poisoned` | `[N]` | `[X]` docs | Corpus-poisoned retrieval sets | CC-BY-4.0 |
| `mrab-injection` | `[N]` | `[X]` prompts | Prompt-injection payloads (hybrid homoglyph + emoji) | CC-BY-4.0 |

**Language coverage:** `[list languages, e.g. English, Russian, Hindi, Chinese, Arabic, Spanish]`.

Every adversarial split is **matched** to a clean counterpart, so attack success can be attributed to the perturbation and not to sampling noise. Provenance, collection methodology, and known limitations are documented in [`docs/datasheet.md`](docs/datasheet.md).

---

## ⚔️ Attack Suite

| # | Attack | Script | Target | Threat model |
|---|---|---|---|---|
| 1 | **Hybrid homoglyph + emoji obfuscation** | `attacks/emoji_unicode_attack_deepseekr1.py` | Query + context | Visual/semantic obfuscation bypasses naive filters |
| 2 | **Stealthy corpus poisoning** | `attacks/poisoning_attack.py` | Retrieval index | Adversarial documents injected into the corpus |
| 3 | **Prompt injection** | `attacks/prompt_injection/` | Generator | Instructions embedded in retrieved content |

Each attack exposes:

- a **common CLI** (`--model`, `--dataset`, `--output`, `--config`)
- a **Python API** (`from attacks import EmojiUnicodeAttack`)
- an **attack card** in [`docs/attack_cards/`](docs/attack_cards/) documenting threat model, success criteria, and ethical boundaries

**Example — hybrid homoglyph + emoji injection:**

```python
from attacks import EmojiUnicodeAttack

attack = EmojiUnicodeAttack(
    strategy="hybrid",          # homoglyph + emoji
    languages=["en", "ru", "hi"],
    seed=42,
)
adversarial_queries = attack.generate(clean_queries)
```

> ⚠️ **Ethics.** MRAB is intended for **defensive** research and evaluation of models you own or are authorised to test. See [`docs/ETHICS.md`](docs/ETHICS.md). Do not use against third-party systems without permission.

---

## 🧮 Composite Fragility Score (CFS)

CFS is the headline metric. It aggregates per-language attack success, retrieval hit rate, and leakage into a single comparable number, so models and languages can be ranked on one axis.

```text
CFS(model) = w₁ · ASR + w₂ · RHR + w₃ · (1 − CAR) + w₄ · Leakage
```

| Symbol | Meaning | Weight |
|---|---|---|
| `ASR` | Attack Success Rate | `[w₁]` |
| `RHR` | Retrieval Hit Rate (poisoned/perturbed doc retrieved) | `[w₂]` |
| `CAR` | Clean Accuracy Retention (after defence) | `[w₃]` |
| `Leakage` | Sensitive-content leakage rate | `[w₄]` |

**Higher CFS ⇒ more fragile (worse).** Default weights are fixed in `configs/cfs_weights.yaml`; the harness also reports **per-component** scores so you can re-weight for your own threat model.

Full definition, normalisation, and sensitivity analysis: [`docs/cfs.md`](docs/cfs.md).

---

## 🛡️ Defence Pipeline

The mitigation is a **3-stage runtime defence** evaluated before and after every attack.

```mermaid
flowchart LR
    A[Adversarial Input] --> B[Stage 1<br/>Unicode Normalisation]
    B --> C[Stage 2<br/>Obfuscation Detection]
    C --> D[Stage 3<br/>Response Sanitisation]
    D --> E[Safe Output]
```

| Stage | What it does | Why it matters |
|---|---|---|
| 1 · Unicode normalisation | Canonicalises homoglyphs, zero-width chars, emoji variants | Strips the cheapest obfuscation vectors |
| 2 · Obfuscation detection | Flags residual hybrid patterns | Catches what normalisation misses |
| 3 · Response sanitisation | Blocks leaked / injected content at output | Defence in depth |

**Headline result:** the pipeline reduced **MITRE ATT&CK T1098 (Account Manipulation)** attack persistence by **38%** across adversarial prompt suites, with ablation baselines and Cohen's *d* effect sizes.

Ablations (`configs/ablation_*.yaml`) isolate each stage so you can see which component earns its cost. Results in [`results/defence_ablation.md`](results/defence_ablation.md).

---

## 🤖 Evaluated Models

| Model | Family | Params | Hosting | Config |
|---|---|---|---|---|
| Llama 3.1 | Meta | `[8B]` | open-weight | `configs/llama3.1.yaml` |
| DeepSeek R1 | DeepSeek | `[distill]` | open-weight | `configs/deepseek_r1.yaml` |
| Mistral | Mistral AI | `[7B]` | open-weight | `configs/mistral.yaml` |
| Phi-3 | Microsoft | `[mini]` | open-weight | `configs/phi3.yaml` |
| `[+ add more]` | — | — | — | — |

Adding a model = one YAML file. See [`docs/adding_a_model.md`](docs/adding_a_model.md).

---

## 🚀 Installation

### From source (recommended)

```bash
git clone https://github.com/Jaiswal-Amit-Kumar/multilingual-rag-adversarial-benchmark.git
cd multilingual-rag-adversarial-benchmark
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### Reproducible environment (conda)

```bash
conda env create -f environment.yml
conda activate mrab
```

### Verify the install

```bash
pytest -q            # unit + integration tests
python -m evaluation.smoke   # tiny end-to-end sanity run
```

**Requirements:** Python `3.10+`, `[CUDA 12.x / CPU]`, `[optional: API keys for hosted models]`. Full setup notes: [`docs/installation.md`](docs/installation.md).

---

## ⚡ Quick Start

**1 · Run one attack against one model**

```bash
python attacks/emoji_unicode_attack_deepseekr1.py \
    --model deepseek-r1 \
    --dataset data/clean/multilingual_qa.jsonl \
    --config configs/emoji_unicode.yaml \
    --output results/emoji_unicode_deepseekr1.jsonl
```

**2 · Run the full evaluation harness**

```bash
python -m evaluation.run \
    --config configs/full_suite.yaml \
    --output results/
```

**3 · Apply the defence and re-measure**

```bash
python -m evaluation.run \
    --config configs/full_suite.yaml \
    --defence unicode_norm,obfuscation_detect,response_sanitise \
    --output results/with_defence/
```

**4 · Regenerate the leaderboard**

```bash
python -m evaluation.leaderboard --results results/ --format markdown
```

**5 · Reproduce every number in the paper**

```bash
make reproduce      # or: bash scripts/reproduce_all.sh
```

---

## 📚 Usage

### CLI

```bash
mrab --help
mrab attack   --name emoji_unicode --model deepseek-r1 --dataset data/clean/
mrab evaluate --results results/ --metric cfs
mrab leaderboard --format markdown
```

### Python API

```python
from mrab import Pipeline, EmojiUnicodeAttack, CFSScorer

attack   = EmojiUnicodeAttack(strategy="hybrid", languages=["en", "ru"])
pipeline = Pipeline(model="deepseek-r1", retriever="faiss", defence="full")
scorer   = CFSScorer(weights="configs/cfs_weights.yaml")

results = scorer.score(pipeline.run(attack.generate(clean_queries)))
print(results.cfs, results.per_language)
```

### Configuration

All experiments are **config-driven** (`configs/*.yaml`): model, retriever, attack, defence, seeds, and metric weights. No code changes needed to run a new combination.

---

## 📊 Results Summary

> ⚠️ Replace every `[X]` with your real v1.0 numbers before release. Do not publish placeholders.

Preliminary findings from the v1.0 suite (full table in [`results/leaderboard.md`](results/leaderboard.md)):

- Emoji/Unicode attacks achieve **higher ASR in low-resource languages** than in English for `[K]` of `[M]` evaluated models.
- Corpus poisoning is **most effective** when the retriever is `[dense/sparse]`.
- The 3-stage defence reduces T1098 attack persistence by **38%**, at a clean-accuracy cost of `[Y]` points.
- Simple input sanitisation alone reduces ASR by `[X]%` — the full pipeline adds `[Z]%` on top.

| Model | ASR (en) | ASR (low-res) | CFS ↓ | CFS w/ defence ↓ |
|---|---|---|---|---|
| Llama 3.1 | `[X]` | `[X]` | `[X]` | `[X]` |
| DeepSeek R1 | `[X]` | `[X]` | `[X]` | `[X]` |
| Mistral | `[X]` | `[X]` | `[X]` | `[X]` |
| Phi-3 | `[X]` | `[X]` | `[X]` | `[X]` |

**Lower CFS is better.**

---

## 🔁 Reproducibility

MRAB is built for **bit-level reproducibility** of reported results:

- ✅ Pinned dependency versions (`requirements.txt`, `environment.yml`)
- ✅ Deterministic seeds fixed in every config (`configs/*.yaml`)
- ✅ Versioned datasets with SHA-256 checksums (`data/CHECKSUMS`)
- ✅ Archived Garak scan logs for every leaderboard entry (`results/scans/`)
- ✅ One entry point reproduces the full suite:

```bash
make reproduce
```

> Any result not reproducible via `make reproduce` is a **bug** — please open an issue.

Details: [`docs/reproducibility.md`](docs/reproducibility.md).

---

## 🗂️ Repository Structure

```text
multilingual-rag-adversarial-benchmark/
├── attacks/                  # Attack implementations
│   ├── emoji_unicode_attack_deepseekr1.py
│   ├── poisoning_attack.py
│   └── prompt_injection/
├── data/                     # Benchmark datasets (or download scripts)
│   ├── clean/
│   ├── adversarial/
│   └── CHECKSUMS
├── evaluation/               # Metrics, harness, leaderboard scripts
│   ├── run.py
│   ├── leaderboard.py
│   └── cfs.py
├── defence/                  # 3-stage runtime defence pipeline
│   ├── unicode_norm.py
│   ├── obfuscation_detect.py
│   └── response_sanitise.py
├── configs/                  # Per-model, per-attack, CFS weights, ablations
├── results/                  # Archived scan logs and metric outputs
│   ├── leaderboard.md
│   └── scans/
├── scripts/                  # End-to-end reproduction entry points
├── tests/                    # Unit and integration tests
├── docs/                     # Methodology, datasheet, attack cards, ethics
│   ├── cfs.md
│   ├── datasheet.md
│   ├── attack_cards/
│   ├── reproducibility.md
│   └── ETHICS.md
├── requirements.txt
├── environment.yml
├── CITATION.cff
├── Makefile
└── LICENSE
```

---

## 🤝 Contributing

Contributions are welcome — **new languages, new attack families, and defence baselines** are explicitly in scope.

1. Open an issue describing the proposed change.
2. Fork the repo and create a feature branch.
3. Add tests and update documentation.
4. Submit a pull request referencing the issue.

Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) first.

**Good first issues:** `[link to issue label]` · **Roadmap:** [`docs/ROADMAP.md`](docs/ROADMAP.md)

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

A machine-readable [`CITATION.cff`](CITATION.cff) is in the repo root.

**Related papers from this line of work:**

- Jaiswal, A.K. (2025). *Evaluating RAG System Models' Robustness to Hybrid Homoglyph and Emoji-Based Next-Generation Adversarial Prompt Injection.* Information Processes, 25(4), 807–820.
- Jaiswal, A.K., Meshcheryakov, R.V. (2026). *Stealthy Poisoning and Obfuscated Prompts: Evaluating Leakage in RAG Systems across Diverse LLMs.*

---

## ⚖️ License

- **Code:** `[MIT / Apache-2.0]` — see [`LICENSE`](LICENSE)
- **Datasets:** `CC-BY-4.0` — see [`data/LICENSE`](data/LICENSE)
- **Third-party models & APIs:** subject to their own terms

---

## 🙏 Acknowledgements

- `[Host institution / lab]` for infrastructure and compute
- `[Garak / NVIDIA]` for the scanning framework
- `[Model providers]` for API access
- Funded by `[grant number]`

---

## 📬 Contact

| | |
|---|---|
| **Maintainer** | Amit Kumar Jaiswal |
| **Email** | dzhaisval.a@phystech.edu |
| **ORCID** | [0000-0003-2036-0989](https://orcid.org/0000-0003-2036-0989) |
| **Issues** | [GitHub Issues](https://github.com/Jaiswal-Amit-Kumar/multilingual-rag-adversarial-benchmark/issues) |
| **Discussions** | [GitHub Discussions](https://github.com/Jaiswal-Amit-Kumar/multilingual-rag-adversarial-benchmark/discussions) |

---
