# AI Conferences & Recorded Talks

Curated list of leading AI conferences with a practical focus (software development, AI engineering, AI adoption, security), with links to their sites and the YouTube channels/playlists where recorded talks are published — for later transcript extraction.

Verified 2026-08-30. Availability legend: **✅ free** = full talks openly on YouTube · **⚠️ partial** = keynotes/subset on YouTube, rest gated · **❌ gated** = not usable for open transcript extraction.

## Already watching

### AI Engineer (World's Fair / Summit)
- Site: https://www.ai.engineer/
- YouTube: https://www.youtube.com/@aiDotEngineer/videos
- The flagship practitioner conference for AI engineers (agents, LLM apps, MCP). ✅ free — full talks from all tracks.
- Agenda (2026, checked 2026-11-10): `https://ai.engineer/{europe,worldsfair,code}/2026/sessions.json` — custom site, static JSON listed in `/llms.txt`, no JS (Miami, Singapore, Paris, NYC and Shanghai have HTML schedules only). robots.txt allows everything but `/speakers/search`; there is no terms page and `/data.md` invites automated use of the documented downloads. Fields: title, speakers, day/time, room, track; no video link. The YouTube titles append " — Speaker, Company", which must be stripped before an exact match.
- Adapter (2026-12-09): `agenda.py ai-engineer` reads the `sessions.json` of Europe, World's Fair and Code Summit 2026, with each speaker's company from the event's `speakers.json`; the channel's " — Names[, Company]" byline must name a session speaker, and every other part must be a session speaker or one of their companies. Seeded 2026-12-09 (`data/seeds/ai-engineer-2026.json`, plan S5): **272 of the 865 agenda sessions** match, fewer than half; the maintainer asked for the seed anyway (the corpus holds only part of the agenda; exact titles, no new rule). 263 seeded, 9 withheld as `would-remove-speakers` (a title fragment such as "Notion's Token Town" guessed as a speaker); speaker gap **90 → 76 of 915**. Why most uploads find no session: Miami, Singapore, Paris, NYC and Shanghai 2026 publish HTML schedules only (no adapter here; NYC alone uploaded much of October); many uploads name only a company ("— Anthropic", "— Braintrust") or several ("— NVIDIA, Unsloth, HuggingFace, Ollama"), which the byline check rejects by design; the rest are channel extras with no session (announcements, survey results, podcasts, interviews, a four-part Claude Managed Agents series). Unmatched report: `.lh/S5/s5-ai-engineer.md`.

### AI Dev (DeepLearning.AI)
- Site: https://ai-dev.deeplearning.ai/
- YouTube: https://www.youtube.com/@Deeplearningai/search?query=AI%20Dev%2026%20x
- DeepLearning.AI's developer conference. ✅ free.
- Agenda (2026, checked 2026-11-10): none for AI Dev 26 x SF, the edition the recordings come from — the site was rebuilt for AI Dev 26 x NYC (30 Nov–1 Dec 2026) and the SF schedule is neither live nor in the Wayback Machine. NYC: https://ai-dev.deeplearning.ai/agenda (Framer, custom; JSON through the `framer-search-index` meta tag, the HTML itself needs JS; robots.txt allows all, no scraping clause in the ticket terms; fields: title, speakers, day; no video link).
- No agenda adapter (plan S5, 2026-12-09): the 47 uploads of 2026 (May, all "AI Dev 26 x SF …") come from the San Francisco edition, whose schedule is neither live nor archived; the NYC agenda that replaced it names other sessions. A title such as "AI Dev 26 x SF | Paige Bailey" names its speaker and is left to the title parser, never guessed from another edition's agenda.

### QCon AI
- Site: https://ai.qconferences.com/
- YouTube: https://www.youtube.com/infoq
- Presentations: https://www.infoq.com/presentations/ (registered as an `"infoq"` source — see below)
- InfoQ/QCon's enterprise production-AI conference. ⚠️ partial — fresh recordings go to the paid Video Pass first; a free subset drips onto the InfoQ channel and https://www.infoq.com/presentations/ over subsequent months.
- InfoQ is the one conference here that publishes its own programme, and its pages carry a **full hand-edited transcript in the HTML**, free to an anonymous client. That is worth its own route: the YouTube side of this conference had 353 talks and 108 transcripts, each bought with a Supadata credit, where the 229 taken from infoq.com cost nothing but the crawl delay. `infoq.py` fetches them; `robots.txt` allows `/presentations/` and asks for `Crawl-delay: 3`, which is the pace it keeps.
- **The year comes from the edition, not the publish date.** InfoQ drips a conference's recordings out for a year afterwards, so `datePublished` is when the video went up rather than when the talk was given — of ten presentations posted in 2026, nine were recorded at QCon San Francisco 2025, QCon London 2025 or QCon AI New York 2025. So enumeration walks `/<edition>/presentations/` (`qcon-london-2026`, `qcon-ai-boston-2026`, `infoq-live-june-2026` …) and each talk takes the year of the edition that listed it.
- **A talk on both InfoQ and YouTube stays one talk.** `infoq.py` matches on title against the channel listing and, on a hit, writes the transcript and the better metadata — a real abstract, the speakers stated rather than guessed off the title, the edition — onto the record that is already there, keeping its YouTube id so the video stays watchable and its transcript stays upgradable to exact timings. Only a presentation YouTube never listed becomes a new record, under an `iq-` id whose link is its InfoQ page.
- That source carries `"scope": "all"`: like the WeAreDevelopers seed, a curated conference programme is not a channel's uploads, and every page under it is a session someone put on a QCon or Dev Summit track. The channel listing above keeps its AI filter.
- Speaker gap (checked 2026-11-10): the 126 talks of 2026 without speakers are not presentations that `infoq.py` failed to match, so there is nothing to fix in it. All 126 come from the InfoQ channel listing and have no InfoQ presentation page: 66 are podcast episodes (their descriptions say so), the rest are interviews, trend reports and retitled uploads ("… EXPOSED", "What 99% of Orgs Get WRONG"). None has an exact `title_key` match in any of the 15 cached editions (232 presentations), and each of the 25 presentations of the 2026 editions already carries its speakers. The names are in the descriptions as prose ("Shweta Vohra and Joseph Stein explore …"), which no heading rule reads, and there is no agenda to take them from.
- Transcripts (checked 2026-12-09, plan S6): InfoQ's own route already covers this conference. The one 2026 upload without captions, `0kZC1o4ttAQ` ("Why Prompting Isn't Enough: Building Stateful AI Architecture", captions turned off), is InfoQ's "Beyond Prompting: Context Engineering and Memory Management for AI Systems at Scale" (Adi Polak, QCon AI New York 2025) under a new title, so no title match could pair them and the talk sat in the corpus twice. `infoq.py`'s `YOUTUBE_ALIASES` now pairs the slug `context-engineering-data` with that id (checked by hand: the speaker named in the upload's description, 3,155 s against 3,156 s), so the derive folds the iq- record and its transcript onto the YouTube record, which takes the edition's year, 2025.

