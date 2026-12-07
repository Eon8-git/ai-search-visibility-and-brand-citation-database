#!/usr/bin/env python3
"""
Propagates the minted Zenodo Concept DOI and final GitHub / Hugging Face / Kaggle
account slugs consistently across every file in the repository.

Usage:
  python3 scripts/set_release_info.py \
    --concept-doi "10.5281/zenodo.12345678" \
    --github-org "eon8-data" \
    --hf-org "EON8-Data" \
    --kaggle-user "eon8data"
"""

import argparse
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TARGETS = [
    "README.md",
    "CITATION.cff",
    "metadata.json",
    "distribution/huggingface/README.md",
    "distribution/kaggle/dataset-metadata.json",
    "distribution/zenodo/zenodo_metadata.json",
    "space/index.html",
    "space/README.md",
    "blog/article.md",
    "blog/article.html",
    "blog/jsonld.json",
]


def main():
    p = argparse.ArgumentParser(description="Propagate Zenodo Concept DOI and platform slugs across all files.")
    p.add_argument("--concept-doi", help="Zenodo Concept DOI (e.g. '10.5281/zenodo.12345678')")
    p.add_argument("--github-org", help="GitHub org/user slug (replaces 'eon8-data')")
    p.add_argument("--hf-org", help="Hugging Face org/user slug (replaces 'EON8-Data')")
    p.add_argument("--kaggle-user", help="Kaggle username/org slug (replaces 'eon8data')")
    args = p.parse_args()

    replacements = []
    if args.concept_doi:
        doi = args.concept_doi.replace("https://doi.org/", "").strip()
        replacements.append(("10.5281/zenodo.PENDING_CONCEPT_DOI", doi))
    if args.github_org:
        replacements.append(("eon8-data", args.github_org.strip()))
    if args.hf_org:
        replacements.append(("EON8-Data", args.hf_org.strip()))
    if args.kaggle_user:
        replacements.append(("eon8data", args.kaggle_user.strip()))

    updated = []
    for rel in TARGETS:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            txt = f.read()
        new_txt = txt
        for old, new in replacements:
            new_txt = new_txt.replace(old, new)
        if new_txt != txt:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new_txt)
            updated.append(rel)

    print(f"Updated {len(updated)} files: {', '.join(updated) if updated else '(no changes)'}")


if __name__ == "__main__":
    main()
