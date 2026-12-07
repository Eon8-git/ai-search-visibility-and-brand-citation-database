# Sources Directory (Version 1.0)

Every row across `engines.csv` (15), `crawlers.csv` (28), `studies.csv` (18), and `signals.csv` (32) links directly to an official vendor document, published study, telemetry portal, or open web specification. All primary references were checked on **2026-11-25** by **EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/)).

## Verification Standard

- `verified` (`69/93` records): Confirmed directly against official vendor crawler docs, open web specifications, or original retrieved study URLs.
- `unverified` (`24/93` records): Retained with authentic vendor or publisher portals while direct crawler documentation or annual study permalinks await audit in v1.1 (2027-Q1).

---

## 1. Official AI Engine & Crawler Vendor Documentation

| Vendor | Document / Resource | Direct URL |
|---|---|---|
| **OpenAI** | OpenAI Crawlers Documentation (`OAI-SearchBot`, `ChatGPT-User`, `GPTBot`) | https://platform.openai.com/docs/gptbot |
| **OpenAI** | ChatGPT Search & Product Discovery | https://openai.com/chatgpt/search-product-discovery/ |
| **OpenAI** | Published Crawler IP JSON Feeds | `https://openai.com/searchbot.json`, `https://openai.com/chatgpt-user.json`, `https://openai.com/gptbot.json` |
| **Google** | Google Search Central — AI Features and Your Website | https://developers.google.com/search/docs/appearance/ai-features |
| **Google** | Google Search Central — `Google-Extended` Product Token | https://developers.google.com/search/docs/crawling-indexing/google-extended |
| **Google** | Google Business Profile Help Center | https://support.google.com/business |
| **Google** | Published Crawler IP JSON Feeds | `https://developers.google.com/static/search/apis/ipranges/googlebot.json`, `https://developers.google.com/static/search/apis/ipranges/special-crawlers.json` |
| **Anthropic** | Claude Crawlers (`Claude-SearchBot`, `Claude-User`, `ClaudeBot`) | https://support.anthropic.com/en/articles/9553535-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler |
| **Anthropic** | Published Crawler IP JSON Feed | `https://claude.com/crawling/bots.json` |
| **Perplexity** | Perplexity Crawlers (`PerplexityBot`, `Perplexity-User`) | https://docs.perplexity.ai/guides/perplexity-crawlers |
| **Perplexity** | Published Crawler IP JSON Feeds | `https://www.perplexity.com/perplexitybot.json`, `https://www.perplexity.com/perplexity-user.json` |
| **Apple** | About Applebot & `Applebot-Extended` | https://support.apple.com/en-us/119829 |
| **Apple** | Published Crawler IP JSON Feed | `https://search.developer.apple.com/applebot.json` |
| **Microsoft** | Bing Webmaster Tools (`Bingbot`) | https://www.bing.com/webmasters |
| **Microsoft** | Published Bingbot IP JSON Feed | `https://www.bing.com/toolbox/bingbot.json` |
| **Meta** | Meta for Developers — Web Crawlers (`Meta-ExternalAgent`, `Meta-ExternalFetcher`, `meta-webindexer`) | https://developers.facebook.com/docs/sharing/webmasters/web-crawlers |
| **Amazon** | Amazon Developer Support — `Amazonbot` | https://developer.amazon.com/support/amazonbot |
| **Brave** | Brave Search API Documentation | https://api-dashboard.search.brave.com/app/documentation |
| **Kagi** | Kagi Search Help Center | https://help.kagi.com/ |
| **Common Crawl** | Common Crawl Bot (`CCBot`) Documentation | https://commoncrawl.org/ccbot |
| **Cloudflare** | Cloudflare Radar — AI Bot Traffic & Telemetry | https://radar.cloudflare.com/ |
| **Mistral AI** | Mistral AI Documentation *(crawler page audit scheduled v1.1)* | https://docs.mistral.ai/ |
| **DuckDuckGo** | DuckDuckGo Help Pages *(DuckAssistBot audit scheduled v1.1)* | https://duckduckgo.com/duckduckgo-help-pages/ |
| **You.com** | YouBot Documentation *(direct audit scheduled v1.1)* | https://about.you.com/youbot/ |
| **xAI** | xAI Official Portal *(no public bot token spec as of 2026-11-25)* | https://x.ai/ |

---

## 2. Open Web & Technical Standards

| Standard / Body | Description | Direct URL |
|---|---|---|
| **IETF RFC 9309** | Robots Exclusion Protocol (REP) | https://www.rfc-editor.org/rfc/rfc9309 |
| **Schema.org** | Structured Data Vocabulary (`Organization`, `Product`, `LocalBusiness`, `Dataset`, `FAQPage`, `Article`) | https://schema.org/ |
| **IndexNow** | Open Instant URL Indexing Protocol (Microsoft Bing / Yandex) | https://www.indexnow.org/ |
| **llmstxt.org** | Proposed `/llms.txt` Markdown Site Index Specification (Jeremy Howard, Answer.AI) | https://llmstxt.org/ |

---

## 3. Published Academic & Industry Empirical Benchmark Studies

| Publisher | Study / Research Focus | Verification | Direct URL |
|---|---|---|---|
| **Princeton / Georgia Tech / IIT Delhi / AI2** | *GEO: Generative Engine Optimization* (ACM SIGKDD '24, arXiv:2311.09735) | `verified` | https://arxiv.org/abs/2311.09735 |
| **Pew Research Center** | *Google Users Are Less Likely to Click on Links When an AI Summary Appears* (July 22, 2025) | `verified` | https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/ |
| **Ahrefs** | *AI Overviews Reduce Clicks* (CTR Impact Study & 2026 updates) | `verified` | https://ahrefs.com/blog/ai-overviews-reduce-clicks/ |
| **Semrush** | *We Studied the Impact of AI Search on SEO Traffic* (4.4x conversion value study) | `verified` | https://www.semrush.com/blog/we-studied-the-impact-of-ai-search-on-seo-traffic-heres-what-we-learned/ |
| **Ahrefs (Brand Radar)** | Brand Mentions vs. Backlinks & ~83% Branded AIO Prevalence | `unverified` *(permalink audit v1.1)* | https://ahrefs.com/blog |
| **Seer Interactive** | Longitudinal AI Overviews Organic & Paid CTR Study (2025–2026) | `unverified` *(permalink audit v1.1)* | https://www.seerinteractive.com/ |
| **BrightEdge** | Generative Parser & Organic Top-10 Citation Convergence (>54%) | `unverified` *(permalink audit v1.1)* | https://www.brightedge.com/ |
| **Profound** | Cross-Engine AI Citation Overlap, Domain Share & Citation Decay | `unverified` *(permalink audit v1.1)* | https://www.tryprofound.com/ |
| **Search Engine Land / Peec AI** | Multi-Engine Citation Share Syntheses (Reddit, Wikipedia, YouTube, LinkedIn) | `unverified` *(synthesis)* | https://searchengineland.com/ |

---

*Compiled by **EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/)). Last checked: 2026-11-25.*
