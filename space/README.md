---
title: AI Search Visibility & Brand Citation Lookup
emoji: "🔎"
colorFrom: blue
colorTo: green
sdk: static
pinned: false
license: cc-by-4.0
short_description: Search 15 AI engines, 28 crawlers, 18 citation studies, 32 GEO signals & generate safe robots.txt
datasets:
  - EON8-Data/ai-search-visibility-brand-citation-database
tags:
  - ai-search
  - brand-citations
  - geo
  - aeo
  - seo
  - robots-txt
  - crawlers
  - eon8
---

# AI Search Visibility & Brand Citation Lookup

Zero-backend 5-tab explorer and **Safe `robots.txt` Generator** for the [AI Search Visibility & Brand Citation Database](https://huggingface.co/datasets/EON8-Data/ai-search-visibility-brand-citation-database) (`v1.0`, `CC-BY-4.0`), maintained by **EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/)).

## What You Can Do

- **15 AI Answer Engines (`engines.csv`):** Compare citation links, backing indexes, crawler tokens, UTM/Referer attribution, ads presence, and product feeds.
- **28 AI Crawler Tokens (`crawlers.csv`):** Separate search-indexing bots, live fetchers, and model-training crawlers with JS rendering and official IP JSON links.
- **18 Empirical Citation Studies (`studies.csv`):** Filter peer-reviewed studies, clickstream benchmarks, and open web standards (GEO KDD '24, Pew Research, Ahrefs, Semrush, Seer Interactive, BrightEdge, Profound, Cloudflare Radar).
- **32 AEO/GEO Signals (`signals.csv`):** Filter signals by pillar, impact across ChatGPT/Google AIO/Perplexity/Claude, and evidence basis.
- **Safe `robots.txt` Builder:** Generate copy-paste `robots.txt` directives directly from `crawlers.csv` that block model training while protecting live AI search brand citations.

## Run Locally

```bash
python3 -m http.server 8080 --directory space
```

Open `http://localhost:8080` in your browser.

## Links

- **Canonical Report:** [https://www.eon8.com/ai-search-visibility-brand-citation-database/](https://www.eon8.com/ai-search-visibility-brand-citation-database/)
- **Hugging Face Dataset:** [https://huggingface.co/datasets/EON8-Data/ai-search-visibility-brand-citation-database](https://huggingface.co/datasets/EON8-Data/ai-search-visibility-brand-citation-database)
- **GitHub Repository:** [https://github.com/eon8-data/ai-search-visibility-brand-citation-database](https://github.com/eon8-data/ai-search-visibility-brand-citation-database)
- **Zenodo Concept DOI:** [https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI](https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI)

> Independent research maintained by EON8. Verify official vendor crawler docs before changing production `robots.txt` rules.