### WeAreDevelopers
- Site: https://www.wearedevelopers.com/en
- YouTube: https://www.youtube.com/@_wearedevs/videos
- Agenda: https://app.wearedevelopers.com/events/16 (World Congress 2026, seeded — see below)
- Europe's largest developer congress (Berlin), heavy AI programming. ✅ free.
- The World Congress recordings are on that channel but **not on its `/videos` tab**, so enumeration cannot reach them: exactly 1 of the 358 congress talks turned up in the 700 videos it lists. Their ids come from the congress agenda API instead, via a private corpus built from that API (`import_kb.py --kb`), and are registered as a `"videos"` source reading `data/seeds/wearedevelopers-wwc26.json`. `import_kb.py` writes that seed; nothing about it touches the network. That source carries `"scope": "all"`, so the whole congress programme is kept — the security, testing, reliability and platform sessions included — while the channel listing above stays filtered to AI talks.
- Agenda (2026, checked 2026-11-10): **restricted, not fetched (ask first).** The Website Terms of Use (clause 6, https://www.wearedevelopers.com/legal/website-terms-of-use) forbid to "scrape, systematically download" any part of the site, although robots.txt allows all but `/admin` and `/auth` and the site offers `/events/<slug>/sessions.md?all=true` exports. Custom platform, JS need unknown, fields unverified. The 52 talks of 2026 without speakers are channel uploads from outside the World Congress (HR and talent events) with pages under `/videos/<id>-<slug>`.
- Speaker gap (plan S5, 2026-12-09): the 52 talks of 2026 without speakers are not World Congress talks (the congress seed of `import_kb.py` gives all 358 of those their speakers). They are channel uploads from outside the congress: "The weekly developer show" (16), HR and talent-event recordings and other shows, whose pages sit under `wearedevelopers.com/videos/<id>`. No agenda adapter: the site is restricted (terms clause 6 forbid scraping; D6, skipped by the maintainer on 2026-11-10), and these shows have no agenda to read anyway.

### AI DevCon (Tessl)
- Site: https://tessl.io/devcon/
- YouTube: https://www.youtube.com/@tessl-ai — [AI DevCon NYC 2026 (unlisted playlist)](https://www.youtube.com/playlist?list=PLfmfepa7S6EM)
- Tessl's conference on AI-native software development. ✅ free.
- Agenda (2026, checked 2026-11-10): Sessionize JSON, `https://sessionize.com/api/v2/dcbso6w5/view/All` (NYC, 2–4 Nov 2026, 65 sessions) and `https://sessionize.com/api/v2/24edz0ti/view/All` (London, 1–2 Jun 2026, 51 sessions); no JS; Sessionize's robots.txt and terms allow it. Fields: title, speakers, start/end, room, a Vimeo `recordingUrl` (NYC only). **tessl.io itself is restricted (ask first):** its terms (https://tessl.io/policies/terms) forbid to "scrape, crawl, index, extract or collect via automated means", so only the Sessionize API may be read. Many YouTube titles are reworded; expect a low exact-match rate. Adapter (2026-12-09): `agenda.py ai-devcon-tessl` reads both Sessionize events (`parse_sessionize`, shared by any Sessionize site). First cut: 46 of 116 sessions matched exactly, below half; the maintainer answered on 2026-12-09 with three more title shapes (a "Speaker: Title" byline; an edition suffix that YouTube's 100-character limit cut short or off; and, as the one exception to exact titles, a cut title of 95 to 100 characters matching the start of its own speaker's agenda title) and asked for the seed even below half. Seeded 2026-12-09: **59 of 116 sessions** match (unchanged after the S3 review discussion tightened the cut-title rules: a recognised cut suffix is matched exactly only, a colon byline gets both cut rules, and the start rule counts every cut upload a session qualifies for); London seed entries carry the London event as `session_page`, since the registered source is the NYC one, 54 seeded, 5 withheld as `would-remove-speakers` (the talk carries a title fragment guessed as a speaker: "Bipolar Disorder", "Vibe Coding", "Connecting Context", "One Brain", "Stop Maintaining"; left for a unit that may change `sync_catalog.py`). **Why the other 57 sessions stay unmatched:** London matches 36 of 51 and NYC 23 of 65. NYC (42 left): the uploads (from 7 Nov) carry an editorial title that rewords the agenda's ("Data Isn't the New Oil. Refined Data Is." for "Data Isn't the New Oil — It's Refined Data", subtitles dropped or swapped), which exact matching cannot tell from another talk, and the agenda's Vimeo `recordingUrl` cannot join a YouTube id. London (15 left): six are not talks with a recording (the welcome, two book signings, Lieven Scheire's "Artificial Intelligence", the party, the close); the others were uploaded under another title (Matthias Lubken's "Piece of PI" without the agenda's "A", Patrick Debois's "The Rise of Agent Enablement" for the long agenda title, Simon Obstbaum & Rob Willoughby's "Why evals are hard …" for "From Vibes to Metrics …", John Groetzinger's upload cut to "Skills Everywhere") or not at all in the corpus (four sessions, one of them a hands-on workshop); one cut upload, "Marc Sloan - Harness engineering beyond code …", names a speaker the agenda does not list for that session (Melanie Brown), so it is a `speaker-conflict`.

## Practitioner AI conferences (top picks)

### LangChain Interrupt
- Site: https://interrupt.langchain.com/
- YouTube: https://www.youtube.com/@LangChain — [Interrupt 2026](https://www.youtube.com/playlist?list=PLfaIDFEXuae2uJrYpdMZz_HbFfCfYIlVR) · [Interrupt 2025](https://www.youtube.com/playlist?list=PLfaIDFEXuae3LIv3FbwVmqxw-s_WqP8iy)
- LangChain's agent conference — production AI agents at Apple, Cisco, LinkedIn, Toyota. ✅ free (also at interrupt.langchain.com/recordings, no signup).
- Agenda (2026, checked 2026-11-10): the live agenda is gone (`/event-agenda` returns 404, the site now advertises Interrupt 27). Speakers survive only in the Wayback copy `https://web.archive.org/web/20260415163845id_/https://interrupt.langchain.com/event-agenda` (Webflow, static HTML, no JSON endpoint, no JS; title, speakers, day, time; about 23 sessions with pre-event working titles that differ from the YouTube titles). The live `/recordings` page lists title, location, year and YouTube URL, without speakers. robots.txt has no Disallow line; the terms are attendance terms with no scraping clause.
- No agenda adapter (plan S5, 2026-12-09): the only agenda with speakers is the Wayback copy of 15 Apr 2026, whose about 23 pre-event working titles differ from the YouTube titles ("Building ToyotaGPT: 50+ Production Agents, …", "… | Interrupt 26"); an exact-title match (D3) finds next to nothing, and a reworded title never matches. The `/recordings` page lists title and YouTube URL without speakers.

### Anthropic — Code with Claude
- Site: https://claude.com/code-with-claude
- YouTube: https://www.youtube.com/@claude — [2026 SF](https://www.youtube.com/playlist?list=PLmWCw1CzcFim2obQ-w3ohbULOfwp5lApR) · [2026 London](https://www.youtube.com/playlist?list=PLmWCw1CzcFilPJdvw6scjHjbBripZWFps) · [2026 Japan](https://www.youtube.com/playlist?list=PLmWCw1CzcFinrtcyN6EMIp6KqrDj8sxD7) · [2025 (on @anthropic-ai)](https://www.youtube.com/playlist?list=PLf2m23nhTg1P5BsOHUOXyQz5RhfUSSVUi)
- Anthropic's developer conference — Claude, Claude Code, MCP, agent building. ✅ free (workshops not published).
- Agenda (2026, checked 2026-11-10): **restricted, not fetched (ask first).** Pages `https://claude.com/code-with-claude/{san-francisco,london,tokyo}[-extended]` and `/code-with-claude/session/<sf|ldn|tyo>-<slug>` (139 session URLs in `sitemap.xml`; custom site, no JSON endpoint confirmed, JS need unknown). robots.txt allows all, but the consumer terms linked from the footer (https://www.anthropic.com/legal/consumer-terms) forbid "to crawl, scrape, or otherwise harvest data" and access "through automated or non-human means" on the Services, which include the websites. Fields unverified (title through the slug only).
- No agenda adapter (D6, decided by the maintainer on 2026-11-10): claude.com/code-with-claude is skipped because the terms that cover the site forbid automated access; no other source lists the 2026 sessions with their speakers. The 59 uploads of 2026 keep only what their titles and descriptions say.
- Transcripts (checked 2026-12-09, plan S6): **no site route** (D6: claude.com is not fetched). The 5 uploads of 2026 without a transcript have YouTube captions turned off ("Subtitles are disabled for this video"); they wait for the opt-in transcription route (plan S7/S8).

### OpenAI DevDay
- Site: https://devday.openai.com/
- YouTube: https://www.youtube.com/@OpenAI — [DevDay 2025](https://www.youtube.com/playlist?list=PLOXw6I10VTv8-mTZk0v7oy1Bxfo3D2K5o) · [2024](https://www.youtube.com/playlist?list=PLOXw6I10VTv_o0ZLpFu2IQyQOho1l-v7y) · [2023](https://www.youtube.com/playlist?list=PLOXw6I10VTv-exVCRuRjbT6bqkfO74rWz) · [2026](https://www.youtube.com/playlist?list=PLVE0XvC14ML8)
- OpenAI's annual developer conference. ✅ free — keynotes + breakouts.

### MCP Dev Summit (Agentic AI Foundation)
- Site: https://events.linuxfoundation.org/mcp-dev-summit-north-america/
- YouTube: https://www.youtube.com/channel/UCgkApalw5crKXOtr_mqtPQg — [NA 2026](https://www.youtube.com/playlist?list=PLjULwdJUtFdhIBhibLEogtK1XYCNaFyFl) · [Europe 2025](https://www.youtube.com/playlist?list=PLjULwdJUtFdjEl2jZif3XgtTgvNDpJFlO) · [May 2025](https://www.youtube.com/playlist?list=PLjULwdJUtFdigAsQ_GMzcPyXaZOeLG04L)
- The Model Context Protocol's own conference, now under the Linux Foundation's Agentic AI Foundation — servers, gateways, auth, tool design, agent interop. ✅ free — full sessions. Registered per edition rather than by channel: the same channel also carries "The Context" livestreams and shorts, which are a podcast, not a programme.
- Agenda (2026, checked 2026-11-10): Sched, https://mcpdevsummitna26.sched.com/ (New York, 1–3 Apr 2026, 145 sessions; also `mcpmumbai26`, `mcpbengaluru26`, `mcpseoul2026`; Toronto and Nairobi use Sessionize on events.linuxfoundation.org). Bulk page `/list/descriptions/` (static HTML, no JS) or `/all.ics`; no public JSON. robots.txt allows both (it disallows `/api` and any query string); the Sched terms (https://sched.com/terms/) have no scraping clause. Fields: title with a " - Speakers, Company" suffix, speaker blocks (`.sched-person-session`), date; no video link. YouTube titles are truncated prefixes of the Sched title.
- Adapter (2026-12-09): `agenda.py mcp-dev-summit` reads the New York page with the shared Sched adapter. Seeded 2026-12-09 (`data/seeds/mcp-dev-summit-2026.json`, plan S4): 57 of the 85 talks from 2026 matched by exact title or byline; with the "..." rule (rule 10 in `specs/catalog-sync.md`) **66 of 145 sessions** match, 61 seeded (5 withheld as `would-remove-speakers`: the agenda spells the name shorter, "Craig J", "Max", "Juan A. Osorio", or the talk carries a title fragment, "One Spec"); speaker gap **28 → 17 of 85**. **Why the other sessions stay unmatched:** 31 list no speaker and 48 have no accepted match (`no-talk`): most have no upload in the corpus, a few were uploaded under another title. One is a typo on the agenda: "Context Middleware for MCP …" names "Peder Holdgaard Pedersen" in its Sched title but "Peder Holdgaaard Pedersen" in its speaker block, so the byline is not recognised as the session's and the upload `-X5lx3IOu7M` finds no session. **Why 17 talks still lack speakers:** 16 are reworded clips ("The #1 Mistake Building MCP Tools", "How Uber Runs 60,000 AI Agent Tasks Per Week With MCP", "MCP at 18 Months Shaun Smith") that no agenda title equals or starts with, and "Installed an MCP Server... Then This Happened" carries "..." as part of its title with no names after it, so the rule does not apply.
- Transcripts (checked 2026-12-09, plan S6): Sched pages carry slides, no transcript; the one 2026 miss, `8eGmT6fZfGk`, had YouTube captions by the time `--retry-misses` ran.

### MLOps World | GenAI Summit + Toronto Machine Learning Summit (TMLS)
- Sites: https://mlopsworld.com/ · https://www.torontomachinelearning.com/
- YouTube: https://www.youtube.com/@tmls-ai — [MLOps World 2025 sessions (66 videos)](https://www.youtube.com/playlist?list=PLlcxuf1qTrwDJjGqDG0XuCzCeTEaEZ-uo)
- Practitioner events on production LLMs, RAG, agents, MLOps; one channel covers both. ✅ free — full sessions.
- Agenda (2026, checked 2026-11-10): https://www.torontomachinelearning.com/speakers/ (TMLS 2026, 16–18 Jun, where the August 2026 uploads come from) — custom WordPress/Elementor static HTML, no JSON endpoint, no JS. robots.txt allows all; the terms have no scraping clause (no republishing). Fields: title, speakers with role and company, date/time, track, abstract; no video link; 89 speaker cards, 74 titles, and the sampled YouTube titles match exactly. **The Whova agenda embeds are restricted (do not fetch):** whova.com's robots.txt disallows `/embedded/*` and `/event/`, and its terms (§11.2) ban automated extraction of agendas.
- Adapter (2026-12-09): `agenda.py mlops-world-tmls` reads the TMLS 2026 speaker cards (name, role, company, talk title; two cards with one title, in any case, are one session), exact title only, dated the first summit day. Seeded 2026-12-09 (`data/seeds/mlops-world-tmls-2026.json`, plan S5): **50 of 73 sessions** matched and seeded (two cards whose titles differ only in case are one session), gap **58 → 8 of 60**. The 8 uploads left carry a shortened or reworded title ("Optimizing Vector Search: Why You Should Flatten Structured Data", "Trust by Design How TELUS Builds …"), which exact titles never match; the 23 sessions left have no exact-title upload (one of them, Oleg Tereshin's "Optimizing Vector Search: …", has a shortened upload). Unmatched report: `.lh/S5/s5-mlops-world-tmls.md`.

### Ray Summit (Anyscale)
- Site: https://www.anyscale.com/ray-summit/2026
- YouTube: https://www.youtube.com/@anyscale — [Ray Summit 2025 keynotes](https://www.youtube.com/playlist?list=PLzTswPQNepXnD-PksryocyeOPdK6CyZw6)
- Distributed AI infra, LLM serving, vLLM/Ray ecosystem. ✅ free.
- Agenda (2026, checked 2026-11-10): no usable full agenda. The official catalogue (Cvent, `register.linuxfoundation.org/event/ray-summit-2026/session-catalogue`) is archived and empty, and its Wayback copy fails. Two partial sources remain, about 24 of 103 talks: https://vllm.ai/events/vllm-conference/2026 (static HTML, 14 vLLM-track sessions with title, speakers, time) and the `__NEXT_DATA__` speakers section of https://www.anyscale.com/ray-summit/2026 (10 title/speaker pairs). No JS; robots.txt allows both and the terms are silent on the websites. No video links; titles differ slightly from YouTube, which appends " | Company | Ray Summit 2026". Adapter (2026-12-09): `agenda.py ray-summit` reads both partial sources (24 sessions; the 11 "Presenting Keynote" cards name no talk) and strips " | Company | Ray Summit 2026" only when the company is one of the session speakers'. 14 of 24 sessions match and 11 are seeded (3 withheld: the talk carries a company guessed as its speaker); the other 89 of its 103 talks from 2026 have no accepted match, so most of the conference stays without speakers. 88 of them have no exact title match (`no-session`): most have no entry in either partial source, and some are reworded uploads of a session that is there ("vLLM on TPUs", `Xh04f8eAPNc`, for the agenda's "vLLM on Google TPUs" by Qi Zhou), which the exact title rule leaves alone. One is a rejected pair, not a missing one: "Scaling Machine Learning at Discord: Our Journey with Ray and Anyscale | Discord | Ray Summit 2026" (`rnanZRFbskk`) has its session among the featured speakers (Serrana Aguirregaray), but that card names no company, so the stripped " | Discord" is vouched for by nobody and the pair is a `speaker-conflict`. Seed entries from the vLLM page carry it as `session_page` (the registered source is the summit page).

### PyTorch Conference
- Site: https://events.linuxfoundation.org/pytorch-conference-north-america/
- YouTube: https://www.youtube.com/@PyTorch — [PyTorch Conference 2025 (117 videos)](https://www.youtube.com/playlist?list=PL_lsbAsL_o2BUUxo6coMBFwQE31U4Eb2q) · [North America 2026 (146)](https://www.youtube.com/playlist?list=PLVqjs87Mef-U) · [Europe 2026 (102)](https://www.youtube.com/playlist?list=PL_lsbAsL_o2DZbCiISSjbucDOW0QOxwBF) · [PyTorch Day Japan 2026](https://www.youtube.com/playlist?list=PLD-5heWh6kNk) · [PyTorch Day India 2026](https://www.youtube.com/playlist?list=PL_lsbAsL_o2C8ncbPwxdpKh32PpzvyANP)
- PyTorch Foundation's annual NA + Europe conference: open-source AI engineering, vLLM, LLM infra, agents. ✅ free.

### PyData
- Site: https://pydata.org/
- YouTube: https://www.youtube.com/@PyDataTV — [PyData Global 2025 (84 videos)](https://www.youtube.com/playlist?list=PLGVZCDnMOq0qmerwB1eITnr5AfYRGm0DF) + per-city playlists
- NumFOCUS-run global series on practical Python ML/LLM tooling. ✅ free — one of the largest practical ML talk archives.
- Agenda (2026, checked 2026-11-10): pretalx, one event each — `pretalx.pycon.am/pydata-pycon-2026` (Yerevan, 24–25 Jul; the speakerless uploads of August 2026 belong here), `pretalx.com/pydata-london-2026`, `pretalx.com/pyconde-pydata-2026`, `pretalx.com/pydata-global-2026` (December, not held yet); PyData Amsterdam 2026 has no schedule online. Endpoint `/<event>/schedule/export/schedule.json`, no JS. robots.txt allows the export and disallows `/api/` (the Yerevan host signals `ai-train=no`); the terms are PDFs that were not read, no scraping ban seen. Fields: title, speakers, date, room, track; no video link. Speakerless YouTube titles equal the agenda titles.
- Adapter (2026-12-09): `agenda.py pydata` reads the four pretalx schedule exports (Yerevan, London, PyCon DE, Global 2026) through an adapter for any pretalx event; it drops the 2026 edition tag (" | Pydata London 26", " [PyCon DE & PyData 2026]") and a leading "Keynote - ", and checks a leading "Names - " against the session's speakers; a tagged upload pairs only with its own event's sessions. A lightning-talk block lists its host (NumFOCUS), so it keeps no speakers. Seeded 2026-12-09 (`data/seeds/pydata-2026.json`, plan S5): **132 of the 295 agenda sessions** match, fewer than half; the maintainer asked for the seed anyway (the corpus holds only part of the agendas; exact titles, no new rule). 129 seeded, 3 withheld as `would-remove-speakers`; speaker gap **90 → 48 of 251**. Why the other 48 stay: 31 are PyData Global 2025 recordings uploaded on 9 January 2026 ("Name-Title-PyData Global 2025"; another year's edition, which the 2026 agendas cannot name); 8 are meetups with no agenda (Chicago 4, Boston 2, Madrid, Prague); 6 London uploads shorten or reword the agenda title ("Mulepati & Ramaswamy - From Synthetic Examples to Production Signals"), which exact titles never match; the London lightning block and the Yerevan opening name nobody; one October upload has no session. Unmatched report: `.lh/S5/s5-pydata.md`.

### The AI Conference
- Site: https://aiconference.com/
- YouTube: https://www.youtube.com/@aiconference
- Annual SF builder conference with LLM, agentic AI, and infra tracks. ✅ free.
- Agenda (2026, checked 2026-11-10): https://agenda.aiconference.com/?embedded=1 (the app iframed by https://aiconference.com/agenda/) — custom server-rendered HTML, no JSON endpoint, no JS. robots.txt allows all (`aiconference.com`; the agenda host has none) and the terms (https://aiconference.com/tos/) are silent on automated access. 134 sessions, 29 Sep–1 Oct 2026, with title, speakers, day, time and track; no video link. The channel titles its uploads "Speaker: Title", "Speaker | Keynote: Title" or "Title | Panel" and often shortens the title. Registered as a `"videos"` seed (`data/seeds/the-ai-conference-2026.json`, written by `tools/agenda.py`): 82 sessions matched a talk by exact title on 2026-11-10 and all were seeded; the shortened titles and the 2025 edition's recordings, which the channel uploaded until September 2026, stay unmatched.
- Transcripts (checked 2026-12-09, plan S6): **no site route.** YouTube captions are turned off on all 43 uploads of 2026 still without a transcript (`--retry-misses` on the free route: "Subtitles are disabled for this video"), and the site publishes no transcript: the agenda app gives each session only a YouTube embed and a Google Drive slide deck (29 of the 43 are in it; the other 14 are older uploads the 2026 agenda does not list), and the "Plaud AI Keynote Summaries" posts (https://aiconference.com/plaud/, 13 of the 43) are AI-written summaries, not the words spoken. robots.txt allows all and the terms are silent on automated access. The 43 wait for the opt-in transcription route (plan S7/S8).

### Berkeley RDI — Agentic AI Summit
- Site: https://rdi.berkeley.edu/events/agentic-ai-summit
- YouTube: https://www.youtube.com/@BerkeleyRDI — [2026 talks](https://www.youtube.com/playlist?list=PLVQ6wYubSX6A) · [2025](https://www.youtube.com/playlist?list=PLS01nW3RtgorSROLaDrF1YR34f0A3CnJS)
- UC Berkeley's summit where agent research meets production practice (Dawn Song's centre; the LLM Agents MOOC lineage). ✅ free. The per-talk playlist is registered, not the parallel [whole-day stage streams](https://www.youtube.com/playlist?list=PLVs8SZOx0kX8), which would enter the corpus as four-hour "talks"; the channel itself is not registered, since most of it is MOOC lectures and blockchain work.
- Agenda (2026, checked 2026-11-10): https://rdi.berkeley.edu/events/agentic-ai-summit-2026 (the `/events/agentic-ai-summit` slug now redirects to 2027) — custom static HTML, no JSON endpoint, no JS; all seven track tabs are in the response. robots.txt is a 404 (no rules) and the site publishes no terms of use. Fields: title, speakers with affiliation and moderator, day/time, and an inline YouTube link per talk (160 of them), which is a better join key than the title: the agenda calls several sessions just "Fireside Chat".

### AI Council (formerly Data Council)
- Site: https://www.aicouncil.com/
- YouTube: https://www.youtube.com/c/DataCouncil/videos
- Builder-first conference on the AI and data stack, renamed from Data Council for the 2026 edition; ten years of technical talks on one channel. ✅ free. Registered `scope: "ai"` with a recency cap — the older Data Council years are data engineering (Kafka, Airflow, warehouses), and only the AI half belongs here.
- Agenda (2026, checked 2026-11-10): https://www.aicouncil.com/past-events/2026 — custom Next.js/Sanity site; no API (`/api/` is disallowed), the `talks` array is embedded in the `__next_f` payload of the page, no JS. robots.txt allows the page; the terms (https://www.aicouncil.com/terms) are silent on automated access. 86 talks of 12–14 May 2026 with title, speakers, track, type and the YouTube `videoId`, which is the reliable join key (YouTube appends " | Company" and shortens some titles; one title occurs twice). `/agenda` adds start times as JSON-LD. Adapter (2026-12-09): `agenda.py ai-council` reads the talks array; the title is still the key (exact, after stripping " | Company"), and the agenda's `videoId` can only reject a pair whose video is another one. 82 of 86 sessions match; the 4 left are retitled uploads (their `videoId` would join them, the title rule does not).

### dotAI
- Site: https://www.dotai.io/
- YouTube: https://www.youtube.com/@dotconferences
- Curated single-track European conference (Paris) of 20-minute talks for engineers building AI. ✅ free.

### Weights & Biases — Fully Connected
- Site: https://wandb.ai/ (event: fullyconnected.com)
- YouTube: https://www.youtube.com/@CoreWeave — [Fully Connected Tokyo 2025](https://www.youtube.com/playlist?list=PLD80i8An1OEEh-4vRV5PF6MgN7OYRB7v4)
- Since 2026-12 the W&B talks live on CoreWeave's channel (CoreWeave bought W&B in 2025): 287 of the 288 videos @WeightsBiases used to list moved there, and @WeightsBiases now posts short explainers. CoreWeave's channel is mostly CoreWeave's own content, so the `match: "Fully Connected"` rule (title or description) does the selecting; `first: 500` reaches the oldest moved talk (position ~386 of 757). The channel is listed before the Tokyo 2025 playlist because it carries those workshops too, and the later source's edition and year win.
- Practitioner series (SF/Tokyo/London) on LLM evaluation, agents, MLOps. ✅ free.

### Applied Machine Learning Days (AMLD)
- Site: https://appliedmldays.org/
- YouTube: https://www.youtube.com/c/AppliedMachineLearningDays (now branded "AMLD Intelligence Summit")
- EPFL Lausanne (Feb); Europe's largest applied-ML event, applied-research/industry mix. ✅ free.
- Transcripts (checked 2026-12-09, plan S6): **no site route.** The site's 2026 page has only a speaker card for Marco Hutter (no talk page, no transcript); the upload `Wmn7uPLFXm8` has YouTube captions turned off and waits for the opt-in transcription route (plan S7/S8).

### SGLang Summit
- Site: https://www.lmsys.org/ (LMSYS Org, which runs SGLang)
- YouTube: [SGLang Summit 2026 (127 videos)](https://www.youtube.com/playlist?list=PLdkEC5Mt54xs) · [NVIDIA at SGLang Summit 2026 (13 videos)](https://www.youtube.com/playlist?list=PLJWA_IjTE8z4)
- Inference engineering around SGLang: serving, kernels, RL rollouts, large deployments. ✅ free. The two playlists overlap. No title filter, because about 35 uploads do not name the summit in their title.

### ODSC AI
- Site: https://odsc.com/
- YouTube: https://www.youtube.com/@ODSCAI — [East 2026 (18 videos)](https://www.youtube.com/playlist?list=PLB2SCq-tZtVlJdCzPlxXxRYygCcsknSs5) · [West 2026 (8 videos)](https://www.youtube.com/playlist?list=PLdw25pE4OqZ4)
- Open Data Science Conference: AI engineering, agents and applied ML. ⚠️ partial — a curated free subset; the complete catalog is on the paid Ai+ platform.

### All Day AI (Anaconda)
- Site: https://www.anaconda.com/
- YouTube: [All Day AI 2026: Building With AI Agents (13 videos)](https://www.youtube.com/playlist?list=PLHEQa6gD7cxw)
- Anaconda's one-day event on building with AI agents. ✅ free.

### The Pragmatic Summit
- Site: https://www.pragmaticsummit.com/
- YouTube: [The Pragmatic Summit 2026 (14 videos)](https://www.youtube.com/playlist?list=PLzwJJv8h-icjtYA5oHmc7g6qU1t4OqDqb)
- The Pragmatic Engineer's summit on how AI changes software engineering. ✅ free. Playlist only: the rest of the channel is the podcast.

## General software conferences with strong AI tracks

### GOTO Conferences
- Site: https://gotopia.tech/
- YouTube: https://www.youtube.com/@GOTO-/videos
- Multi-city software engineering series with growing AI/LLM content. ✅ free — released ~daily over the year after each event.

### NDC Conferences
- Site: https://ndcconferences.com/
- YouTube: https://www.youtube.com/@NDC/videos
- Year-round dev conference series (Oslo, London, Copenhagen, Sydney…); heavy practical AI/LLM/Copilot content. ✅ free — batch-uploaded ~a month after each event.
- Transcripts (checked 2026-12-09, plan S6): the site publishes none (the 2026 Oslo agenda is already replaced by 2027); the one 2026 miss, `EtqGqx7nAU8`, had YouTube captions by the time `--retry-misses` ran.

### Devoxx
- Site: https://devoxx.com/ (flagship: https://devoxx.be/)
- YouTube: https://www.youtube.com/@DevoxxForever/videos
- Community-run dev conference family; Belgium publishes all ~200 talks during/right after conference week. ✅ free. (France/UK/Poland editions use separate channels.)
- Agenda (2026, checked 2026-11-10): the Devoxx CFP platform, `https://<slug>.cfp.dev/api/public/talks` for `dvbe26`, `devoxxuk26`, `devoxxfr2026`, `dvgr26`, `dvma26`, `vdams26`, `vdz26`, `vdcern26`, `vdbuh2026` (dates only through `/api/public/schedules/<weekday>`); plain JSON, no JS. robots.txt on cfp.dev leaves `/api/public` open; no terms of use were found. Fields: title, `speakers[].fullName`, company; `afterVideoURL` exists but is null everywhere. YouTube decorates the titles ("… By Speaker", "[VDBUH2026] Speaker: Title"; the tag equals the cfp.dev slug).
- Transcripts (checked 2026-12-09, plan S6): the CFP API and the public talk pages carry none. The Devoxx Companion app has a transcript feature, but its data (Firestore `transcripts/<event>/items/<talkId>`) is readable only by a signed-in user, so it is not a route. Both 2026 misses (`5AaJ3H9fG6M`, `6N6qFqn1_Uo`) had YouTube captions by the time `--retry-misses` ran.

### InfoQ Dev Summit / QCon
- Sites: https://devsummit.infoq.com/ · https://qconferences.com/
- YouTube: https://www.youtube.com/@infoq/videos
- Senior-engineer conferences, now very AI-engineering-dense (agents, RAG, context engineering). ⚠️ partial — free versions drip out over months; not every talk guaranteed.

### KubeCon + CloudNativeCon (AI day / AI inference & agentic tracks)
- Site: https://www.cncf.io/kubecon-cloudnativecon-events/
- YouTube: https://www.youtube.com/@cncf — [KubeCon EU 2026 (411 videos)](https://www.youtube.com/playlist?list=PLj6h78yzYM2MXCOWSN9CqqID6OOvF7wxL) · [Cloud Native AI + Kubeflow Day 2026](https://www.youtube.com/playlist?list=PLj6h78yzYM2PnalRBhPCbxEm_rup1b3X0) · [KubeCon NA 2026 (389 videos)](https://www.youtube.com/playlist?list=PLTr_Dw92PnXU) · [NA 2026 keynotes](https://www.youtube.com/playlist?list=PLPmTb10DsaPI) · [Cloud Native AI + Inference Day 2026](https://www.youtube.com/playlist?list=PLY3atWMmCSOg) · [Agentics Day 2026](https://www.youtube.com/playlist?list=PLF-4Nd-5sEaE) · [KubeCon + PyTorch China 2026 (on @PyTorch)](https://www.youtube.com/playlist?list=PLM5uYJlqsLIw)
- Production AI infra — GPU scheduling, inference, agentic workloads on Kubernetes. ✅ free — all keynotes + breakouts shortly after each event.
- Agenda (2026, checked 2026-11-10): Sched, `https://{kccnceu2026,colocatedeventseu2026,kccncind2026}.sched.com/list/descriptions/` (static HTML, no JS; 606, 274 and 135 sessions; the co-located host carries Cloud Native AI + Kubeflow Day). robots.txt allows the page (it disallows `/api` and any query string) and the Sched terms have no scraping clause. Fields: title with a " - Speaker, Company" suffix, speaker links, date, track; no video link. North America 2026 is on Sessionize, `https://sessionize.com/api/v2/svi82w6c/view/All` (robots allow, terms not found); the Japan and China hosts were not found. YouTube titles are truncated prefixes of the Sched title.
- Adapter (2026-12-09): `agenda.py kubecon` reads the EU page with the shared Sched adapter (`parse_sched`, `sched_variants`) and pairs its sessions only with the "KubeCon EU 2026" playlist. Seeded 2026-12-09 (`data/seeds/kubecon-2026.json`, plan S4): by exact title only 46 of the 152 talks from 2026 matched, since the channel cuts most titles with "..." before a short speaker list ("A Deep Dive on How To Leverage the NVIDIA GB200 for Ultra-Fast... Kevin Klues & Jan-Philip Gehrcke"); on the maintainer's answer such a title may match the start of its session's agenda title when every name after "..." is one of that session's speakers (full name or "First L") and nothing else competes (rule 10 in `specs/catalog-sync.md`, the second D3 exception). **123 of 606 sessions** match, 120 seeded (3 withheld as `would-remove-speakers`: a title fragment or another spelling of a name already guessed as a speaker); speaker gap **95 → 15 of 152**. **Why the other sessions stay unmatched:** 138 list no speaker (breaks, registration, sponsor slots) and 345 have no accepted match (`no-talk`): most have no upload in the corpus, which keeps only KubeCon's AI-scoped talks; a few were uploaded under a title the rules reject, such as the cut titles listed next (KServe, `zcdrXu1Fpy0`, by initials). **Why 15 talks still lack speakers:** 8 are Cloud Native AI + Kubeflow Day uploads, whose agenda lives on the co-located events page (`colocatedeventseu2026`), which answered 403 to the honest User-Agent on 2026-12-09 and was not read (its robots.txt allows the page, so the block is server-side). The 7 EU ones are cut titles whose names the agenda spells otherwise, so the rule rejects them: "F. Spolti & J. Lee" (initial first, not "First L"), "Eduardo Arango Gutierrez" (agenda: "Gutierez"), "Viktória Spišáková" (agenda: "Spišaková"), "Mauricio \"Salaboy\" Salatino" (a nickname), "Mangirdas Judeikis" (agenda: "MJ / Mangirdas Judeikis"), the Karmada update naming Zongqing Li, whom the agenda does not list, and the EnvoyCon theater talk by Xiaolin Lin, which no EU session title starts with. India has no playlist in the registry, and North America (Sessionize) none yet.
- Transcripts (checked 2026-12-09, plan S6): **no site route.** Sched session pages carry the description, a YouTube embed and sometimes slides, never a transcript. The keynote `P-rIeI6ynuM` has YouTube captions turned off and waits for the opt-in transcription route (plan S7/S8).

### AI_dev / Open Source Summit (Linux Foundation)
- Sites: https://events.linuxfoundation.org/ai-dev-europe/ · https://events.linuxfoundation.org/open-source-summit-north-america/
- YouTube: https://www.youtube.com/channel/UCfX55Sx5hEFjoC3cNs6mCUQ — [AI_dev Europe 2025](https://www.youtube.com/playlist?list=PLbzoR-pLrL6oAsF17rJsdZ0NiKnb2-xD1) · [AI_dev Europe 2024](https://www.youtube.com/playlist?list=PLbzoR-pLrL6oII-dLqw9vpif0U_kTycj6) · [AI.dev 2023](https://www.youtube.com/playlist?list=PLbzoR-pLrL6qDStieLBJLajZMcQVgwlxA) · [OSS + ELC NA 2026](https://www.youtube.com/playlist?list=PLbzoR-pLrL6p2URzlq8xlNtBhPspd2xpi) · [OSS EU 2025](https://www.youtube.com/playlist?list=PLbzoR-pLrL6qKwLt8A787ggMLHNivOHve)
- Open-source GenAI and ML infrastructure — training, inference, model serving, governance. ✅ free. AI_dev ran standalone through 2025 and is folded into Open Source Summit from 2026, which is why one conference here carries both: the AI_dev playlists override to `scope: "all"` (the whole event is AI), while the Open Source Summit playlists keep the conference's `scope: "ai"` and contribute only their AI sessions.
- Agenda (2026, checked 2026-11-10): Sched, https://osselcna2026.sched.com/ (Open Source Summit + ELC North America, 17–22 May 2026, 278 sessions); no AI_dev 2026 Sched exists. Bulk page `/list/descriptions/` (static HTML, no JS) or `/all.ics`; no public JSON. robots.txt allows both (it disallows `/api` and any query string) and the Sched terms have no scraping clause. Fields: title with a " - Speaker, Company" suffix, structured speakers (`.sched-person-session h2 a`), date/time; no video link. YouTube titles are the Sched title cut at about 100 characters.
- Adapter (2026-12-09): `agenda.py lf-ai-dev` reads that page with the shared Sched adapter. Seeded 2026-12-09 (`data/seeds/lf-ai-dev-2026.json`, plan S4): by exact title or a checked " - Names[, Company]" byline 44 of the 70 talks from 2026 matched; with the "..." rule (rule 10 in `specs/catalog-sync.md`) **65 of 278 sessions** match, 64 seeded (1 withheld as `would-remove-speakers`: "Hello World" guessed as a speaker); speaker gap **27 → 4 of 70**. **Why the other sessions stay unmatched:** 52 list no speaker and 159 have no accepted match (`no-talk`): most have no upload in the corpus (the Open Source Summit playlists contribute only their AI sessions), a few were uploaded under a title the rules reject (the VirtIO-GPU upload `BDDEyVUcTLw` below). The two parts of the PX4 hands-on workshop are `ambiguous`: their agenda titles differ only by a trailing "(Continued)", and the upload's cut head ("... for Embedded and Robotic...") stops before it, so it fits both. **Why 4 talks still lack speakers:** the PX4 workshop upload `7jVJFp3ptzg` (the two parts above), "Sheng-Wen (Colin) Cheng" (the agenda omits "Colin"), "Panel: Protecting the Software..." (a head of 29 characters, under the rule's 30) and "Securing the AI Supply Chain: Critical Infrastructure..." (no session title starts with it).
- Transcripts (checked 2026-12-09, plan S6): Sched pages carry slides, no transcript; the one 2026 miss, `wfcGVGZKNoE`, had YouTube captions by the time `--retry-misses` ran.

### GitHub Universe
- Site: https://githubuniverse.com/
- YouTube: https://www.youtube.com/@GitHub — [Universe 2025](https://www.youtube.com/playlist?list=PL0lo9MOBetEFKNlPHNouEmVeYeyoyGTXC) · [Universe 2024](https://www.youtube.com/playlist?list=PL0lo9MOBetEF_de7yKAWpnMkTsKH6aJ4P) · [Universe 2026](https://www.youtube.com/playlist?list=PLENrlACZ7mnU)
- The key event for AI-assisted development (Copilot, agentic coding). ⚠️ partial — keynotes + curated sessions on YouTube; full breakout catalog via the (free) registration portal.

## Security conferences

The corpus keeps talks from 2023 onwards; **CAMLIS, DEF CON AI Village and
BSides Las Vegas** are the exception and keep their whole back catalogue
(`"min_year": null` in `conferences.json`). Elsewhere 2022 and earlier is a different subject —
applied ML, data engineering, MLOps before LLMs — and reads as noise beside
what the same conference publishes now. Here it is the same subject: adversarial
ML, model evasion, data poisoning and deepfakes were being presented years
before the vocabulary changed, and the work has not been superseded by it. It is
also most of what these three have — 36 of DEF CON AI Village's 37 talks are
2019-21, and a flat floor would leave the conference with one.

### CAMLIS — Conference on Applied Machine Learning in Information Security
- Site: https://www.camlis.org/
- YouTube: https://www.youtube.com/channel/UCmIY4lIVsotxeUDRCQb2ZXA/videos
- The premier practitioner conference at the ML/infosec intersection — AI red teaming, LLM attacks, ML for detection. ✅ free.

### DEF CON AI Village
- Site: https://aivillage.org/
- YouTube: https://www.youtube.com/@aivillage/videos + DEF CON playlists at https://www.youtube.com/@DEFCONConference/playlists (e.g. [DEF CON 27 AI Village](https://www.youtube.com/playlist?list=PL9fPq3eQfaaBy_EIgmLzo45NLo9o9dAHZ)); archive: https://media.defcon.org/
- Hands-on AI hacking/red-teaming community at DEF CON. ✅ free — but recent years' AI Village talks are mixed into the main DEF CON per-year playlists rather than a dedicated one.

### OWASP GenAI Security Project (LLM Top 10 / Agentic AI Security Summits)
- Site: https://genai.owasp.org/ (events: https://genai.owasp.org/events/)
- YouTube: https://www.youtube.com/@GenAISecurityProject/videos
- Ongoing community talks and summit recordings on LLM/agentic app security. ✅ free.
- Agenda (2026, checked 2026-11-10): only one 2026 event publishes sessions with speakers, the RSAC summit of 25 Mar 2026: `https://genai.owasp.org/wp-json/wp/v2/event/52500` (WordPress tables in `content.rendered`, no JS, 16 sessions; title, free-text speakers, time; no video link). robots.txt allows it and the content is CC BY-SA 4.0. The other 2026 events have no agenda yet, and the "Agentic AI Security Summit, Europe" videos uploaded in January 2026 come from the December 2025 summit, whose pages list themes only — an exact-title adapter would add next to nothing here.
- No agenda adapter (plan S5, 2026-12-09): 39 of the 56 uploads of 2026 without speakers came in January 2026 and are recordings of 2025 events (the "Agentic AI Security Summit, Europe" of December 2025, whose pages list themes only; 2025 RSAC workshops; sponsor talks; community meetings of 2025); the 17 uploaded later are webinars and community calls. The only 2026 agenda with speakers is the 16-session RSAC summit of 25 March 2026, so an exact-title adapter would add next to nothing (S2's research).

### [un]prompted
- Site: https://unpromptedcon.org/
- YouTube: https://www.youtube.com/channel/UC5GCrYGsm7EHQzQZj65A-5w — [\[un\]prompted 2026 (64 videos)](https://www.youtube.com/playlist?list=PLjmt1tu85IhAiVPugOjP-7Cy0Oemi3m7z) · [\[un\]prompted 2, 2026 (109 videos)](https://www.youtube.com/playlist?list=PLOOUSChNv64A) · [\[un\]prompted.au 2026 (21 videos)](https://www.youtube.com/playlist?list=PLUzBOI6NtKi4)
- AI security practitioners: finding bugs with agents, attacking and defending AI systems. ✅ free. Registered per edition, because the channel also carries speaker interviews ("Name @ [un]prompted"); an `exclude` rule guards against one landing in a playlist.

### SANS AI Cybersecurity Summit
- Site: https://www.sans.org/cyber-security-summit/
- YouTube (SANS Institute channel): [2025 playlist](https://www.youtube.com/playlist?list=PLtgaAEEmVe6Bscw43BFiPMw9G9TdTKq2F) · [2026 playlist](https://www.youtube.com/playlist?list=PLtgaAEEmVe6AWHpSUtDRQnNzJ_2tuv1Hh) · [Fall 2026 playlist](https://www.youtube.com/playlist?list=PLYiBD-gbdyzs)
- Annual summit on AI in cyber defense and securing AI systems. ✅ free — full talks.
- Agenda (2026, checked 2026-11-10): no live page for the April 2026 edition (`/go/ai-cybersecurity-summit` now shows Fall 2026). Substitutes: the presentations archive https://www.sans.org/presentations?query=AI+Cybersecurity+Summit+2026 (custom Next.js; the hits are embedded in `__next_f` and come from a public Algolia index; 26 sessions with title, presenters, date) and the recap https://www.sans.org/blog/visual-summary-sans-ai-cybersecurity-summit-2026 (30 sessions including the fireside chats). No JS. robots.txt allows both but signals `ai-input=no, ai-train=no`; the terms have no scraping clause but ask for consent before storing SANS content — read that before building an adapter. No video links; titles carry prefixes ("Keynote | ", "SANS360 Lightning Talks | ") and differ from YouTube.
- No agenda adapter (plan S5, 2026-12-09; added to the gap list by D2): the April 2026 agenda is gone, the substitutes are an Algolia-backed presentations search and a blog recap, both signalling `ai-input=no`, and SANS's terms ask for consent before its content is stored. Its titles also differ from YouTube's ("Keynote | ", "SANS360 Lightning Talks | "). Not fetched; the 28 uploads keep what their titles say.

### Black Hat (AI Summit & AI briefings)
- Site: https://www.blackhat.com/
- YouTube: https://www.youtube.com/@BlackHatOfficialYT/videos
- Flagship industry security conference; AI Summit since 2024 plus many AI/LLM briefings. ⚠️ partial — briefings hit YouTube free but with a ~6–12 month delay.
- Agenda (2026, checked 2026-11-10): **restricted, not fetched.** robots.txt allows everything but `/errors/`, yet Cloudflare answers 403 to the repo's honest User-Agent on every content page, the terms page included, so the terms are unread and the briefings schedule (`https://blackhat.com/asia-26/briefings/schedule/`, URL guessed from earlier years) is unverified: platform, endpoint, JS need and fields unknown. The YouTube titles carry a "Black Hat Asia 2026 | " prefix.
- No agenda adapter (decided by the maintainer on 2026-11-10): blackhat.com is skipped because its terms cannot be read and it refuses the honest User-Agent; no other source lists the 2026 briefings with their speakers. The 2026 uploads keep only the speakers the title heuristics find (most have none; `refresh_report.py` gives the current count).

### OWASP Global AppSec
- Site: https://owasp.org/events/
- YouTube: https://www.youtube.com/@OWASPGLOBAL — e.g. [Global AppSec DC 2025](https://www.youtube.com/playlist?list=PLpr-xdpM8wG8MryXHpJ_KqCuJMplXB5-K) · [Global AppSec EU 2025](https://www.youtube.com/playlist?list=PLpr-xdpM8wG8uwnHl-vyoUiKXcUbMElDc) · [Global AppSec Vienna 2026](https://www.youtube.com/playlist?list=PLf9hqzPirJnk)
- Appsec conference with a growing share of LLM/AI-security talks. ✅ free (posted months after each event).

### BSides Las Vegas (Ground Truth track)
- Site: https://bsideslv.org/
- YouTube: https://www.youtube.com/@BsidesLVorg/videos
- Community conference; the Ground Truth track is dedicated to ML/data science in security, plus LLM/MCP/agent content. ✅ free.

### IEEE SaTML — Secure and Trustworthy Machine Learning
- Site: https://satml.org/
- YouTube: [SaTML 2024](https://www.youtube.com/playlist?list=PLFG9vaKTeJq62wZPv6tPW23q-xYJxixMV) · [SaTML 2023](https://www.youtube.com/playlist?list=PLFG9vaKTeJq7MklvBGk31GeceuDB4Ofmp)
- Top peer-reviewed venue for adversarial ML, privacy, and trustworthy ML (academic). ✅ free for 2023/2024; newer years unconfirmed.

### USENIX Security Symposium
- Site: https://www.usenix.org/conference/usenixsecurity26
- YouTube: https://www.youtube.com/@UsenixOrg/videos
- Top academic security conference; substantial adversarial-ML and LLM-security track, fully open access. ✅ free.
- Transcripts (checked 2026-12-09, plan S6): the presentation pages embed the YouTube video and give no transcript; the one 2026 miss, `T1DtBdls18o` (age-restricted), had YouTube captions on the free route when `--retry-misses` ran.

### RSAC Conference
- Site: https://www.rsaconference.com/
- YouTube: https://www.youtube.com/@OneRSAC
- World's largest security conference with a big AI security track. ⚠️ partial — keynotes/highlights on YouTube; most breakouts in the registration-gated site library.
- Transcripts (checked 2026-12-09, plan S6): **restricted, not a route.** The terms (https://www.rsaconference.com/legal-notices) forbid robots, scrapers and AI agents collecting RSAC content, and the site's WAF blocks a headless browser. A by-hand look in a headed browser (2026-12-09, at the maintainer's request) found no transcript: the public video page (`/library/video/2026-mean-time-to-adapt`) only embeds the same YouTube upload, and the presentation page offers AI summaries, mind maps and slides behind a free member sign-in. `4yeO-165LRc` ("Mean Time to Adapt") has YouTube captions turned off and waits for the opt-in transcription route (plan S7/S8).

## Vendor events (AI adoption at scale)

### Microsoft Build
- Site: https://build.microsoft.com/
- YouTube: https://www.youtube.com/@MicrosoftDeveloper — [Build 2026 (224 videos)](https://www.youtube.com/playlist?list=PLlrxD0HtieHicIn65R7Oi_1nFXQr4SbtU) · [Build 2025 (274 videos)](https://www.youtube.com/playlist?list=PLlrxD0HtieHgFYS4DKbJ_xCYNE94ZLJjj)
- Hundreds of Copilot/agents/Azure AI breakout sessions. ✅ free — excellent for transcripts.

### Microsoft Ignite
- Site: https://ignite.microsoft.com/
- YouTube: https://www.youtube.com/@events_msft — [Ignite 2025 (502 videos)](https://www.youtube.com/playlist?list=PLQXpv_NQsPIDXiR9PcpggZ34mzko_-12C) · [Ignite 2024 (377 videos)](https://www.youtube.com/playlist?list=PLQXpv_NQsPID0sNvENCDMADnd1M5aOfv4)
- Microsoft's enterprise event, the counterpart to Build: Copilot, agents, Azure AI, Fabric and AI security, agentic AI throughout. ✅ free — the full session catalogue, not just keynotes. Registered per edition because the channel carries every Microsoft event, Build included, and conference attribution has to stay right.

### AWS re:Invent
- Site: https://aws.amazon.com/events/reinvent
- YouTube: https://www.youtube.com/@AWSEventsChannel — [re:Invent 2025 breakouts (585 videos)](https://www.youtube.com/playlist?list=PL2yQDdvlhXf9gdFFBcDPUHAJS7kkIkIet) · [2026 breakouts (583)](https://www.youtube.com/playlist?list=PLFYAJv4RPNeg) · [2026 keynotes](https://www.youtube.com/playlist?list=PLPMQlYqqfdc0) · [2026 code talks (87)](https://www.youtube.com/playlist?list=PLJ2Hpv8Pox1g) · [2026 lightning talks (266)](https://www.youtube.com/playlist?list=PLGpTcqgKj2w4)
- Massive Bedrock/GenAI/agents breakout volume. ✅ free — best volume of the vendor giants.
- The 2026 sources exclude partner, marketplace and sales sessions by title. Sponsored lightning talks are excluded too, because they are mostly pitches; sponsored breakouts stay, because about a third of them are strong. The separate 2026 "Sponsored Sessions" playlist is not registered: everything in it is already in the breakouts or lightning talks (checked 2026-12-31).

### Google I/O
- Site: https://io.google/
- YouTube: https://www.youtube.com/@GoogleDevelopers — [I/O 2026 all sessions (68 videos)](https://www.youtube.com/playlist?list=PLOU2XLYxmsIJ6IFQouiKfM169TVOKx6Ej) · [I/O 2025 all sessions (82 videos)](https://www.youtube.com/playlist?list=PLOU2XLYxmsIL4mCDJICu2vLPNw-zdcGAt)
- Gemini/AI, Android, Web. ✅ free — complete session catalog.

### Google Cloud Next
- Site: https://cloud.withgoogle.com/next/
- YouTube: https://www.youtube.com/@googlecloudtech — [Next 2026 sessions (47 videos)](https://www.youtube.com/playlist?list=PLIivdWyY5sqLZY4WH03ns4Pt2B8VzE1fq)
- Enterprise cloud + AI. ⚠️ partial — keynotes + ~50 curated sessions on YouTube; full catalog in the free session library on the site.

### NVIDIA GTC
- Site: https://www.nvidia.com/gtc/
- YouTube: https://www.youtube.com/@NVIDIA/videos — [GTC 2026 (32 videos)](https://www.youtube.com/playlist?list=PLZHnYvH1qtOYKcOvqqLtmfpLntjXc4LqT) · [GTC 2025](https://www.youtube.com/playlist?list=PL5B692fm6--tCLg1NBPpsFGsIXOGbpVUa) · [GTC Berlin 2026](https://www.youtube.com/playlist?list=PLUiLnmpyLwq0) · [GTC 2026 on NVIDIA Developer](https://www.youtube.com/playlist?list=PL5B692fm6--tiaBq8Gc0ZenDDcvk_8vEL)
- Flagship AI/accelerated-computing conference. ⚠️ partial — keynote + ~30 curated talks on YouTube; full catalog (thousands of sessions) on [NVIDIA On-Demand](https://www.nvidia.com/en-us/on-demand/) behind free registration.

### Databricks Data + AI Summit
- Site: https://www.databricks.com/dataaisummit
- YouTube: https://www.youtube.com/@Databricks — [DAIS 2026 (35 videos)](https://www.youtube.com/playlist?list=PLTPXxbhUt-YV2itez3KGq_6FY1xgl8NKd); breakouts on https://www.youtube.com/@Databricks-Events — [2025 AI track](https://www.youtube.com/playlist?list=PLdcsMc3thIRw3qMnFcsaDAbi9zgwKIWQ1)
- Lakehouse + agentic AI platforms, 800+ sessions. ✅ free — keynotes + many breakouts across two channels; full catalog on the site behind free login.
- Transcripts (checked 2026-12-09, plan S6): **restricted, not a route.** The terms (https://www.databricks.com/legal/terms-of-use) forbid any robot, crawler or scraper. A by-hand look in a headed browser (2026-12-09, at the maintainer's request) found that session pages (`/dataaisummit/session/<slug>`) embed a Kaltura player with a full timestamped transcript panel and an AI "Full summary", with no sign-in; the terms still rule out a fetching route. `GezX9a_9bwI` (Agent Bricks, Kasey Uhlenhuth) is not in the session catalogue (no agenda search hit for its title), so it has no session page; its YouTube captions are turned off and it waits for the opt-in transcription route (plan S7/S8).

### Snowflake Summit
- Site: https://www.snowflake.com/en/summit/
- YouTube: [@snowflakedevelopers Summit 2025 (75 videos)](https://www.youtube.com/playlist?list=PLavJpcg8cl1Eit8AmQHB3fmhMug2883Nf) · [@SnowflakeInc Summit 2026](https://www.youtube.com/playlist?list=PL4IM5KTx_T7gNwtams0rYZ-McLFy0dbIH)
- AI Data Cloud conference. ⚠️ partial — dev sessions on YouTube; most breakouts gated behind a registration form.

### Meta Connect (+ LlamaCon)
- Site: https://www.meta.com/connect/
- YouTube: https://www.youtube.com/@MetaDevelopers — [Connect 2025 (32 videos)](https://www.youtube.com/playlist?list=PLb0IAmt7-GS2cONiFVhtdKWEsyNkF6uUP) · [LlamaCon 2025](https://www.youtube.com/playlist?list=PLb0IAmt7-GS3JHFIJ0mQVsPJeDawImtf-)
- Meta's AR/VR/AI developer conference. ✅ free.

### Apple WWDC
- Site: https://developer.apple.com/wwdc
- YouTube: https://www.youtube.com/@AppleDeveloper — [WWDC25 sessions](https://www.youtube.com/playlist?list=PLjODKV8YBFHZKEn1wsUCL1n-q7tzysEBM)
- Apple Intelligence, on-device ML. ✅ free — and developer.apple.com hosts official written transcripts (ideal for extraction).

### Salesforce Dreamforce
- Site: https://www.salesforce.com/dreamforce/
- YouTube: https://www.youtube.com/@Salesforce — [Dreamforce 2025 keynotes](https://www.youtube.com/playlist?list=PLnobS_RgN7JZhBxLcql2XQ8U2iLxVfEdM)
- AI/Agentforce-heavy enterprise conference. ⚠️ partial — keynotes on YouTube; 500+ breakouts on Salesforce+ (free account required).

## Business & industry events

### Web Summit
- Site: https://websummit.com
- YouTube: https://www.youtube.com/@WebSummit/videos
- Massive general-tech conference (Lisbon + Rio/Doha/Vancouver) with heavy AI programming. ✅ free — individual talks/panels posted.

### Slush
- Site: https://slush.org
- YouTube: https://www.youtube.com/@slush (per-stage yearly playlists)
- Startup/VC conference (Helsinki) with substantial AI content. ✅ free — all stage talks.

### SXSW (AI track)
- Site: https://www.sxsw.com
- YouTube: https://www.youtube.com/@sxsw — [2025 keynotes & featured sessions](https://www.youtube.com/playlist?list=PLXs_3rGeYdInegaGGlB6g6_DU3NZK0sgX)
- Annual Austin festival with a dedicated AI track. ⚠️ partial — keynotes/featured on YouTube; most AI-track breakouts audio-only on schedule.sxsw.com.

### TEDAI Vienna
- Site: https://tedai-vienna.ted.com (hub: https://conferences.ted.com/ted-ai)
- YouTube: https://www.youtube.com/@tedxvienna — [2025 playlist](https://www.youtube.com/playlist?list=PL8yrjrxWR4NPkB0xXzC8PaXXtZ_A61hqZ)
- TED's annual AI conference (SF edition discontinued after Oct 2025). ⚠️ partial — panels free on YouTube; mainstage TED talks only selectively on TED.com.

### Cerebral Valley AI Summit
- Site: https://www.cerebralvalley.com
- YouTube (Newcomer's channel): https://www.youtube.com/@newcomerpod — [summit playlist](https://www.youtube.com/playlist?list=PL0Yg1id5olJP-rgqHPQ32fOSgr_xDtJKV)
- Invite-only SF summit; on-stage interviews with AI founders/CEOs. ✅ free.

### Sequoia AI Ascent
- Site: https://www.sequoiacap.com/
- YouTube: [AI Ascent 2026](https://www.youtube.com/playlist?list=PLOhHNjZItNnOkkZThzULo1Ygg7JR6T3MG) · [AI Ascent 2025](https://www.youtube.com/playlist?list=PLOhHNjZItNnMEqGLRWkKjaMcdSJptkR08)
- Invite-only founder and researcher summit; short single-track talks from frontier-lab leaders (Karpathy, Hassabis, Brockman, Jim Fan). ✅ free — the talks are posted individually. Playlists only: the rest of the Sequoia channel is portfolio and podcast material.

### Y Combinator AI Startup School
- Site: https://events.ycombinator.com/ai-sus
- YouTube: https://www.youtube.com/@ycombinator — [AI Startup School](https://www.youtube.com/playlist?list=PLQ-uHSnFig5NPx4adxl97CZb8vU4numwi) · [Startup School 2026](https://www.youtube.com/playlist?list=PLEb7ftOB0yf0)
- YC's single-track AI school for student builders — Karpathy, Ng, Fei-Fei Li, Altman, Musk, Jumper. ✅ free — full talks. Only these playlists are registered; YC's channel is mostly clips, shorts and general Startup School.

## Academic research conferences (not on YouTube)

- **NeurIPS** — https://neurips.cc — free recordings via the virtual site (e.g. https://neurips.cc/virtual/2025, SlidesLive, free account, ~1 month post-event).
- **ICML** — https://icml.cc — free recordings at https://icml.cc/virtual/2025 (1,600+ talks via SlidesLive).
- **ICLR** — https://iclr.cc — free recordings at https://iclr.cc/virtual/2025.

Research-oriented rather than practitioner-focused; recordings are on SlidesLive, so a YouTube transcript pipeline won't work for these.

## Checked but weak sources (skip for transcript pipeline)

- **HumanX** — https://www.humanx.co — ❌ gated: full recordings in attendee app / behind lead-capture form; YouTube has promos only.
- **World Summit AI** — https://worldsummit.ai — ❌ full talks were posted through ~2023 ([2021 playlist](https://www.youtube.com/playlist?list=PL86bY2GqrAEFVhIAliVwnVhezTQkGRiVE)); 2024+ editions have only interviews/promos.
- **Ai4** — https://ai4.io/ — ❌ YouTube channel (https://www.youtube.com/@Ai4) stale since Aug 2024; newer sessions registration-gated.
- **MLconf** — https://mlconf.com/ — ❌ appears dormant (last event Mar 2025, newest videos from 2022).
- **AI Security Summit (Snyk)** — https://aisecuritysummit.com/ — ⚠️ videos linked individually from https://aisecuritysummit.com/videos; no single owned playlist found.
