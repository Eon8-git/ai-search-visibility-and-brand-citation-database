<a id="readme-top"></a>

[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]
[![License][license-shield]][license-url]
[![Zenodo DOI][doi-shield]][doi-url]

<br />
<div align="center">
  <a href="https://www.eon8.com/ai-search-visibility-brand-citation-database/">
    <img src="https://www.eon8.com/wp-content/uploads/2021/03/eon_logo-1.png" alt="EON8 Logo" width="210">
  </a>

  <h3 align="center">AI Search Visibility &amp; Brand Citation Database</h3>

  <p align="center">
    Primary-sourced reference database covering 15 AI answer engines, 28 AI search vs. training crawler tokens, 18 empirical citation benchmark studies, and 32 actionable AEO/GEO visibility signals.
    <br />
    <a href="./SOURCES.md"><strong>Explore the 42 official sources »</strong></a>
    <br />
    <br />
    <a href="https://huggingface.co/spaces/EON8-Data/ai-search-visibility-lookup">Interactive App &amp; Safe robots.txt Builder</a>
    &middot;
    <a href="https://www.eon8.com/ai-search-visibility-brand-citation-database/">Full Report</a>
    &middot;
    <a href="https://github.com/eon8-data/ai-search-visibility-brand-citation-database/issues/new?labels=bug">Report Data Error</a>
    &middot;
    <a href="https://github.com/eon8-data/ai-search-visibility-brand-citation-database/issues/new?labels=enhancement">Request Crawler Update</a>
  </p>
</div>

<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#coverage-and-verification">Coverage and Verification</a></li>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#installation-and-validation">Installation and Validation</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#epistemic-standards">Epistemic Standards</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license-and-citation">License and Citation</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>

## About The Project

> **Independent research resource.** Maintained by **EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/)). Not affiliated with OpenAI, Google, Anthropic, Perplexity, Microsoft, Meta, or Apple. Verify live vendor bot documentation before updating production `robots.txt` rules.

Instead of inventing synthetic visibility scores, this database compiles **four linked, primary-sourced CSV tables** (**93 records**, **1,549 structured cells**, **69/93 primary-verified** as of `2026-11-25`) detailing the real crawling, attribution, and empirical evidence behind AI search brand citations:

1. **`engines.csv` (15 AI answer surfaces, 21 columns):** Citation mechanics, backing web indexes, search vs. live-fetcher vs. training tokens, UTM/Referer attribution (`utm_source=chatgpt.com`), ad presence, merchant/local feeds, and `/llms.txt` support across ChatGPT Search, Google AI Overviews, Google AI Mode, Gemini Web Grounding, Perplexity, Claude Web Search, Microsoft Copilot, Meta AI, Apple Intelligence, Mistral Le Chat, Brave Answers, DuckDuckGo DuckAssist, You.com, Kagi, and Grok.
2. **`crawlers.csv` (28 official AI bot tokens, 16 columns):** Maps `OAI-SearchBot`, `ChatGPT-User`, `GPTBot`, `Claude-SearchBot`, `Claude-User`, `ClaudeBot`, `PerplexityBot`, `Perplexity-User`, `Googlebot`, `Google-Extended`, `Applebot`, `Applebot-Extended`, `Bingbot`, `Meta-ExternalAgent`, `Meta-ExternalFetcher`, `meta-webindexer`, `MistralAI-*`, `Amazonbot`, `Amzn-SearchBot`, `DuckAssistBot`, `CCBot`, `Bytespider`, and others by role, citation risk when blocked, JavaScript rendering, and IP JSON feeds.
3. **`studies.csv` (18 published empirical studies and open specs, 17 columns):** Peer-reviewed papers, clickstream benchmarks, and open standards (Princeton/Georgia Tech GEO KDD '24, Pew Research July 2025 AIO study, Ahrefs, Semrush, Seer Interactive, BrightEdge, Profound, Cloudflare Radar, Google Search Central, OpenAI Product Discovery, `llmstxt.org`, IETF RFC 9309, IndexNow, Schema.org).
4. **`signals.csv` (32 AEO/GEO brand citation signals, 15 columns):** Organized across five pillars (Crawl & Indexing, Structured Data & Entity, Content & Passage Structure, Off-Site Brand Authority, Measurement & Governance) rated across ChatGPT, Google AI Overviews, Perplexity, and Claude.

### Coverage and Verification

| Table | Records | Columns | Data Points (Cells) | Primary-Verified |
|---|---:|---:|---:|---:|
| `engines.csv` | 15 | 21 | 315 | 11 / 15 (73%) |
| `crawlers.csv` | 28 | 16 | 448 | 20 / 28 (71%) |
| `studies.csv` | 18 | 17 | 306 | 13 / 18 (72%) |
| `signals.csv` | 32 | 15 | 480 | 25 / 32 (78%) |
| **Total** | **93** | **69 schema fields** | **1,549** | **69 / 93 (74.2%)** |

Includes a static 5-tab lookup web app in `space/` featuring an interactive **Safe `robots.txt` Generator** that blocks model-training crawlers while preserving live AI search citation bots.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Built With

* [![Python][Python-badge]][Python-url]
* [![Vanilla JS][JS-badge]][JS-url]
* [![Hugging Face][HF-badge]][HF-url]
* [![Kaggle][Kaggle-badge]][Kaggle-url]
* [![Zenodo][Zenodo-badge]][doi-url]

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Getting Started

### Prerequisites

* Python 3.9+ (standard library only for validation and build scripts)
* Optional: `pandas` or Hugging Face `datasets`

### Installation and Validation

1. Clone the repository:
   ```bash
   git clone https://github.com/eon8-data/ai-search-visibility-brand-citation-database.git
   cd ai-search-visibility-brand-citation-database
   ```
2. Run automated schema, URL, codebook, and `space/` mirror checks:
   ```bash
   python3 scripts/validate.py
   ```
3. Launch the interactive explorer and Safe `robots.txt` Builder locally:
   ```bash
   python3 -m http.server 8080 --directory space
   ```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Usage

### Identify Training Bots Safe to Block Without Hurting Citations

```python
import pandas as pd

crawlers = pd.read_csv("crawlers.csv")

training_only = crawlers[
    (crawlers["controls_model_training"] == "Y")
    & (crawlers["blocks_ai_citations_if_disallowed"] == "N")
]
print(training_only[["user_agent_token", "vendor", "recommended_geo_action"]])
```

### Load from Hugging Face `datasets`

```python
from datasets import load_dataset

engines = load_dataset("EON8-Data/ai-search-visibility-brand-citation-database", name="engines")
crawlers = load_dataset("EON8-Data/ai-search-visibility-brand-citation-database", name="crawlers")
studies = load_dataset("EON8-Data/ai-search-visibility-brand-citation-database", name="studies")
signals = load_dataset("EON8-Data/ai-search-visibility-brand-citation-database", name="signals")
```

_For multi-platform publishing steps, see [LAUNCH_CHECKLIST.md](./LAUNCH_CHECKLIST.md)._

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Epistemic Standards

1. **Zero fabricated citation scores:** Every quantitative benchmark in `studies.csv` comes strictly from published academic papers, clickstream panels, platform telemetry, or documented industry studies.
2. **Primary-source tagging:** Rows confirmed directly against official vendor docs, standards bodies, or retrieved study URLs are tagged `verified`. Rows synthesized from secondary coverage or crawler registries stay `unverified` with explicit `notes`.
3. **Conservative coding:** `unclear` indicates the checked source did not confirm the behavior. Summaries are original and kept under 300 characters.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Roadmap

- [x] Release v1.0 across 4 linked tables (93 records, 1,549 cells) + Safe `robots.txt` Space app
- [ ] v1.1 (2027-Q1): Capture direct official vendor docs for Mistral AI, DuckAssistBot, YouBot, and xAI Grok crawlers as published
- [ ] v1.1 (2027-Q1): Verify permalinks for longitudinal Ahrefs Brand Radar, Seer Interactive, BrightEdge, and Profound reports
- [ ] v1.2: Add vertical-specific citation benchmarks (B2B SaaS, Healthcare, FinTech, E-Commerce, Local Services)

See the [open issues](https://github.com/eon8-data/ai-search-visibility-brand-citation-database/issues) for tracked updates.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Contributing

1. Fork the repository.
2. Create a branch (`git checkout -b fix/add-crawler-token`).
3. Update `scripts/build_datasets.py` and `SOURCES.md`, then run `python3 scripts/build_datasets.py && python3 blog/generate_blog.py && python3 scripts/validate.py`.
4. Commit your changes and open a Pull Request with the official vendor doc URL.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## License and Citation

Distributed under the **Creative Commons Attribution 4.0 International (`CC-BY-4.0`)** license. See [LICENSE](./LICENSE) for full legalcode.

> EON8 Research Team (2026). *AI Search Visibility & Brand Citation Database* (Version 1.0) [Data set]. EON8. https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI

```bibtex
@dataset{eon8_2026_ai_search_visibility_citations,
  author    = {{EON8 Research Team}},
  title     = {AI Search Visibility \& Brand Citation Database},
  year      = {2026},
  version   = {1.0},
  publisher = {EON8},
  doi       = {10.5281/zenodo.PENDING_CONCEPT_DOI},
  url       = {https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI},
  note      = {Landing page: https://www.eon8.com/ai-search-visibility-brand-citation-database/}
}
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Contact

**EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/))

* Email: `sales@eonsofttech.in`
* Canonical Guide: [https://www.eon8.com/ai-search-visibility-brand-citation-database/](https://www.eon8.com/ai-search-visibility-brand-citation-database/)
* AEO/GEO & ChatGPT Ads Services: [EON8 AI Visibility & ChatGPT Ads Agency](https://www.eon8.com/chatgpt-ads-agency/)
* Repository: [https://github.com/eon8-data/ai-search-visibility-brand-citation-database](https://github.com/eon8-data/ai-search-visibility-brand-citation-database)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Acknowledgments

* Official crawler and search documentation from OpenAI, Google Search Central, Anthropic, Perplexity, Apple, Microsoft Bing, Meta, Amazon, Brave, Kagi, Common Crawl, and Cloudflare Radar
* Standards bodies and study authors cataloged in [SOURCES.md](./SOURCES.md)
* Companion EON8 dataset: [ChatGPT Ads Availability, Policies & Compliance Rules by Country](https://github.com/eon8-data/chatgpt-ads-rules-by-country)
* [Best-README-Template](https://github.com/othneildrew/Best-README-Template)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- MARKDOWN LINKS & IMAGES -->
[contributors-shield]: https://img.shields.io/github/contributors/eon8-data/ai-search-visibility-brand-citation-database.svg?style=for-the-badge
[contributors-url]: https://github.com/eon8-data/ai-search-visibility-brand-citation-database/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/eon8-data/ai-search-visibility-brand-citation-database.svg?style=for-the-badge
[forks-url]: https://github.com/eon8-data/ai-search-visibility-brand-citation-database/network/members
[stars-shield]: https://img.shields.io/github/stars/eon8-data/ai-search-visibility-brand-citation-database.svg?style=for-the-badge
[stars-url]: https://github.com/eon8-data/ai-search-visibility-brand-citation-database/stargazers
[issues-shield]: https://img.shields.io/github/issues/eon8-data/ai-search-visibility-brand-citation-database.svg?style=for-the-badge
[issues-url]: https://github.com/eon8-data/ai-search-visibility-brand-citation-database/issues
[license-shield]: https://img.shields.io/badge/License-CC_BY_4.0-13805c?style=for-the-badge
[license-url]: ./LICENSE
[doi-shield]: https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.PENDING__CONCEPT__DOI-174ce9?style=for-the-badge
[doi-url]: https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI
[Python-badge]: https://img.shields.io/badge/Python_3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white
[Python-url]: https://www.python.org/
[JS-badge]: https://img.shields.io/badge/Vanilla_JS-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black
[JS-url]: https://developer.mozilla.org/en-US/docs/Web/JavaScript
[HF-badge]: https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black
[HF-url]: https://huggingface.co/datasets/EON8-Data/ai-search-visibility-brand-citation-database
[Kaggle-badge]: https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white
[Kaggle-url]: https://www.kaggle.com/datasets/eon8data/ai-search-visibility-brand-citation-database
[Zenodo-badge]: https://img.shields.io/badge/Zenodo-024DAD?style=for-the-badge&logo=zenodo&logoColor=white
