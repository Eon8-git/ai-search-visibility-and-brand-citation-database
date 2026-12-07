# AI Search Visibility & Brand Citation Database: 15 Engines, 28 Crawlers & 18 Studies Compared (2026 Dataset)

A free, citable four-table open dataset documenting **15 AI search & answer engines, 28 official AI crawler and `robots.txt` control tokens, 18 published empirical brand citation benchmark studies & specs, and 32 AEO/GEO visibility signals** (93 total records / 1,549 structured data points), released as **Version 1.0** in November 2026.

> **Primary-sourced independent research.** Compiled by **EON8 Research Team** (*Research and Development, [EON8](https://www.eon8.com/)*) under **CC BY 4.0**. Zero fabricated citation scores: every row links directly to official vendor documentation, peer-reviewed or published studies, or open web standards.

## The short answer

- **Separate search bots from training bots:** Out of 28 tracked tokens, **17 directly power live AI search citations or real-time user fetches** (blocking them kills brand visibility), whereas **8 training-only tokens** (`GPTBot`, `ClaudeBot`, `Applebot-Extended`, `Meta-ExternalAgent`, `MistralAI-Training`, `CCBot`, `Bytespider`, `GoogleOther`) can be disallowed without erasing real-time search citations.
- **Most non-Google AI crawlers do not execute heavy JavaScript:** `OAI-SearchBot`, `Claude-SearchBot`, and `PerplexityBot` rely on raw server-rendered HTML for tables, pricing, and structured claims.
- **AI summaries cut raw CTR, but cited visitors convert far higher:** Pew Research (July 2025) measured traditional link clicks falling roughly in half (~8% vs. ~15%) when Google AI summaries appear, while Semrush found AI-referred visitors convert up to **4.4x higher** than standard organic traffic.
- **Every AI engine trusts different third-party sources:** ChatGPT leans heavily toward Wikipedia and authoritative publications, Perplexity favors Reddit (~40%+ in baseline studies), and Google AI Overviews draws heavily from YouTube, Reddit, and organic top-10 pages.
- **`/llms.txt` is optional, not a ranking factor:** Neither Google Search Central nor OpenAI treats `/llms.txt` as a search citation requirement; clean `robots.txt`, SSR HTML, JSON-LD, original statistics, and third-party brand corroboration remain decisive.

## Key Dataset Numbers (v1.0 — Checked 2026-11-25)

| Table | Records | Columns | Structured Data Points | Primary-Verified |
|---|---:|---:|---:|---:|
| `engines.csv` | **15** | 21 | 315 | 11 / 15 |
| `crawlers.csv` | **28** | 16 | 448 | 20 / 28 |
| `studies.csv` | **18** | 17 | 306 | 13 / 18 |
| `signals.csv` | **32** | 15 | 480 | 25 / 32 |
| **Total** | **93** | **69 fields** | **1,549** | **69 / 93 (74.2%)** |

## 1. AI Search & Answer Engines Compared (15 engines)

| ID | Engine | Vendor | Search Bot | User Fetcher | Training Opt-Out | Attribution | Ads | Check |
|---|---|---|---|---|---|---|---|---|
| ENG-001 | **ChatGPT Search** | OpenAI | `OAI-SearchBot` | `ChatGPT-User` | `GPTBot` | utm_source=chatgpt.com appended to outbound links | Y | verified |
| ENG-002 | **Google AI Overviews** | Google | `Googlebot` | `Googlebot` | `Google-Extended` | Standard Google Search Referer (no dedicated AIO UTM; tracked via Search Console) | Y | verified |
| ENG-003 | **Google AI Mode** | Google | `Googlebot` | `Googlebot` | `Google-Extended` | Standard Google Referer (aggregated in Google Search Console Web performance) | Y | verified |
| ENG-004 | **Google Gemini (Web Grounding)** | Google | `Googlebot` | `Google-Extended` | `Google-Extended` | gemini.google.com Referer (varies by app/mobile webview) | N | verified |
| ENG-005 | **Perplexity AI** | Perplexity | `PerplexityBot` | `Perplexity-User` | `none_separate` | perplexity.ai Referer (UTM on select surfaces) | Y | verified |
| ENG-006 | **Claude Web Search** | Anthropic | `Claude-SearchBot` | `Claude-User` | `ClaudeBot` | claude.ai Referer (often stripped in mobile/desktop apps) | N | verified |
| ENG-007 | **Microsoft Copilot Search** | Microsoft | `Bingbot` | `Bingbot` | `NOCACHE / NOARCHIVE meta controls` | bing.com / copilot.microsoft.com Referer | Y | verified |
| ENG-008 | **Meta AI Search** | Meta | `meta-webindexer` | `Meta-ExternalFetcher` | `Meta-ExternalAgent` | meta.ai / l.facebook.com / in-app browser Referer | unclear | verified |
| ENG-009 | **Apple Intelligence & Siri Web Answers** | Apple | `Applebot` | `Applebot` | `Applebot-Extended` | Direct / Safari Spotlight (typically stripped Referer) | N | verified |
| ENG-010 | **Mistral Le Chat** | Mistral AI | `MistralAI-Index` | `MistralAI-User` | `MistralAI-Training` | chat.mistral.ai Referer | N | unverified |
| ENG-011 | **Brave Answers & Leo** | Brave | `Bravebot` | `Bravebot` | `none_separate` | search.brave.com Referer (privacy-minimized) | Y | verified |
| ENG-012 | **DuckDuckGo DuckAssist & Duck.ai** | DuckDuckGo | `DuckDuckBot` | `DuckAssistBot` | `none_separate` | duckduckgo.com Referer (no query string) | Y | unverified |
| ENG-013 | **You.com** | You.com | `YouBot` | `YouBot` | `none_separate` | you.com Referer | N | unverified |
| ENG-014 | **Kagi Assistant & Quick Answer** | Kagi | `Kagibot` | `Kagibot` | `none_separate` | kagi.com Referer (privacy-minimized) | N | verified |
| ENG-015 | **Grok Web Search** | xAI | `unclear` | `unclear` | `none_separate` | grok.com / x.com Referer | unclear | unverified |

> **Need a baseline of how often ChatGPT, Claude, Gemini & Perplexity cite your brand?** Explore [EON8's Multi-Platform AI Visibility & ChatGPT Ads Agency](https://www.eon8.com/chatgpt-ads-agency/).

## 2. Complete AI Crawler & `robots.txt` Token Registry (28 tokens)

| ID | Token | Vendor | Role | Hurts Citations? | Training? | JS Exec | Recommended GEO Action | Check |
|---|---|---|---|---|---|---|---|---|
| BOT-001 | `OAI-SearchBot` | OpenAI | search_indexing | Y | N | N | allow_for_visibility | verified |
| BOT-002 | `ChatGPT-User` | OpenAI | user_triggered_fetcher | Y | N | N | allow_for_live_fetch | verified |
| BOT-003 | `GPTBot` | OpenAI | model_training | N | Y | N | policy_choice_safe_to_block | verified |
| BOT-004 | `Claude-SearchBot` | Anthropic | search_indexing | Y | N | N | allow_for_visibility | verified |
| BOT-005 | `Claude-User` | Anthropic | user_triggered_fetcher | Y | N | N | allow_for_live_fetch | verified |
| BOT-006 | `ClaudeBot` | Anthropic | model_training | N | Y | N | policy_choice_safe_to_block | verified |
| BOT-007 | `PerplexityBot` | Perplexity | search_indexing | Y | N | N | allow_for_visibility | verified |
| BOT-008 | `Perplexity-User` | Perplexity | user_triggered_fetcher | Y | N | N | allow_for_live_fetch | verified |
| BOT-009 | `Googlebot` | Google | hybrid_search_and_ai | Y | N | Y | allow_for_visibility | verified |
| BOT-010 | `Google-Extended` | Google | training_control_token | partial | Y | N | evaluate_case_by_case | verified |
| BOT-011 | `GoogleOther` | Google | model_training | N | unclear | N | policy_choice_safe_to_block | verified |
| BOT-012 | `Applebot` | Apple | hybrid_search_and_ai | Y | N | Y | allow_for_visibility | verified |
| BOT-013 | `Applebot-Extended` | Apple | training_control_token | N | Y | N | policy_choice_safe_to_block | verified |
| BOT-014 | `Bingbot` | Microsoft | hybrid_search_and_ai | Y | unclear | Y | allow_for_visibility | verified |
| BOT-015 | `MicrosoftPreview` | Microsoft | user_triggered_fetcher | N | N | N | allow_for_live_fetch | unverified |
| BOT-016 | `Meta-ExternalAgent` | Meta | model_training | N | Y | N | policy_choice_safe_to_block | verified |
| BOT-017 | `Meta-ExternalFetcher` | Meta | user_triggered_fetcher | Y | N | N | allow_for_live_fetch | verified |
| BOT-018 | `meta-webindexer` | Meta | search_indexing | Y | N | N | allow_for_visibility | verified |
| BOT-019 | `MistralAI-Index` | Mistral AI | search_indexing | Y | N | N | allow_for_visibility | unverified |
| BOT-020 | `MistralAI-User` | Mistral AI | user_triggered_fetcher | Y | N | N | allow_for_live_fetch | unverified |
| BOT-021 | `MistralAI-Training` | Mistral AI | model_training | N | Y | N | policy_choice_safe_to_block | unverified |
| BOT-022 | `Amazonbot` | Amazon | hybrid_search_and_ai | partial | Y | N | evaluate_case_by_case | verified |
| BOT-023 | `Amzn-SearchBot` | Amazon | search_indexing | Y | N | N | allow_for_visibility | unverified |
| BOT-024 | `DuckAssistBot` | DuckDuckGo | user_triggered_fetcher | Y | N | N | allow_for_live_fetch | unverified |
| BOT-025 | `DuckDuckBot` | DuckDuckGo | search_indexing | Y | N | N | allow_for_visibility | verified |
| BOT-026 | `YouBot` | You.com | search_indexing | Y | N | N | allow_for_visibility | unverified |
| BOT-027 | `CCBot` | Common Crawl | model_training | N | Y | N | policy_choice_safe_to_block | verified |
| BOT-028 | `Bytespider` | ByteDance | model_training | N | Y | N | policy_choice_safe_to_block | unverified |

*Use our live **Safe `robots.txt` Builder** inside the [Hugging Face Space Lookup App](https://huggingface.co/spaces/EON8-Data/ai-search-visibility-lookup) to generate a copy-paste `robots.txt` straight from `crawlers.csv`.*

## 3. Published Empirical Brand Citation Studies & Open Standards (18 entries)

| ID | Study / Standard | Publisher | Year | Engines | Key Finding | Check |
|---|---|---|---|---|---|---|
| STD-001 | [GEO: Generative Engine Optimization (arXiv:2311.09735 / ACM SIGKDD '24)](https://arxiv.org/abs/2311.09735) | Princeton University, Georgia Tech, IIT Delhi & Allen Institute for AI | 2024 | Perplexity.ai & GEO-bench generative engines | Adding authoritative citations, direct quotations, and verifiable statistics boosted source visibility in generative engine answers by up to 30%–40%, whereas traditional keyword stuffing degraded visibility. | verified |
| STD-002 | [Google Users Are Less Likely to Click on Links When an AI Summary Appears in the Results](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/) | Pew Research Center | 2025 | Google AI Overviews | Users clicked a traditional search link in ~8% of visits when an AI summary appeared vs. ~15% without one, clicked links inside the AI summary itself only ~1% of the time, and ended browsing ~26% of the time. | verified |
| STD-003 | [AI Overviews Reduce Clicks (Ahrefs CTR Impact Study & 2026 Update)](https://ahrefs.com/blog/ai-overviews-reduce-clicks/) | Ahrefs | 2025 | Google AI Overviews | Presence of a Google AI Overview correlated with a 34.5% drop in position #1 organic CTR in Ahrefs' initial 2025 study, widening up to ~58% in follow-up updates as AIO formats expanded. | verified |
| STD-004 | [Brand Mentions vs. Backlinks: Factors Correlated with AI Search Visibility](https://ahrefs.com/blog) | Ahrefs (Brand Radar Research) | 2025 | Google AI Overviews, ChatGPT, Perplexity | Branded web mentions, branded anchor text, and brand search volume showed stronger correlation with AI Overview brand visibility than traditional backlink counts alone; AIOs appeared on ~83% of branded queries. | unverified |
| STD-005 | [We Studied the Impact of AI Search on SEO Traffic (Conversion Value Study)](https://www.semrush.com/blog/we-studied-the-impact-of-ai-search-on-seo-traffic-heres-what-we-learned/) | Semrush | 2025 | ChatGPT Search, Perplexity, Google AI Overviews | Average AI search visitors converted at up to 4.4x the rate of traditional organic search visitors because multi-turn AI conversations pre-qualify buyers before they click a brand citation. | verified |
| STD-006 | [Longitudinal AI Overviews Organic & Paid CTR Study (2025–2026)](https://www.seerinteractive.com/) | Seer Interactive | 2026 | Google AI Overviews | Organic CTR dropped sharply on queries triggering AI Overviews, but brands explicitly cited inside the AI Overview recovered substantially higher CTR and share of clicks than uncited page-one results. | unverified |
| STD-007 | [Generative Parser & Organic Top-10 Citation Convergence Research](https://www.brightedge.com/) | BrightEdge | 2025 | Google AI Overviews | Over 54% of Google AI Overview citations drew from URLs already ranking in the organic top 10, with highest convergence in Healthcare and Education and rapid growth on branded/product queries. | unverified |
| STD-008 | [AI Platform Citation Patterns & Cross-Engine Overlap Analysis](https://www.tryprofound.com/) | Profound | 2025 | ChatGPT, Perplexity, Google AI Overviews, Claude, Microsoft Copilot | Citation overlap across ChatGPT, Perplexity, and Google AIO is low; ChatGPT leaned heavily toward Wikipedia while Perplexity favored Reddit (~40%+), and AI citation authority decays quickly without content updates. | unverified |
| STD-009 | [Top Cited Domains Across ChatGPT, Perplexity & Google AI Overviews (Reddit, Wikipedia, YouTube)](https://searchengineland.com/) | Semrush / Peec AI / Search Engine Roundtable Syntheses | 2026 | ChatGPT, Perplexity, Google AI Overviews | Across large-scale prompt tracking, Reddit, YouTube, Wikipedia, LinkedIn, and B2B review sites (G2/Yelp) dominate third-party citations, with YouTube strongest in Google AIO, Reddit in Perplexity, and Wikipedia in ChatGPT. | unverified |
| STD-010 | [Cloudflare Radar AI Bot Traffic & Crawl-to-Referral Telemetry](https://radar.cloudflare.com/) | Cloudflare | 2026 | OpenAI, Anthropic, Perplexity, Google, ByteDance, Meta crawlers | AI crawlers account for a rapidly growing share of global bot traffic, while crawl-to-referral ratios vary dramatically between training scrapers (high crawl, near-zero clicks) and search bots (OAI-SearchBot, PerplexityBot). | verified |
| STD-011 | [Google Search Central Official Guidance: AI Features and Your Website](https://developers.google.com/search/docs/appearance/ai-features) | Google | 2025 | Google AI Overviews & Google AI Mode | Google confirms no special AI-only markup or llms.txt file is required for AI Overviews or AI Mode; standard Search indexing, crawlability, structured data matching visible text, and helpful content govern eligibility. | verified |
| STD-012 | [OpenAI ChatGPT Search Product Discovery & Crawler Separation Specification](https://openai.com/chatgpt/search-product-discovery/) | OpenAI | 2025 | ChatGPT Search | OpenAI formally separates OAI-SearchBot (search citations) from GPTBot (training), appends utm_source=chatgpt.com to outbound citation links, and allows merchants to submit product feeds for organic shopping discovery. | verified |
| STD-013 | [The /llms.txt Proposal: Markdown Site Index for LLM Inference](https://llmstxt.org/) | Answer.AI (Jeremy Howard) | 2024 | Coding agents, developer assistants & emerging LLM fetchers | Defines a root /llms.txt (and /llms-full.txt) Markdown summary helping LLMs and coding agents consume concise site documentation cleanly without HTML boilerplate, though major search engines have not made it a ranking signal. | verified |
| STD-014 | [RFC 9309: Robots Exclusion Protocol (REP)](https://www.rfc-editor.org/rfc/rfc9309) | IETF | 2022 | All compliant search and AI web crawlers | Formalizes longest-match path precedence, user-agent matching, caching (up to 24h), and HTTP status handling for robots.txt — the primary technical control separating AI search citation bots from training bots. | verified |
| STD-015 | [IndexNow Open Instant-Indexing Protocol](https://www.indexnow.org/) | Microsoft Bing, Yandex & Participating Engines | 2021 | Bing, Microsoft Copilot Search & Bing-backed AI assistants | Allows publishers to push real-time URL creation, update, and deletion pings to participating search engines, accelerating content freshness in Bing and Copilot AI answers. | verified |
| STD-016 | [Schema.org Structured Data Vocabulary for Entities, Datasets & FAQs](https://schema.org/) | Schema.org Community Group (Google, Microsoft, Yahoo, Yandex) | 2026 | Google AI Overviews/Mode, Bing Copilot, ChatGPT Search, Applebot | JSON-LD markup (Organization, Product, LocalBusiness, FAQPage, Dataset, Article, sameAs) unambiguously connects brand entities across official sites, Wikipedia/Wikidata, social profiles, and open datasets. | verified |
| STD-017 | [Google-Extended & Applebot-Extended Opt-Out Token Documentation](https://developers.google.com/search/docs/crawling-indexing/google-extended) | Google & Apple | 2024 | Google Gemini, Vertex AI, Apple Intelligence / Siri | Both Google (Google-Extended) and Apple (Applebot-Extended) establish non-crawling robots.txt tokens letting publishers block foundation model training without sacrificing traditional web search rankings. | verified |
| STD-018 | [Anthropic Three-Bot Architecture (ClaudeBot, Claude-SearchBot, Claude-User)](https://support.anthropic.com/en/articles/9553535-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Anthropic | 2025 | Claude Web Search & Claude model training | Anthropic mirrors OpenAI's three-agent model by separating bulk training (ClaudeBot), search indexing (Claude-SearchBot), and user-triggered page fetches (Claude-User), backed by a public IP JSON feed. | verified |

## 4. Actionable AEO / GEO Brand Citation Signals (32 signals across 5 pillars)

### Crawl & Indexing (7 signals)

| ID | Signal | ChatGPT | Google AIO | Perplexity | Claude | Evidence | Effort |
|---|---|---|---|---|---|---|---|
| SIG-001 | Explicitly allow AI search-index bots in robots.txt (OAI-SearchBot, Claude-SearchBot, PerplexityBot, Googlebot, Bingbot) | high | high | high | high | vendor_documented | low |
| SIG-002 | Allow user-triggered AI fetchers (ChatGPT-User, Claude-User, Perplexity-User, Meta-ExternalFetcher) | high | low | high | high | vendor_documented | low |
| SIG-003 | Server-side rendering (SSR/SSG) for core text, tables & metadata | high | medium | high | high | vendor_documented | medium |
| SIG-004 | WAF / CDN verified-bot allowlisting using official IP JSON feeds | high | high | high | high | vendor_documented | medium |
| SIG-005 | Bing Webmaster Tools & IndexNow instant-push integration | high | low | medium | medium | vendor_documented | low |
| SIG-006 | XML sitemaps with accurate <lastmod> dates and clean 200 canonical URLs | high | high | high | high | vendor_documented | low |
| SIG-007 | Fast TTFB & clean HTTP status codes (no soft-404s or login walls on public docs) | medium | high | high | medium | industry_consensus | medium |

### Structured Data & Entity (7 signals)

| ID | Signal | ChatGPT | Google AIO | Perplexity | Claude | Evidence | Effort |
|---|---|---|---|---|---|---|---|
| SIG-008 | Organization JSON-LD with consistent @id and cross-platform sameAs links | high | high | medium | medium | vendor_documented | low |
| SIG-009 | Product, Offer & AggregateRating JSON-LD matching visible page text | high | high | medium | medium | vendor_documented | medium |
| SIG-010 | LocalBusiness schema + verified Google Business Profile, Bing Places & Apple Business Connect | high | high | high | medium | vendor_documented | low |
| SIG-011 | Dataset JSON-LD + open CSV downloads across GitHub, Zenodo (DOI), Hugging Face & Kaggle | high | high | high | high | industry_consensus | high |
| SIG-012 | FAQPage, Article & Author/Person schema with clear credentials and dateModified | medium | high | medium | medium | vendor_documented | low |
| SIG-013 | Wikipedia / Wikidata entity presence (where notable) & consistent brand naming | high | medium | medium | medium | empirical_study | high |
| SIG-014 | Root /llms.txt & /llms-full.txt Markdown documentation index | low | not_supported | unclear | medium | emerging_standard | low |

### Content & Passage Structure (7 signals)

| ID | Signal | ChatGPT | Google AIO | Perplexity | Claude | Evidence | Effort |
|---|---|---|---|---|---|---|---|
| SIG-015 | Original quantitative statistics with explicit methodology and source attribution | high | high | high | high | empirical_study | medium |
| SIG-016 | Direct expert quotations and primary-source references inline | high | medium | high | high | empirical_study | low |
| SIG-017 | Answer-first opening paragraphs & self-contained passage chunks (40–120 words) | high | high | high | high | industry_consensus | low |
| SIG-018 | Semantic HTML comparison tables (<table>, <thead>, <th>) over image-only charts | high | high | high | high | industry_consensus | low |
| SIG-019 | Explicit freshness signals (visible 'Last updated' date, quarterly changelogs, current-year data) | high | high | high | medium | empirical_study | medium |
| SIG-020 | Clear entity-attribute-value statements (e.g., pricing tiers, supported countries, specs, limits) | high | high | high | high | industry_consensus | low |
| SIG-021 | Avoid keyword stuffing, thin AI-spun copy, and unsubstantiated superlatives | high | high | high | high | empirical_study | low |

### Off-Site Brand Authority (6 signals)

| ID | Signal | ChatGPT | Google AIO | Perplexity | Claude | Evidence | Effort |
|---|---|---|---|---|---|---|---|
| SIG-022 | High-frequency branded web mentions across reputable industry publications (Digital PR) | high | high | high | high | empirical_study | high |
| SIG-023 | Authentic participation and peer consensus on Reddit & technical forums | medium | high | high | medium | empirical_study | medium |
| SIG-024 | Structured YouTube tutorials, product demos & accurate transcripts | medium | high | medium | low | empirical_study | medium |
| SIG-025 | Verified B2B & local review profiles (G2, Capterra, Trustpilot, Yelp, Google Reviews) | high | high | high | medium | empirical_study | medium |
| SIG-026 | Organic Top-10 Google & Bing rankings for core commercial and informational topics | medium | high | medium | medium | empirical_study | high |
| SIG-027 | Open-source repositories, technical documentation hubs & LinkedIn thought leadership | high | medium | high | high | industry_consensus | medium |

### Measurement & Governance (5 signals)

| ID | Signal | ChatGPT | Google AIO | Perplexity | Claude | Evidence | Effort |
|---|---|---|---|---|---|---|---|
| SIG-028 | Dedicated GA4 / analytics channel grouping for AI referrals (utm_source=chatgpt.com, perplexity.ai, claude.ai, copilot.microsoft.com) | high | medium | high | high | vendor_documented | low |
| SIG-029 | Server-log & CDN AI bot monitoring (separating search hits vs. training scrapes) | high | high | high | high | vendor_documented | medium |
| SIG-030 | Multi-engine prompt cohort tracking (share of voice, brand mention sentiment & citation URLs) | high | high | high | high | empirical_study | medium |
| SIG-031 | Granular training vs. search robots.txt governance (RFC 9309 + Google-Extended / Applebot-Extended) | high | high | high | high | vendor_documented | low |
| SIG-032 | Self-reported attribution ('How did you hear about us?') + branded search lift tracking | high | high | high | high | empirical_study | low |

## Download & cite the database

- **Zenodo (Permanent DOI):** [https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI](https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI)
- **GitHub Repository:** [https://github.com/eon8-data/ai-search-visibility-brand-citation-database](https://github.com/eon8-data/ai-search-visibility-brand-citation-database)
- **Hugging Face Dataset:** [https://huggingface.co/datasets/EON8-Data/ai-search-visibility-brand-citation-database](https://huggingface.co/datasets/EON8-Data/ai-search-visibility-brand-citation-database)
- **Kaggle Dataset:** [https://www.kaggle.com/datasets/eon8data/ai-search-visibility-brand-citation-database](https://www.kaggle.com/datasets/eon8data/ai-search-visibility-brand-citation-database)
- **Interactive Lookup & Safe `robots.txt` App (HF Spaces):** [https://huggingface.co/spaces/EON8-Data/ai-search-visibility-lookup](https://huggingface.co/spaces/EON8-Data/ai-search-visibility-lookup)

### How to cite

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

## Sources

- **AI Vendor Docs:** OpenAI (`platform.openai.com/docs/gptbot`, `openai.com/chatgpt/search-product-discovery/`), Google Search Central (`ai-features`, `google-extended`), Anthropic Help Center (`9553535`), Perplexity Docs (`perplexity-crawlers`), Apple Support (`119829`), Microsoft Bing Webmaster Tools, Meta for Developers (`web-crawlers`), Amazon Developer Support (`amazonbot`), Brave Search API, Kagi Help, Common Crawl (`ccbot`), Cloudflare Radar.
- **Open Web Standards:** IETF RFC 9309 (Robots Exclusion Protocol), Schema.org, IndexNow (`indexnow.org`), `llmstxt.org`.
- **Empirical Benchmark Studies:** Princeton/Georgia Tech/IIT Delhi/AI2 (*GEO: Generative Engine Optimization*, arXiv:2311.09735 / KDD '24), Pew Research Center (July 22, 2025), Ahrefs (*AI Overviews Reduce Clicks* & Brand Radar), Semrush (*Impact of AI Search on SEO Traffic*), Seer Interactive, BrightEdge, Profound, Search Engine Land. Full URL directory in `SOURCES.md`.

## A note on this guide

Authored by **EON8 Research Team** (*Research and Development, [EON8](https://www.eon8.com/)*). Last checked: **November 25, 2026**. EON8 provides the [AI Visibility, AEO/GEO and ChatGPT Ads services](https://www.eon8.com/chatgpt-ads-agency/) referenced on this page and is not affiliated with any AI search vendor listed above.
