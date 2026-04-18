# 100hires-growth-project

Growth OS landing page for **100Hires** (see `index.html`) plus a small **research corpus** on **AI-powered SEO content production**: who we follow, what we captured, and how we collected it.

---

## Research: AI-powered SEO content production

### Why these experts (not “first Google result”)

We biased toward **operators**:

- **Systems and shipping:** people who publish frameworks, run communities/products, or show live teardowns—not generic motivational threads.
- **Coverage across the stack:** technical + international SEO, semantic/programmatic architecture, AI-surface measurement (GEO/AEO), and practitioner training at agency scale.
- **Recency:** material pulled in **April 2026** where possible (LinkedIn timestamps vary; video metadata noted per file).

### Who is in the corpus

See the full dossier in [`research/sources.md`](research/sources.md). The ten curated voices are:

1. **Anna York** — AI SEO systems / production workflows.  
2. **Jonathan Boshoff** — agentic SEO + community + shipped assistants.  
3. **Connor Kimball** — AEO / GEO / LLMO consulting and deep dives.  
4. **Chris Raulf** — GEO + enterprise/education positioning.  
5. **Lily Ray** — evidence-led SEO quality & AI-search narratives.  
6. **Aleyda Solís** — technical/international SEO operations; AI visibility telemetry.  
7. **Koray Tuğberk GÜBÜR** — semantic SEO, topical authority, programmatic restraint.  
8. **Kevin Indig** — growth economics + measurement design for AI surfaces.  
9. **Eli Schwartz** — product-led SEO; how AI shifts discovery.  
10. **Nathan Gotch** — agency-scale SEO + AI tooling (Rankability / Gotch SEO).

### What we collected (repository layout)

| Path | Contents |
|------|-----------|
| [`research/sources.md`](research/sources.md) | Expert index, links, “why them,” last reviewed. |
| [`research/youtube-transcripts/`](research/youtube-transcripts/) | Public-caption transcripts (Ahrefs, Semrush, Holistic SEO / Koray, Gotch SEO, Lily Ray collab). |
| [`research/linkedin-posts/`](research/linkedin-posts/) | **Manually** captured public posts, one folder per author. |
| [`research/other/`](research/other/) | Deep links (GEO guide, Bing AI Performance announcement, roadmaps, Growth Memo). |

### How transcripts were fetched (technical)

- **Tooling:** [`scripts/fetch_youtube_transcript.py`](scripts/fetch_youtube_transcript.py) + [`requirements.txt`](requirements.txt) (`youtube-transcript-api` **≥ 1.0**).
- **Run locally (example):**

```bash
python scripts/fetch_youtube_transcript.py VIDEO_ID --channel-slug CHANNEL --slug short-title --title "Full title" --url "https://www.youtube.com/watch?v=VIDEO_ID"
```

- **Limits:** transcripts exist only when creators (or YouTube auto-captions) expose captions; the script errors clearly when none exist.

### How LinkedIn was collected

- **Manual capture** into markdown (permalink, date hint from LinkedIn UI, annotation).  
- **No automated scraping** of LinkedIn (fragile + ToS-sensitive).

### Playbook readiness (what this enables)

Together, the artifacts cover:

- **Workflow:** staged AI automation (Anna), shipped on-page assistants (Jonathan), multilingual scale experiments (Connor transcript), Nathan’s execution-first learning loop.  
- **Measurement:** Bing Webmaster AI Performance (Aleyda), Semrush AI Overviews study talk track, Kevin’s persona methodology for prompt sets.  
- **Risk / quality:** Koray on selective indexing; Lily’s public talks/articles on AI-search hype vs evidence; Eli on default AI surfaces changing distribution.  
- **Formats:** programmatic and enterprise SaaS (Koray), video education (multiple channels).

---

## Local development

- Open `index.html` in a browser, or serve the folder with any static file server.

## Git hygiene

- `.gitignore` ignores `.env`, virtualenvs, and Python cache files if you add API keys later (e.g., optional YouTube Data API metadata enrichment).
