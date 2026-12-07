#!/usr/bin/env python3
"""
Generates blog/article.md and WordPress-ready blog/article.html directly from
engines.csv, crawlers.csv, studies.csv, and signals.csv with 100% row parity.
"""

import collections
import csv
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_csv(name):
    with open(os.path.join(ROOT, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def esc(s):
    return html.escape(str(s), quote=True)


def generate():
    engines = load_csv("engines.csv")
    crawlers = load_csv("crawlers.csv")
    studies = load_csv("studies.csv")
    signals = load_csv("signals.csv")

    total_rows = len(engines) + len(crawlers) + len(studies) + len(signals)
    total_ver = sum(1 for r in (engines + crawlers + studies + signals) if r["verification_status"] == "verified")
    total_cells = (
        len(engines) * len(engines[0])
        + len(crawlers) * len(crawlers[0])
        + len(studies) * len(studies[0])
        + len(signals) * len(signals[0])
    )

    search_bots = [c for c in crawlers if c["blocks_ai_citations_if_disallowed"] == "Y"]
    safe_block = [c for c in crawlers if c["recommended_geo_action"] == "policy_choice_safe_to_block"]

    # --- Markdown version ---
    md = []
    md.append("# AI Search Visibility & Brand Citation Database: 15 Engines, 28 Crawlers & 18 Studies Compared (2026 Dataset)\n")
    md.append(
        f"A free, citable four-table open dataset documenting **{len(engines)} AI search & answer engines, "
        f"{len(crawlers)} official AI crawler and `robots.txt` control tokens, {len(studies)} published empirical brand citation benchmark studies & specs, "
        f"and {len(signals)} AEO/GEO visibility signals** ({total_rows} total records / {total_cells:,} structured data points), released as **Version 1.0** in November 2026.\n"
    )
    md.append(
        "> **Primary-sourced independent research.** Compiled by **EON8 Research Team** (*Research and Development, [EON8](https://www.eon8.com/)*) under **CC BY 4.0**. "
        "Zero fabricated citation scores: every row links directly to official vendor documentation, peer-reviewed or published studies, or open web standards.\n"
    )

    md.append("## The short answer\n")
    md.append(f"- **Separate search bots from training bots:** Out of {len(crawlers)} tracked tokens, **{len(search_bots)} directly power live AI search citations or real-time user fetches** (blocking them kills brand visibility), whereas **{len(safe_block)} training-only tokens** (`GPTBot`, `ClaudeBot`, `Applebot-Extended`, `Meta-ExternalAgent`, `MistralAI-Training`, `CCBot`, `Bytespider`, `GoogleOther`) can be disallowed without erasing real-time search citations.")
    md.append("- **Most non-Google AI crawlers do not execute heavy JavaScript:** `OAI-SearchBot`, `Claude-SearchBot`, and `PerplexityBot` rely on raw server-rendered HTML for tables, pricing, and structured claims.")
    md.append("- **AI summaries cut raw CTR, but cited visitors convert far higher:** Pew Research (July 2025) measured traditional link clicks falling roughly in half (~8% vs. ~15%) when Google AI summaries appear, while Semrush found AI-referred visitors convert up to **4.4x higher** than standard organic traffic.")
    md.append("- **Every AI engine trusts different third-party sources:** ChatGPT leans heavily toward Wikipedia and authoritative publications, Perplexity favors Reddit (~40%+ in baseline studies), and Google AI Overviews draws heavily from YouTube, Reddit, and organic top-10 pages.")
    md.append("- **`/llms.txt` is optional, not a ranking factor:** Neither Google Search Central nor OpenAI treats `/llms.txt` as a search citation requirement; clean `robots.txt`, SSR HTML, JSON-LD, original statistics, and third-party brand corroboration remain decisive.\n")

    md.append("## Key Dataset Numbers (v1.0 — Checked 2026-11-25)\n")
    md.append("| Table | Records | Columns | Structured Data Points | Primary-Verified |")
    md.append("|---|---:|---:|---:|---:|")
    for name, rows in [("engines.csv", engines), ("crawlers.csv", crawlers), ("studies.csv", studies), ("signals.csv", signals)]:
        vc = sum(1 for r in rows if r["verification_status"] == "verified")
        md.append(f"| `{name}` | **{len(rows)}** | {len(rows[0])} | {len(rows)*len(rows[0]):,} | {vc} / {len(rows)} |")
    md.append(f"| **Total** | **{total_rows}** | **69 fields** | **{total_cells:,}** | **{total_ver} / {total_rows} ({round(total_ver*100/total_rows, 1)}%)** |\n")

    md.append(f"## 1. AI Search & Answer Engines Compared ({len(engines)} engines)\n")
    md.append("| ID | Engine | Vendor | Search Bot | User Fetcher | Training Opt-Out | Attribution | Ads | Check |")
    md.append("|---|---|---|---|---|---|---|---|---|")
    for r in engines:
        md.append(
            f"| {r['engine_id']} | **{r['engine_name']}** | {r['vendor']} | `{r['search_bot_token']}` | `{r['user_fetcher_token']}` "
            f"| `{r['training_opt_out_token']}` | {r['utm_or_referer_tracking']} | {r['ads_or_sponsored_units']} | {r['verification_status']} |"
        )
    md.append("")
    md.append("> **Need a baseline of how often ChatGPT, Claude, Gemini & Perplexity cite your brand?** Explore [EON8's Multi-Platform AI Visibility & ChatGPT Ads Agency](https://www.eon8.com/chatgpt-ads-agency/).\n")

    md.append(f"## 2. Complete AI Crawler & `robots.txt` Token Registry ({len(crawlers)} tokens)\n")
    md.append("| ID | Token | Vendor | Role | Hurts Citations? | Training? | JS Exec | Recommended GEO Action | Check |")
    md.append("|---|---|---|---|---|---|---|---|---|")
    for r in crawlers:
        md.append(
            f"| {r['crawler_id']} | `{r['user_agent_token']}` | {r['vendor']} | {r['crawler_role']} "
            f"| {r['blocks_ai_citations_if_disallowed']} | {r['controls_model_training']} | {r['executes_javascript']} "
            f"| {r['recommended_geo_action']} | {r['verification_status']} |"
        )
    md.append("")
    md.append("*Use our live **Safe `robots.txt` Builder** inside the [Hugging Face Space Lookup App](https://huggingface.co/spaces/EON8-Data/ai-search-visibility-lookup) to generate a copy-paste `robots.txt` straight from `crawlers.csv`.*\n")

    md.append(f"## 3. Published Empirical Brand Citation Studies & Open Standards ({len(studies)} entries)\n")
    md.append("| ID | Study / Standard | Publisher | Year | Engines | Key Finding | Check |")
    md.append("|---|---|---|---|---|---|---|")
    for r in studies:
        md.append(
            f"| {r['study_id']} | [{r['study_title']}]({r['source_url']}) | {r['publisher']} | {r['publication_year']} "
            f"| {r['engines_covered']} | {r['key_finding']} | {r['verification_status']} |"
        )
    md.append("")

    md.append(f"## 4. Actionable AEO / GEO Brand Citation Signals ({len(signals)} signals across 5 pillars)\n")
    by_pillar = collections.defaultdict(list)
    for r in signals:
        by_pillar[r["pillar"]].append(r)
    for pillar, slist in by_pillar.items():
        md.append(f"### {pillar} ({len(slist)} signals)\n")
        md.append("| ID | Signal | ChatGPT | Google AIO | Perplexity | Claude | Evidence | Effort |")
        md.append("|---|---|---|---|---|---|---|---|")
        for r in slist:
            md.append(
                f"| {r['signal_id']} | {r['signal_name']} | {r['chatgpt_impact']} | {r['google_aio_impact']} "
                f"| {r['perplexity_impact']} | {r['claude_impact']} | {r['evidence_basis']} | {r['implementation_effort']} |"
            )
        md.append("")

    md.append("## Download & cite the database\n")
    md.append("- **Zenodo (Permanent DOI):** [https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI](https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI)")
    md.append("- **GitHub Repository:** [https://github.com/eon8-data/ai-search-visibility-brand-citation-database](https://github.com/eon8-data/ai-search-visibility-brand-citation-database)")
    md.append("- **Hugging Face Dataset:** [https://huggingface.co/datasets/EON8-Data/ai-search-visibility-brand-citation-database](https://huggingface.co/datasets/EON8-Data/ai-search-visibility-brand-citation-database)")
    md.append("- **Kaggle Dataset:** [https://www.kaggle.com/datasets/eon8data/ai-search-visibility-brand-citation-database](https://www.kaggle.com/datasets/eon8data/ai-search-visibility-brand-citation-database)")
    md.append("- **Interactive Lookup & Safe `robots.txt` App (HF Spaces):** [https://huggingface.co/spaces/EON8-Data/ai-search-visibility-lookup](https://huggingface.co/spaces/EON8-Data/ai-search-visibility-lookup)\n")
    md.append("### How to cite\n")
    md.append("> EON8 Research Team (2026). *AI Search Visibility & Brand Citation Database* (Version 1.0) [Data set]. EON8. https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI\n")
    md.append("```bibtex\n@dataset{eon8_2026_ai_search_visibility_citations,\n  author    = {{EON8 Research Team}},\n  title     = {AI Search Visibility \\& Brand Citation Database},\n  year      = {2026},\n  version   = {1.0},\n  publisher = {EON8},\n  doi       = {10.5281/zenodo.PENDING_CONCEPT_DOI},\n  url       = {https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI}\n}\n```\n")

    md.append("## Sources\n")
    md.append("- **AI Vendor Docs:** OpenAI (`platform.openai.com/docs/gptbot`, `openai.com/chatgpt/search-product-discovery/`), Google Search Central (`ai-features`, `google-extended`), Anthropic Help Center (`9553535`), Perplexity Docs (`perplexity-crawlers`), Apple Support (`119829`), Microsoft Bing Webmaster Tools, Meta for Developers (`web-crawlers`), Amazon Developer Support (`amazonbot`), Brave Search API, Kagi Help, Common Crawl (`ccbot`), Cloudflare Radar.")
    md.append("- **Open Web Standards:** IETF RFC 9309 (Robots Exclusion Protocol), Schema.org, IndexNow (`indexnow.org`), `llmstxt.org`.")
    md.append("- **Empirical Benchmark Studies:** Princeton/Georgia Tech/IIT Delhi/AI2 (*GEO: Generative Engine Optimization*, arXiv:2311.09735 / KDD '24), Pew Research Center (July 22, 2025), Ahrefs (*AI Overviews Reduce Clicks* & Brand Radar), Semrush (*Impact of AI Search on SEO Traffic*), Seer Interactive, BrightEdge, Profound, Search Engine Land. Full URL directory in `SOURCES.md`.\n")
    md.append("## A note on this guide\n")
    md.append("Authored by **EON8 Research Team** (*Research and Development, [EON8](https://www.eon8.com/)*). Last checked: **November 25, 2026**. EON8 provides the [AI Visibility, AEO/GEO and ChatGPT Ads services](https://www.eon8.com/chatgpt-ads-agency/) referenced on this page and is not affiliated with any AI search vendor listed above.\n")

    md_text = "\n".join(md)
    with open(os.path.join(ROOT, "blog", "article.md"), "w", encoding="utf-8") as f:
        f.write(md_text)

    # --- WordPress-ready HTML version with 100% row parity across all 4 tables ---
    h = []
    h.append("<!-- EON8 WordPress Article Body — AI Search Visibility & Brand Citation Database (v1.0) -->")
    h.append("<article class=\"eon8-dataset-guide\">")
    h.append(f"<p class=\"lead\">A free, primary-sourced four-table open dataset covering <strong>{len(engines)} AI search engines, {len(crawlers)} official AI crawler tokens, {len(studies)} published brand citation studies &amp; specs, and {len(signals)} AEO/GEO visibility signals</strong> ({total_rows} records / {total_cells:,} data points), licensed under CC BY 4.0.</p>")
    h.append("<blockquote><strong>Independent research by EON8 Research Team (Research and Development, EON8).</strong> Zero fabricated citation scores — every row links to official vendor documentation, published empirical studies, or open standards.</blockquote>")

    h.append("<div style=\"display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:12px;margin:20px 0;\">")
    for num, lbl in [
        (len(engines), "AI Search &amp; Answer Engines"),
        (len(crawlers), "AI Crawler &amp; Opt-Out Tokens"),
        (len(studies), "Published Studies &amp; Specs"),
        (len(signals), "AEO / GEO Citation Signals"),
        (f"{total_ver}/{total_rows}", "Primary-Verified Records"),
    ]:
        h.append(f"<div style=\"border:1px solid #dbe3ef;border-radius:8px;padding:14px;background:#f8fafc;\"><div style=\"font-size:26px;font-weight:700;color:#102044;\">{num}</div><div style=\"font-size:13px;color:#5b6b82;\">{lbl}</div></div>")
    h.append("</div>")

    # Table 1 Accordion: Engines
    h.append(f"<details open style=\"margin:14px 0;border:1px solid #dbe3ef;border-radius:8px;padding:12px 14px;\"><summary style=\"cursor:pointer;font-weight:700;color:#102044;\">1. AI Search &amp; Answer Engines ({len(engines)} engines)</summary>")
    h.append("<div style=\"overflow-x:auto;margin-top:10px;\"><table style=\"width:100%;border-collapse:collapse;font-size:13px;\"><thead><tr style=\"background:#102044;color:#fff;\"><th style=\"padding:8px;text-align:left;\">Engine</th><th style=\"padding:8px;text-align:left;\">Search / Fetcher / Training</th><th style=\"padding:8px;text-align:left;\">Attribution &amp; Ads</th><th style=\"padding:8px;text-align:left;\">Check</th></tr></thead><tbody>")
    for r in engines:
        h.append(
            f"<tr style=\"border-top:1px solid #dbe3ef;\"><td style=\"padding:8px;\"><strong>{esc(r['engine_name'])}</strong> ({esc(r['engine_id'])})<br><small>{esc(r['vendor'])}</small></td>"
            f"<td style=\"padding:8px;\"><code>{esc(r['search_bot_token'])}</code> / <code>{esc(r['user_fetcher_token'])}</code> / <code>{esc(r['training_opt_out_token'])}</code></td>"
            f"<td style=\"padding:8px;\">{esc(r['utm_or_referer_tracking'])}<br><small>Ads: {esc(r['ads_or_sponsored_units'])}</small></td>"
            f"<td style=\"padding:8px;\">{esc(r['verification_status'])}</td></tr>"
        )
    h.append("</tbody></table></div></details>")

    # Table 2 Accordion: Crawlers
    h.append(f"<details style=\"margin:14px 0;border:1px solid #dbe3ef;border-radius:8px;padding:12px 14px;\"><summary style=\"cursor:pointer;font-weight:700;color:#102044;\">2. AI Crawler &amp; robots.txt Token Registry ({len(crawlers)} tokens)</summary>")
    h.append("<div style=\"overflow-x:auto;margin-top:10px;\"><table style=\"width:100%;border-collapse:collapse;font-size:13px;\"><thead><tr style=\"background:#102044;color:#fff;\"><th style=\"padding:8px;text-align:left;\">Token</th><th style=\"padding:8px;text-align:left;\">Vendor &amp; Role</th><th style=\"padding:8px;text-align:left;\">Hurts Citations?</th><th style=\"padding:8px;text-align:left;\">Recommended Action</th></tr></thead><tbody>")
    for r in crawlers:
        h.append(
            f"<tr style=\"border-top:1px solid #dbe3ef;\"><td style=\"padding:8px;\"><code>{esc(r['user_agent_token'])}</code> ({esc(r['crawler_id'])})</td>"
            f"<td style=\"padding:8px;\">{esc(r['vendor'])} · {esc(r['crawler_role'])}</td>"
            f"<td style=\"padding:8px;\">{esc(r['blocks_ai_citations_if_disallowed'])}</td>"
            f"<td style=\"padding:8px;\">{esc(r['recommended_geo_action'])}</td></tr>"
        )
    h.append("</tbody></table></div></details>")

    # Table 3 Accordion: Studies
    h.append(f"<details style=\"margin:14px 0;border:1px solid #dbe3ef;border-radius:8px;padding:12px 14px;\"><summary style=\"cursor:pointer;font-weight:700;color:#102044;\">3. Published Empirical Citation Studies &amp; Standards ({len(studies)} entries)</summary>")
    h.append("<div style=\"overflow-x:auto;margin-top:10px;\"><table style=\"width:100%;border-collapse:collapse;font-size:13px;\"><thead><tr style=\"background:#102044;color:#fff;\"><th style=\"padding:8px;text-align:left;\">Study / Spec</th><th style=\"padding:8px;text-align:left;\">Key Finding</th><th style=\"padding:8px;text-align:left;\">Check</th></tr></thead><tbody>")
    for r in studies:
        h.append(
            f"<tr style=\"border-top:1px solid #dbe3ef;\"><td style=\"padding:8px;\"><a href=\"{esc(r['source_url'])}\" target=\"_blank\" rel=\"noopener\"><strong>{esc(r['study_title'])}</strong></a> ({esc(r['study_id'])})<br><small>{esc(r['publisher'])} ({esc(r['publication_year'])})</small></td>"
            f"<td style=\"padding:8px;\">{esc(r['key_finding'])}</td>"
            f"<td style=\"padding:8px;\">{esc(r['verification_status'])}</td></tr>"
        )
    h.append("</tbody></table></div></details>")

    # Table 4 Accordion: Signals
    h.append(f"<details style=\"margin:14px 0;border:1px solid #dbe3ef;border-radius:8px;padding:12px 14px;\"><summary style=\"cursor:pointer;font-weight:700;color:#102044;\">4. Actionable AEO / GEO Brand Citation Signals ({len(signals)} signals)</summary>")
    h.append("<div style=\"overflow-x:auto;margin-top:10px;\"><table style=\"width:100%;border-collapse:collapse;font-size:13px;\"><thead><tr style=\"background:#102044;color:#fff;\"><th style=\"padding:8px;text-align:left;\">Signal</th><th style=\"padding:8px;text-align:left;\">ChatGPT</th><th style=\"padding:8px;text-align:left;\">Google AIO</th><th style=\"padding:8px;text-align:left;\">Perplexity</th><th style=\"padding:8px;text-align:left;\">Claude</th></tr></thead><tbody>")
    for r in signals:
        h.append(
            f"<tr style=\"border-top:1px solid #dbe3ef;\"><td style=\"padding:8px;\"><strong>{esc(r['signal_name'])}</strong> ({esc(r['signal_id'])})<br><small>{esc(r['pillar'])} · {esc(r['evidence_basis'])}</small></td>"
            f"<td style=\"padding:8px;\">{esc(r['chatgpt_impact'])}</td><td style=\"padding:8px;\">{esc(r['google_aio_impact'])}</td>"
            f"<td style=\"padding:8px;\">{esc(r['perplexity_impact'])}</td><td style=\"padding:8px;\">{esc(r['claude_impact'])}</td></tr>"
        )
    h.append("</tbody></table></div></details>")

    h.append("<div style=\"margin:24px 0;padding:20px;background:#eef3ff;border-left:4px solid #174ce9;border-radius:8px;\">")
    h.append("<h3 style=\"margin-top:0;color:#102044;\">Want to audit your brand's citations across ChatGPT, Google AI Overviews, Perplexity &amp; Claude?</h3>")
    h.append("<p style=\"margin-bottom:12px;\">EON8 helps brands establish a 90-day AI visibility baseline, fix crawler &amp; schema blockers, earn high-authority citations, and pair organic AEO/GEO with ChatGPT Ads.</p>")
    h.append("<a href=\"https://www.eon8.com/chatgpt-ads-agency/\" style=\"display:inline-block;background:#174ce9;color:#fff;padding:10px 18px;border-radius:6px;font-weight:600;text-decoration:none;\">Explore EON8 AI Visibility &amp; ChatGPT Ads Services</a>")
    h.append("</div>")

    h.append("<h2>Sources &amp; Attribution</h2>")
    h.append("<p><strong>Primary vendor docs:</strong> OpenAI, Google Search Central, Anthropic, Perplexity, Apple Support, Microsoft Bing Webmaster Tools, Meta for Developers, Amazon Developer Support, Brave Search API, Kagi Help, Common Crawl, Cloudflare Radar. <strong>Standards:</strong> IETF RFC 9309, Schema.org, IndexNow, llmstxt.org. <strong>Published studies:</strong> Princeton/Georgia Tech GEO (arXiv:2311.09735), Pew Research Center (2025), Ahrefs, Semrush, Seer Interactive, BrightEdge, Profound, Search Engine Land. Full URLs in <code>SOURCES.md</code>.</p>")
    h.append("<p><em>Authored by <strong>EON8 Research Team</strong> (Research and Development, <a href=\"https://www.eon8.com/\">EON8</a>). Last checked: 25 November 2026.</em></p>")
    h.append("</article>")

    with open(os.path.join(ROOT, "blog", "article.html"), "w", encoding="utf-8") as f:
        f.write("\n".join(h))

    print(f"Generated blog/article.md ({len(md_text)} chars) and blog/article.html with 100% parity across all {total_rows} records.")


if __name__ == "__main__":
    generate()
