#!/usr/bin/env python3
"""
Automated schema, enum, date, URL, summary-length, codebook, JSON, and mirror-parity
validator for the AI Search Visibility & Brand Citation Database (v1.0).
"""

import csv
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HTTPS_RE = re.compile(r"^https://\S+$")

SCHEMAS = {
    "engines.csv": {
        "id_col": "engine_id",
        "url_cols": ["primary_source_url"],
        "max300_cols": [],
        "enums": {
            "engine_category": {"conversational_ai", "serp_ai_surface", "ai_search_engine", "os_assistant"},
            "inline_citations": {"Y", "N", "unclear"},
            "clickable_source_links": {"Y", "N", "unclear"},
            "ads_or_sponsored_units": {"Y", "N", "unclear"},
            "llms_txt_official_support": {"Y", "N", "unclear"},
            "robots_txt_respected": {"Y", "N", "unclear"},
            "verification_status": {"verified", "unverified"},
        },
    },
    "crawlers.csv": {
        "id_col": "crawler_id",
        "url_cols": ["source_url"],
        "opt_url_cols": ["published_ip_json_url"],
        "max300_cols": ["summary"],
        "enums": {
            "crawler_role": {"search_indexing", "user_triggered_fetcher", "model_training", "training_control_token", "hybrid_search_and_ai"},
            "blocks_ai_citations_if_disallowed": {"Y", "N", "partial", "unclear"},
            "controls_model_training": {"Y", "N", "unclear"},
            "executes_javascript": {"Y", "N", "partial", "unclear"},
            "robots_txt_honored": {"Y", "N", "unclear"},
            "recommended_geo_action": {"allow_for_visibility", "allow_for_live_fetch", "policy_choice_safe_to_block", "evaluate_case_by_case"},
            "verification_status": {"verified", "unverified"},
        },
    },
    "studies.csv": {
        "id_col": "study_id",
        "url_cols": ["source_url"],
        "max300_cols": ["key_finding"],
        "enums": {
            "study_type": {"academic_paper", "industry_benchmark", "platform_telemetry", "official_specification"},
            "citation_impact_direction": {"positive", "negative", "mixed", "informational"},
            "verification_status": {"verified", "unverified"},
        },
    },
    "signals.csv": {
        "id_col": "signal_id",
        "url_cols": ["source_url"],
        "max300_cols": ["explanation"],
        "enums": {
            "pillar": {"Crawl & Indexing", "Structured Data & Entity", "Content & Passage Structure", "Off-Site Brand Authority", "Measurement & Governance"},
            "chatgpt_impact": {"high", "medium", "low", "not_supported", "unclear"},
            "google_aio_impact": {"high", "medium", "low", "not_supported", "unclear"},
            "perplexity_impact": {"high", "medium", "low", "not_supported", "unclear"},
            "claude_impact": {"high", "medium", "low", "not_supported", "unclear"},
            "evidence_basis": {"vendor_documented", "empirical_study", "industry_consensus", "emerging_standard"},
            "implementation_effort": {"low", "medium", "high"},
            "verification_status": {"verified", "unverified"},
        },
    },
}


def load_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def main():
    errors = []
    cb_cols, cb_rows = load_csv(os.path.join(ROOT, "codebook.csv"))
    totals = {}

    for fname, spec in SCHEMAS.items():
        cols, rows = load_csv(os.path.join(ROOT, fname))
        totals[fname] = (len(rows), len(cols), sum(1 for x in rows if x["verification_status"] == "verified"))

        # Check codebook parity
        expected_cb = {r["column"] for r in cb_rows if r["file"] == fname}
        if expected_cb != set(cols):
            errors.append(f"codebook.csv mismatch for {fname}: {expected_cb ^ set(cols)}")

        # Check space/ mirror byte parity
        mirror = os.path.join(ROOT, "space", fname)
        if not os.path.exists(mirror):
            errors.append(f"Missing mirror: space/{fname}")
        elif open(os.path.join(ROOT, fname), "rb").read() != open(mirror, "rb").read():
            errors.append(f"Mirror out of sync: space/{fname}")

        seen = set()
        for i, row in enumerate(rows, start=2):
            rid = row[spec["id_col"]]
            if rid in seen:
                errors.append(f"{fname} L{i}: duplicate ID {rid}")
            seen.add(rid)
            for col, allowed in spec["enums"].items():
                if row[col] not in allowed:
                    errors.append(f"{fname} L{i} ({rid}): invalid {col}='{row[col]}'")
            for ucol in spec["url_cols"]:
                if not HTTPS_RE.match(row[ucol]):
                    errors.append(f"{fname} L{i} ({rid}): invalid {ucol}='{row[ucol]}'")
            for ucol in spec.get("opt_url_cols", []):
                if row[ucol] and not HTTPS_RE.match(row[ucol]):
                    errors.append(f"{fname} L{i} ({rid}): invalid {ucol}='{row[ucol]}'")
            if not ISO_DATE_RE.match(row["last_checked"]):
                errors.append(f"{fname} L{i} ({rid}): invalid last_checked='{row['last_checked']}'")
            for mcol in spec["max300_cols"]:
                if len(row[mcol]) > 300:
                    errors.append(f"{fname} L{i} ({rid}): {mcol} exceeds 300 chars ({len(row[mcol])})")
            if row["verification_status"] == "unverified" and not row["notes"].strip():
                errors.append(f"{fname} L{i} ({rid}): unverified row missing notes")

    # Validate JSON artifacts if present
    for jp in ["metadata.json", "distribution/kaggle/dataset-metadata.json", "distribution/zenodo/zenodo_metadata.json", "blog/jsonld.json"]:
        full = os.path.join(ROOT, jp)
        if os.path.exists(full):
            try:
                json.load(open(full, encoding="utf-8"))
            except Exception as e:
                errors.append(f"Invalid JSON in {jp}: {e}")

    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    total_rows = sum(v[0] for v in totals.values())
    total_cells = sum(v[0] * v[1] for v in totals.values())
    total_ver = sum(v[2] for v in totals.values())
    summary = ", ".join(f"{k}: {v[0]} rows ({v[2]} verified)" for k, v in totals.items())
    print(f"VALIDATION PASSED: {total_rows} total records ({total_ver}/{total_rows} verified, {total_cells} data cells, {len(cb_rows)} codebook fields) | {summary}")


if __name__ == "__main__":
    main()
