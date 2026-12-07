# Multi-Platform Launch Checklist: AI Search Visibility & Brand Citation Database (v1.0)

Author and affiliation are already configured as **EON8 Research Team** (*Research and Development, EON8*) with no ORCID required. Follow this sequence so every platform shares the same Zenodo **Concept DOI**.

```mermaid
flowchart LR
    A["1. Validate Local"] --> B["2. Mint Zenodo Concept DOI"]
    B --> C["3. Sync DOI via Script"]
    C --> D["4. Push GitHub v1.0"]
    D --> E["5. Publish HF + Kaggle"]
    E --> F["6. Publish WordPress + JSON-LD"]
```

## 1. Local Pre-Release Check

- [ ] Run validation and JS syntax check:
  ```bash
  python3 scripts/validate.py
  node --check space/app.js
  ```
- [ ] Confirm `space/` includes both the 4 CSV mirrors and the interactive Safe `robots.txt` Builder.

## 2. Mint the Zenodo Concept DOI

- [ ] Upload `engines.csv`, `crawlers.csv`, `studies.csv`, `signals.csv`, `codebook.csv`, `SOURCES.md`, `README.md`, `CHANGELOG.md`, `CITATION.cff`, and `LICENSE` on [zenodo.org](https://zenodo.org/).
- [ ] Copy metadata from `distribution/zenodo/zenodo_metadata.json` (`CC-BY-4.0`, `EON8 Research Team`, `related_identifiers`).
- [ ] Reserve or publish v1.0 and copy the **Concept DOI** ("Cite all versions").

## 3. Sync Concept DOI and Account Handles

- [ ] Propagate the Concept DOI across all files, rebuild the blog, and re-validate:
  ```bash
  python3 scripts/set_release_info.py \
    --concept-doi "10.5281/zenodo.YOUR_CONCEPT_ID" \
    --github-org "eon8-data" \
    --hf-org "EON8-Data" \
    --kaggle-user "eon8data"
  python3 blog/generate_blog.py
  python3 scripts/validate.py
  ```

## 4. Publish to GitHub

- [ ] Push `main` to `https://github.com/eon8-data/ai-search-visibility-brand-citation-database`.
- [ ] Set **Homepage** to `https://www.eon8.com/ai-search-visibility-brand-citation-database/` and add topics: `ai-search`, `brand-citations`, `geo`, `aeo`, `seo`, `robots-txt`, `ai-crawlers`, `chatgpt`, `perplexity`, `open-data`.
- [ ] Verify GitHub detects **License: CC-BY-4.0** and displays **"Cite this repository"**.
- [ ] Tag and publish GitHub Release `v1.0.0`.

## 5. Publish to Hugging Face and Kaggle

- [ ] **HF Dataset (`EON8-Data/ai-search-visibility-brand-citation-database`):** Upload all 4 CSVs, `codebook.csv`, `SOURCES.md`, `LICENSE`, and `distribution/huggingface/README.md` (as `README.md`). Confirm Dataset Viewer previews all 4 configs (`engines`, `crawlers`, `studies`, `signals`).
- [ ] **HF Static Space (`EON8-Data/ai-search-visibility-lookup`):** Upload all files in `space/` (`README.md`, `index.html`, `style.css`, `app.js`, `robots.txt`, and the 4 CSV mirrors).
- [ ] **Kaggle (`eon8data/ai-search-visibility-brand-citation-database`):** Upload the 4 CSVs, `codebook.csv`, `SOURCES.md`, `LICENSE`, and `distribution/kaggle/dataset-metadata.json` with a 1200x630 cover thumbnail.

## 6. Publish Canonical WordPress Guide

- [ ] Upload the 4 CSVs to WordPress Media Library matching `blog/jsonld.json`.
- [ ] Optional: build a crawler chart at [datawrapper.de](https://www.datawrapper.de/) from `blog/datawrapper-crawlers.csv`.
- [ ] Publish `blog/article.html` at `https://www.eon8.com/ai-search-visibility-brand-citation-database/`, inject `blog/jsonld.json`, validate in Google Rich Results Test, and cross-link with `/chatgpt-ads-agency/` and `/chatgpt-ads-rules-by-country/`.

## Troubleshooting

| Issue | Cause | Fix |
|---|---|---|
| HF Space shows CSV fetch error | Missing CSV mirror in `space/` | Re-run `python3 scripts/build_datasets.py && python3 scripts/validate.py` |
| Safe `robots.txt` tab renders empty | `crawlers.csv` failed to load or parse | Serve `space/` over HTTP (`python3 -m http.server 8080 --directory space`) rather than `file://` |
| Zenodo DOI differs across platforms | Version DOI used instead of Concept DOI | Re-run `scripts/set_release_info.py --concept-doi` with the evergreen Concept DOI |
