# Changelog

All notable changes to the **AI Search Visibility & Brand Citation Database** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this dataset uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html) alongside quarterly release tags (`YYYY-QN`).

## [Unreleased]

### Planned for v1.1.0 (2027-Q1)
- Capture direct primary vendor crawler documentation for Mistral AI, DuckAssistBot, YouBot, and xAI Grok as vendors publish formal bot pages.
- Add direct article permalinks for longitudinal Ahrefs Brand Radar, Seer Interactive, BrightEdge, and Profound citation reports.
- Expand benchmark studies into vertical-specific citation analyses (B2B SaaS, Healthcare, FinTech, E-Commerce, Local Services).

## [1.0.0] - 2026-11-25

### Added
- `engines.csv`: 15 AI search and answer engines across 21 columns (315 cells; 11/15 primary-verified).
- `crawlers.csv`: 28 official AI search indexing, user-triggered fetcher, and model training crawler tokens across 16 columns (448 cells; 20/28 primary-verified).
- `studies.csv`: 18 published empirical citation benchmark studies and open web standards across 17 columns (306 cells; 13/18 primary-verified).
- `signals.csv`: 32 AEO/GEO brand citation and visibility signals across 15 columns and five pillars (480 cells; 25/32 primary-verified).
- `codebook.csv` (69 schema definitions), `SOURCES.md` (42 unique official URLs), `CITATION.cff`, `metadata.json`, and full `CC-BY-4.0` `LICENSE`.
- Static Hugging Face Space app (`space/`) with live filtering, CSV export, and an interactive Safe `robots.txt` Builder.
- Distribution cards (`distribution/`), WordPress article + JSON-LD (`blog/`), and reproducible build/validation scripts (`scripts/`).
