---
license: cc-by-4.0
task_categories:
  - tabular-classification
  - question-answering
language:
  - en
pretty_name: AI Search Visibility & Brand Citation Database
size_categories:
  - n<1K
tags:
  - tabular
  - seo
  - geo
  - aeo
  - ai-search
  - brand-citations
  - web-crawlers
  - chatgpt
  - perplexity
  - google-ai-overviews
  - claude
  - marketing
  - eon8
configs:
  - config_name: engines
    default: true
    data_files:
      - split: train
        path: engines.csv
  - config_name: crawlers
    data_files:
      - split: train
        path: crawlers.csv
  - config_name: studies
    data_files:
      - split: train
        path: studies.csv
  - config_name: signals
    data_files:
      - split: train
        path: signals.csv
---

# AI Search Visibility & Brand Citation Database

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-13805c.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/Release-v1.0_(2026--Q4)-102044.svg)](https://github.com/eon8-data/ai-search-visibility-brand-citation-database)
[![DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.PENDING__CONCEPT__DOI-174ce9.svg)](https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI)

> **Independent research resource.** Maintained by **EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/)). Not affiliated with OpenAI, Google, Anthropic, Perplexity, Microsoft, Meta, or Apple. Verify official vendor crawler docs before changing production `robots.txt` files.

## Dataset Summary

Four primary-sourced CSV tables (**93 structured records**, **1,549 cells**, **69/93 primary-verified**, **42 unique official HTTPS URLs**, checked `2026-11-25`) documenting AI answer engine mechanics, crawler tokens, published citation studies, and AEO/GEO signals with zero synthetic visibility scores:

- **`engines` (`engines.csv`, 15 rows, 21 columns):** Citation link formats, underlying web indexes, search/fetcher/training tokens, UTM/Referer attribution (`utm_source=chatgpt.com`), ad presence, merchant/local feeds, and `/llms.txt` support across 15 AI search surfaces.
- **`crawlers` (`crawlers.csv`, 28 rows, 16 columns):** Official `robots.txt` tokens separating **search-indexing bots**, **user-triggered live fetchers**, and **model-training crawlers**, including JavaScript execution flags, published IP JSON URLs, and citation risk when blocked.
- **`studies` (`studies.csv`, 18 rows, 17 columns):** Peer-reviewed papers, clickstream studies, industry benchmarks (GEO KDD '24, Pew Research July 2025, Ahrefs, Semrush, Seer Interactive, BrightEdge, Profound, Cloudflare Radar), and open standards (`RFC 9309`, Schema.org, IndexNow, `llmstxt.org`).
- **`signals` (`signals.csv`, 32 rows, 15 columns):** Actionable brand citation signals across five pillars rated for ChatGPT, Google AI Overviews, Perplexity, and Claude.

## Quickstart

### Load with Hugging Face `datasets`

```python
from datasets import load_dataset

engines = load_dataset("EON8-Data/ai-search-visibility-brand-citation-database", "engines", split="train")
crawlers = load_dataset("EON8-Data/ai-search-visibility-brand-citation-database", "crawlers", split="train")
studies = load_dataset("EON8-Data/ai-search-visibility-brand-citation-database", "studies", split="train")
signals = load_dataset("EON8-Data/ai-search-visibility-brand-citation-database", "signals", split="train")
```

### Filter Training Bots Safe to Block with `pandas`

```python
import pandas as pd

df_crawlers = pd.read_csv("hf://datasets/EON8-Data/ai-search-visibility-brand-citation-database/crawlers.csv")

training_only = df_crawlers[
    (df_crawlers["controls_model_training"] == "Y")
    & (df_crawlers["blocks_ai_citations_if_disallowed"] == "N")
]
print(training_only[["user_agent_token", "vendor", "recommended_geo_action"]])
```

## Dataset Structure & Coverage (v1.0)

| Config | File | Rows | Columns | Cells | Primary-Verified |
|---|---|---:|---:|---:|---:|
| `engines` (default) | `engines.csv` | 15 | 21 | 315 | 11 / 15 (73%) |
| `crawlers` | `crawlers.csv` | 28 | 16 | 448 | 20 / 28 (71%) |
| `studies` | `studies.csv` | 18 | 17 | 306 | 13 / 18 (72%) |
| `signals` | `signals.csv` | 32 | 15 | 480 | 25 / 32 (78%) |
| **Total** | **4 CSV tables** | **93** | **69 fields** | **1,549** | **69 / 93 (74.2%)** |

Schema definitions live in `codebook.csv`, and all 42 official vendor, standard, and study URLs are cataloged in `SOURCES.md`.

## Verification & Epistemic Policy

- Every quantitative finding in `studies.csv` comes from a published academic paper, clickstream panel, or documented research report.
- Rows checked directly against official vendor crawler documentation, standards specs, or original study pages are marked `verified` (`69/93`). Rows drawn from secondary reporting or third-party registries stay `unverified` (`24/93`) with caveats in `notes`.

## Cross-Platform Access

- **Canonical Guide:** [https://www.eon8.com/ai-search-visibility-brand-citation-database/](https://www.eon8.com/ai-search-visibility-brand-citation-database/)
- **Interactive Explorer & Safe `robots.txt` Builder (HF Space):** [https://huggingface.co/spaces/EON8-Data/ai-search-visibility-lookup](https://huggingface.co/spaces/EON8-Data/ai-search-visibility-lookup)
- **GitHub Repository:** [https://github.com/eon8-data/ai-search-visibility-brand-citation-database](https://github.com/eon8-data/ai-search-visibility-brand-citation-database)
- **Kaggle Dataset:** [https://www.kaggle.com/datasets/eon8data/ai-search-visibility-brand-citation-database](https://www.kaggle.com/datasets/eon8data/ai-search-visibility-brand-citation-database)
- **Zenodo Concept DOI:** [https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI](https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI)
- **Companion Dataset:** [ChatGPT Ads Rules by Country](https://huggingface.co/datasets/EON8-Data/chatgpt-ads-rules-by-country)

## Citation

> EON8 Research Team (2026). *AI Search Visibility & Brand Citation Database* (Version 1.0) [Data set]. EON8. https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI

```bibtex
@dataset{eon8_2026_ai_search_visibility_citations,
  author    = {{EON8 Research Team}},
  title     = {AI Search Visibility \& Brand Citation Database},
  year      = {2026},
  version   = {1.0},
  publisher = {EON8},
  doi       = {10.5281/zenodo.PENDING_CONCEPT_DOI},
  url       = {https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI}
}
```

## Maintainer & Contact

Maintained by **EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/)). Corrections and crawler updates: `sales@eonsofttech.in`. Related service: [EON8 AI Visibility & ChatGPT Ads Agency](https://www.eon8.com/chatgpt-ads-agency/).
