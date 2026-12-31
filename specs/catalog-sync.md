# Catalog sync: enumerating, enriching, deriving

## What

This domain turns the registry (`conferences.json`) into the corpus
(`data/talks.json`, `data/talks.csv`, `talks/**.md`). It owns five tools and
three cache directories:

| Stage | Tool | Network | Writes |
|---|---|---|---|
| Enumerate | `sync_catalog.py --refresh` | yt-dlp flat listing, one page per 100 videos, no caption endpoint | `data/catalog/<conf>.json` |
| Enrich | `enrich.py` | YouTube Data API v3 (or yt-dlp per video) | descriptions, dates, tags into the same catalog files |
| InfoQ | `infoq.py` | infoq.com HTML at 3 s/page | `data/infoq/<edition>.json`, `data/transcripts/iq-*.json`, and onto matched records in `data/catalog/qcon-infoq.json` |
| Import | `import_kb.py` | none | `data/seeds/<name>.json`, `data/transcripts/<vid>.json` |
| Agenda | `agenda.py` | one conference agenda page, cached outside the repo, ≥1 s apart | `data/seeds/<conf>-<year>.json` (speakers for talks already in the corpus) |
| Derive | `sync_catalog.py` (no flags) | none | `data/talks.json`, `data/talks.csv`, `talks/<conf>/<id>-<slug>.md` |

Responsibilities:

- Every video a source ever listed is cached in `data/catalog/`; the corpus is
  a *filtered, derived* view of those caches plus seeds and the InfoQ cache.
- Derive is offline and idempotent: with unchanged caches, a run rewrites
  `talks.json`, `talks.csv` and `talks/` byte-identically (including
  `generated_at`, which only advances when the body changes). A git diff after
  `--refresh` therefore shows exactly what the conferences changed.
- Speakers (title/description heuristics), topics (`atu.topics_of`), the
  AI-relevance filter (`atu.looks_ai`) and the year floor are all applied at
  derive time, so any of them can be changed and re-run without a fetch.

Not responsible for: transcript fetching (see `transcripts.md`), index
building (`build_index.py`, see `search-cli.md` / `search-browser.md`), the
registry schema and talk-record semantics (see `data-model.md`), CI workflows
(see `publishing.md`).

Numbers in the code's docstrings lag: `sync_catalog.py:4` says "46
conferences"; the registry today has 58 conferences and 125 sources (113
YouTube listings, eleven `videos` seeds, one `infoq` source).

## Where

Diagrams: [pipeline stages](#pipeline-stages) and
[artifact flow](ARCHITECTURE.md#artifact-flow). Human prose: `docs/GUIDE.md` §"Where the data
comes from", §"Rebuilding". Rationale: `docs/ARCHITECTURE.md` §"Design
decisions" (enumeration is flat; a source that returns nothing keeps its
cached videos; a seed is a source).

### `tools/sync_catalog.py` (1158 lines)

| Symbol | Line | Purpose |
|---|---|---|
| `enumerate_source(src)` | 69 | `yt-dlp --flat-playlist --dump-json` on one URL; `src.first` becomes `--playlist-end`. Keeps only 11-char ids, drops nested playlist entries. Returns records with `video_id,title,duration_s,channel,label,year,source_url`. Empty result on timeout (600 s) or throttle. |
| `enumerate_seed(src, conf)` | 127 | Reads `data/seeds/<src.seed>`; copies `SEED_FIELDS` (`description,speakers,tags,published_at,session_page`) and stamps `details_at` = seed `generated_at` so enrich.py skips these. |
| `enumerate_infoq(src)` | 179 | Reads every `data/infoq/*.json`; emits only talks with `matched_youtube: false` (the `iq-` ids), `channel: "InfoQ"`, `details_at` from the cache. Copies `INFOQ_FIELDS` (`description,speakers,published_at,page_url,video_url`). |
| `claim_for_infoq(videos, found)` | 219 | An `iq-` talk whose title now matches a YouTube record in the catalog (or that `infoq.YOUTUBE_ALIASES` pairs with one) is folded onto it (metadata via `infoq.enrich_existing`, transcript copied and re-keyed) and not emitted. Idempotent. |
| `merge_source(videos, src, found, hold_shrink=False)` | 311 | Deletes videos this `source_url` no longer lists — unless the source has a `first` cap and the listing came back full, in which case an absent video has fallen past the recency window and is kept, or `hold_shrink` is set (the `--refresh` path) and the removals are at least `SHRINK_MIN` (10) and more than `SHRINK_SHARE` (half) of what the source holds, in which case none are made; returns how many it held back; carries `description,published_at,tags,details_at` from the previous record when the listing lacks them, and `channel` too (a new video with none takes the source's commonest cached channel); if `infoq_at` is set, carries all of `INFOQ_CLAIMED` (line 175) over the listing's values. |
| `sync_seeds(reg)` / `sync_infoq(reg)` | 373 / 263 | Fold `videos` / `infoq` sources into their catalogs on every run. Write only if the catalog changed. A missing/empty InfoQ cache keeps the previous iq- records and marks the source `stale: true`. |
| `refresh_conference(conf, pace)` | 401 | `--refresh` per conference: enumerate each non-offline source, merge with `hold_shrink`, write catalog with `enumerated_at`. A source returning nothing keeps its cached videos and is marked `stale`; so does one whose listing `merge_source` held (its meta also records `listed`, what the listing returned), with a `!!` line in the log. |
| `speakers_from_title` / `speakers_from_description` / `name_like` | 540 / 563 / 495 | The speaker heuristics; `blocked_words(conf)` (554) blocks the conference's own name words. Tested by `tools/test_speakers.py`. |
| `clean_description` / `clean_tags` | 624 / 653 | Strip link-only lines, hashtag walls, "Subscribe…" lines; fold whitespace inside tags (self-healing on every derive). |
| `keep_video(v, conf, ai_filter, src, floor)` | 678 | The filter: untitled → `min_duration` (unknown duration fails) → `match`/`exclude` regex → `scope == "ai"` AI test → year floor (unknown year passes). Source rules override conference rules; `min_year: null` means no floor. Returns `(keep, reason)`. |
| `boilerplate` / `without_lines` | 766 / 786 | Per-conference: description lines repeated verbatim on >10% of talks and tags on >30% are removed before topic scoring (needs ≥10 talks). |
| `build_talks(reg, only, ai_filter, floor)` | 792 | Per conference: filter, dedupe across conferences (first in registry order wins), two-pass speaker filter (a name on >10% of talks or sharing a word with >6% of names is dropped; stated speakers bypass), topics, and the talk record (827–858). Records governed by the `infoq` source's rules when `infoq_at` is set (765). |
| `render_md` / `MD_TEMPLATE` / `transcript_block` | 996 / 924 / 963 | One markdown file per talk; transcript inlined as ~45 s paragraphs, deep-linked with `&t=` only when `youtube_url` exists. |
| `CSV_FIELDS` / `csv_row` | 1032 | The CSV columns (`url`, not `youtube_url`). |
| `check_not_shrinking` | 1043 | Refuses to write if the new count is <90% of the committed `talks.json` count unless `--allow-shrink`. |
| `generated_at(body)` | 1066 | Keeps the previous stamp when the serialized body is unchanged. |
| `main` | 1098 | Flags below. `--refresh -c` limits enumeration; derive is *always* over every conference (1081). |

CLI: `--refresh`, `-c/--conference SLUG` (repeatable), `--no-ai-filter`,
`--no-min-year`, `--allow-shrink`, `--pace SECONDS` (max jitter between source
enumerations, default 1.5).

Output paths: `atu.TALKS_JSON`, `atu.TALKS_CSV`, `atu.TALKS_MD` (the `talks/`
tree is `rmtree`'d and rebuilt each run, line 1108).

### `tools/enrich.py` (320 lines)

| Symbol | Line | Purpose |
|---|---|---|
| `fetch_api(ids, key)` | 74 | `videos.list?part=snippet,contentDetails`, 50 ids per call, 1 quota unit. Returns `description,published_at,tags,duration_s,channel`. Exits on 403 (quota/restricted key). |
| `fetch_ytdlp(vid)` | 125 | Fallback: full `yt-dlp -J` per video (~1.4 s). Raises `BlockedError` on `BLOCK_MARKERS` (line 122: "Sign in to confirm", 429). |
| `select(reg, args)` | 143 | Which videos need details: the current corpus (`talks.json`) by default, or every cached video with `--all`; skips records with `details_at` unless `--refetch`; whole conferences in priority order; year filter via `atu.year_wanted`. |
| `apply_details(cat, vid, det)` | 196 | Writes `description` (CR/CRLF normalised), `published_at`, `tags` (whitespace-folded), `duration_s`, `channel`, `details_at` onto the catalog record. |
| `main` | 226 | Per conference: API route in batches of 50, or `enrich_ytdlp` (283, threaded, paced, stops the run on the first block). Catalog written after each conference. Videos the API does not return (private/deleted/blocked) get `details_at` + empty description so they are not retried. |

CLI: `-c SLUG`, `--all`, `--priority N`, `--limit N`, `--refetch`, `--year YYYY`
/ `--min-year YYYY` (exclusive), `--include-unknown-year`, `--workers` (yt-dlp
only, default 2), `--min-delay`/`--max-delay`, `--api-key` (default
`$YOUTUBE_API_KEY`).

Cost: key is free, 10,000 units/day. Corpus ≈ 190 units, `--all` over the
whole catalog ≈ 354. The key does nothing for transcripts.

### `tools/infoq.py` (568 lines)

| Symbol | Line | Purpose |
|---|---|---|
| `CONF = "qcon-infoq"`, `PACE = 3.0`, `CACHE = data/infoq` | 68–80 | Hard-wired: this route feeds one registry entry; robots.txt asks for `Crawl-delay: 3`. |
| `editions()` | 150 | Parses the edition filter tags off `/presentations/`; an edition slug must end in `-20YY` (that year is every talk's year). InfoQ exposes only recent editions. |
| `enumerate_edition(slug, pace)` | 169 | Pages `/<edition>/presentations/<offset>/` 12 at a time until a page adds nothing; `has_transcript` from `data-transcript`. |
| `parse_talk(page, rec)` | 266 | Title (`og:title`), speakers (ld+json `author`), description = `og:description` + bio, `duration_s` (ISO 8601), `published_at` (`datePublished`), `video_url`, `transcript_lines`. |
| `parse_transcript(page)` | 244 | `div#presentationNotes`, nested-div aware (`div_inner`, 112); keeps h2/h3 headings, drops InfoQ furniture (`FURNITURE_RE`), splits paragraphs into sentences (`SENTENCE_RE`). |
| `title_key` / `match_existing` / `catalog_index` | 296 / 314 / 350 | Match onto YouTube records by full-length slug; exact match wins; prefix match only if the shared part is ≥ `MIN_PREFIX` (30) chars and exactly one candidate. iq- records are never match targets. |
| `YOUTUBE_ALIASES` / `match_presentation(slug, key, by_key, ids)` | 331 / 340 | Hand-checked pairs `{infoq slug: youtube id}` for a talk InfoQ retitled on YouTube, where no title can match; an alias wins when its id is among the catalogue's video ids (`ids`, not `by_key`, which keeps one id per title), else the title match. Used by `run_edition` and `sync_catalog.claim_for_infoq`. One pair (2026-12-09): `context-engineering-data` → `0kZC1o4ttAQ`. Add one only with evidence beyond the title (speaker in the upload's description, runtime within seconds); the reason goes in a comment beside it. |
| `save_transcript(vid, talk)` | 363 | `atu.segment_plain_text` interpolates starts across `duration_s`; writes `source: "infoq"`, `timing: "estimated"`, `auto_generated: false`. |
| `enrich_existing(rec, talk, edition, stamp)` | 392 | What a match writes onto the YouTube record: `description, speakers, label, year, page_url, infoq_url, published_at, duration_s, details_at, infoq_at`. |
| `run_edition(...)` | 424 | Per edition: enumerate, skip cached talks (re-fetch only if flagged `has_transcript` and the transcript file is missing), fetch, match, write transcript, update cache. Catalog written after every edition. |

CLI: `--year YYYY` (repeatable; edition year, not publish date), `--edition SLUG`,
`--list`, `--limit N` (per edition), `--refetch`, `--dry-run`, `--pace`.

Tests: `tools/test_infoq.py` — `cd tools && python3 test_infoq.py`, 61 offline
checks: the matcher (ambiguity → no match, short prefix → no match, exact beats
prefix), page parsing on an inline fixture (nested div, furniture, headings,
sentence split), segment interpolation, id/url helpers, edition parsing, and
the sync_catalog fold-in (`merge_source` keeps `INFOQ_CLAIMED`, missing cache
keeps iq- records, `claim_for_infoq` is idempotent and folds an aliased
retitled talk).

### `tools/import_kb.py` (212 lines)

Offline import of a conference whose recordings are unlisted on YouTube, from
a corpus built against the conference's agenda API (default `--kb
../presentations/kb`, a private WeAreDevelopers World Congress 2026 corpus
that is not part of this repository).

| Symbol | Line | Purpose |
|---|---|---|
| `read_kb(kb)` | 50 | Reads `<kb>/data/talks.json` and locates `<kb>/data/transcripts/`. |
| `duration_s(talk, tr)` | 60 | End of the last caption cue, falling back to the scheduled slot. |
| `seed_record(talk, tr)` | 88 | One seed video: `video_id,title,duration_s,description,speakers,tags` (track + tags), `published_at` (= `starts_at`, when the talk was given), `session_page`. |
| `convert_transcript(...)` | 104 | Re-keys a kb transcript to the YouTube id, adds `imported_from`. Never overwrites an existing transcript file. |
| `main` | 120 | `--kb PATH`, `--conference SLUG`, `--name` (seed file), `--label`, `--year`, `--channel` (default: most common channel in the catalog), `--origin`, `--dry-run`. |

### `tools/agenda.py` (1301 lines)

Speakers from a conference's own agenda, for talks the corpus already has.
One run reads one agenda, matches its sessions onto that conference's talks
of one year in `data/talks.json`, and writes `data/seeds/<conf>-<year>.json`,
which `sync_seeds()` folds in. A rerun adds entries to that file or replaces
them and never drops one. The rule the module exists to keep: **never
guess a match** — `speakers` is weighted 4x in both rankers
(`data-model.md`), so a wrong name costs more than a missing one.

| Symbol | Purpose |
|---|---|
| `normalise_title(text)` | NFKC, casefold, `&` → `and`, every run of non-alphanumerics → one space. Case, punctuation, quote style and dashes never matter; words are never dropped, so a shortened subtitle is a different title. |
| `match_sessions(sessions, talks, year=2026, variants=None)` | Returns `{matched[{talk, session}], unmatched_sessions[{session, reason}], unmatched_talks[{talk, reason}]}`. Rules below. |
| `seed_videos(matched, catalog_videos, source=None)` | One seed entry per match, sorted by id: `video_id`, the catalogue's own `title`, `duration_s` and `label`, the session's `speakers`, and `session_title` (the audit trail). A session read from another page than the seed's `source` (an adapter with several pages: tessl's London event, Ray Summit's vLLM page) also gets `session_page`, that page's URL, so each speaker list traces to the page that states it; `run()` tags every parsed session with its page. No `description`, `tags` or `published_at`, so enrichment's values stay. |
| `withheld(matched, catalog_videos)` / `withheld_report(items)` | The matches `seed_videos` leaves out, with a reason: `not-in-catalog`; `not-enriched` (no `details_at`: the seed would stamp it and `enrich.py` would skip the video for good); `would-remove-speakers` (the talk already has a speaker the agenda does not name; a seed replaces the list, so it may add names and never drops one). The report lists them under "Matched but not seeded". |
| `carry_forward(videos, previous, result, catalog_videos)` / `kept_report(kept)` | What makes a rerun safe. Returns `(videos, kept)`: the new entries plus every entry of the previous seed whose `video_id` is not among them, unchanged, sorted by id; `kept` is `[{entry, reason}]` for those. The reason is the withheld reason when the talk matched again but is withheld (`would-remove-speakers`, `not-enriched`, `not-in-catalog`), else the talk's unmatched reason (`no-session`, `ambiguous`, `speaker-conflict`), else `not-in-corpus` (the talk is no longer among the year's talks). Without it the entry would fall out of the seed and `merge_source` would delete the talk from the catalogue. The report lists them under "Kept from the previous seed". |
| `build_seed(conference, label, year, source, channel, videos, previous)` | The seed body in the format below; `generated_at` is kept from `previous` when nothing else changed, so a re-run is byte-identical. |
| `unmatched_report(conference, result)` | Markdown for the PR body: the three counts, then every session without a talk and every talk without a session, with its reason. |
| `parse_aiconference(page)` / `aiconference_variants(title)` | The first adapter, for `agenda.aiconference.com` (server-rendered HTML: `section.agenda-day#agenda-day-YYYY-MM-DD` → `button.session-card` → `strong.session-title`, `span.speaker-line` split on " · "; the placeholder "Conference session" means no speakers). The variants undo the channel's title shapes: "Speaker: Title", "Speaker \| Keynote: Title", "Title \| Panel", "Title \| The AI Conference 2026". Only the adapter's own year is stripped: a title ending "\| The AI Conference 2025" says it is another edition's recording and stays whole, so it matches nothing. |
| `parse_sessionize(page)` / `tessl_variants(title)` | Any Sessionize event's public `/api/v2/<id>/view/All` JSON: `sessions[].speakers` are ids into `speakers[].fullName`, the date is the day of `startsAt`, service sessions are skipped. `ai-devcon-tessl` reads its London and NYC 2026 events this way and never tessl.io (D6). Its variants undo "Speaker[s] - Title - AI Native DevCon June 2026" (also "AI DevCon 2026", "DevCon26", "AI DevCon '26", no year), with the speaker prefix checked like any other; another year's suffix is not stripped. Three more shapes, each only with a checked speaker prefix (the maintainer's answer of 2026-12-09): "Speaker[s]: Title"; a title of 95 to 100 characters whose edition suffix YouTube's 100-character limit cut short ("… -", "… - AI N": the tail must start one of `TESSL_SUFFIXES`, the spellings written out) or off altogether, whose byline (dash or colon) is then stripped; and, only when no cut suffix is left in it, the same title offered as a `"start"` candidate for rule 9 (a recognised cut suffix shows that the talk title ended before it, so that title matches exactly or not at all). |
| `parse_aicouncil(page)` / `aicouncil_variants(title)` | aicouncil.com/past-events/2026: the `{"talks": [...]}` element of the page's joined `self.__next_f.push` chunks; per talk the speakers' `name` and `company` and the YouTube `videoId` (`"$undefined"` = none); the date is `conferenceStartDate`, as the page gives no day per talk. Talks of another `year` are skipped. Variant: "Title \| Company" with a company claim. |
| `parse_vllm_conference(page)` / `parse_raysummit_speakers(page)` / `raysummit_variants(title)` | Ray Summit has no full agenda left: the vLLM track's static schedule (`<h3>Weekday, Month D</h3>` per day, one `<article>` per session, "Name (Company), …") and the summit page's `__NEXT_DATA__` speaker cards (`name`, `affiliation`, the talk as rich text; "Presenting Keynote" cards name no talk and are skipped; the first summit day stands in for the date). Variants: "Title \| Company \| Ray Summit 2026" with a company claim, and "Title \| Ray Summit 2026"; other years stay whole. |
| `parse_sched(page)` / `sched_variants(title)` / `_byline_names(byline, session)` | Any Sched event's static `/list/descriptions/` page (no JS, no JSON; robots.txt disallows only `/api` and query strings): one `div.sched-container` per session, `span.session-title`, the date in `div.list-single__date` ("Wednesday April  1, 2026"), each speaker in `.sched-person-session h2 a`; breaks and sponsor slots list nobody. Sched appends " - Names, Company" to the title: `_split_sched_title` cuts it off only when it names one of the session's speakers and keeps its other parts (split on `&`, `,`, `;`, `+`, "and"; a trailing `[…]` note dropped) as the session's `companies`: the companies, and any name the byline spells otherwise than the speaker blocks (KubeCon's "Gabriel Saba" for the block's "Gabe Saba"), so an upload that repeats the agenda's own printed byline is vouched for by it. The exact title makes such a pair; the byline only rejects; `sched_title` keeps the page's own title. Used by `kubecon`, `lf-ai-dev` and `mcp-dev-summit`. The variant strips an upload's last " - Names[, Company]" (also "Title- Names") as a `"byline"` claim (rule 5), and offers a title the uploader cut with "..." before the names as a `"cut"` claim (rule 10). |
| `parse_tmls_speakers(page)` | `mlops-world-tmls`: the speaker cards of torontomachinelearning.com/speakers/ (TMLS 2026; static WordPress/Elementor HTML, no JSON): each card is an `elementor-action` link holding the name (`h5`) and three text blocks, role, company and talk title; cards with one title (compared normalised, so a difference in case does not split a session; the first card's title is kept) are one session with all their names and companies (a "A, B" company is two). The page gives no day, so every session carries the first summit day, 16 June 2026; the URL has no year, so a page whose `h1` is not "Meet 2026 TMLS Speakers" is another edition and yields nothing. Never the Whova agenda embeds (D6). No variants: exact title only. |
| `parse_pretalx(page)` / `pydata_variants(title)` | Any pretalx event's `/<event>/schedule/export/schedule.json`: `schedule.conference.days[].rooms` → talks with `title`, ISO `date` and `persons[].public_name`. A lightning-talk block (the whole title is "Lightning Talks", maybe numbered: "Lightning Talks 2") keeps no speakers: its pretalx person is the host (NumFOCUS), not the people who speak; a talk whose title only contains the phrase keeps its speakers. `pydata` reads the 2026 events of Yerevan, London, PyCon DE and Global. Variants: the 2026 edition tag (" \| Pydata London 26", " [PyCon DE & PyData 2026]") and a leading "Keynote - " dropped with no claim; "Names - Title" and "Names-Title" (the first spaced dash and the first dash, so "Oriol Abril-Pla - …" and "Build-to-own" both work) offer the title with the names as a speaker prefix (rule 5). Another year's tag stays. A tag also restricts the upload to its event's sessions: the variant carries the event as a fifth element, and `match_sessions` binds every candidate of that upload to it, the raw title included, skipping a session whose `event` (the adapter's `events`, stamped by `run()`) differs. An untagged title in two events' agendas stays `ambiguous`. |
| `parse_aie_sessions(page)` / `parse_aie_companies(page)` / `with_companies(sessions, companies)` / `aie_variants(title)` | ai.engineer's static `/<event>/2026/sessions.json` (listed in its `/llms.txt`; Europe, World's Fair and Code Summit; the other 2026 events have HTML schedules only): `title`, `speakers` (names); the day as an ISO `date`, as "April 8" / "Nov 10" (the year from the event's `dates`), or as "Day N — …" counted from the first day of `dates`; an unreadable day stays empty and never matches. The companies come from the event's `speakers.json` (`name` → `company`), attached through the adapter's `companies`. Variant: the channel's "Title — Names[, Company]" (em or en dash, the last one) as a `"byline"` claim (rule 5): every part a session speaker or one of its speakers' companies, at least one a speaker; a company alone ("— Anthropic") rejects, and so does a bracketed part (it would be dropped unchecked). `_byline_names` first takes a company the session lists whole ("Renaissance Geek, Inc.", "Cmd+Ctrl", in any case) off the byline's end, so its own comma or plus never splits it and a fragment of it ("Ctrl") is no company. |
| `ADAPTERS` / `agenda_sources(ad)` | `slug → {year, url, cache, parse, variants}`, or `sources` of `(url, cache[, parse])` for a conference read from several pages (two editions, two partial agendas); `url` is then the seed's `source`. `editions` maps a page to the playlist label (`edition`) of its recordings; `run()` stamps it on the page's sessions (rule 4). `companies` maps a page to `(url, cache, parse)` of the page that gives its speakers' companies (`{name: company}`, AI Engineer's `speakers.json`); `run()` attaches them with `with_companies`. One `parse`/`variants` pair per platform, shared by every site on it. |
| `fetch(slug, url, name, refresh)` | The page from `~/.cache/ai-talks-universe/<slug>/<name>` (outside the repo); only a missing file or `--refresh` goes to the network, with `UA` (the same honest client string as `fetch_transcripts.py`) and `PACE` = 1 s before the request. |
| `run(slug, refresh, dry_run)` / `main` | CLI: `python3 agenda.py <slug> [--refresh] [--dry-run] [--report FILE]`. Reads the existing seed, passes the new entries through `carry_forward`, writes the result (the `channel` and `label` of the file are the most common ones over all its entries, carried ones included). Prints the unmatched report followed by the withheld matches and the entries kept from the previous seed. |

Matching rules, in order (decision D3 of the 2026 coverage plan):

1. Only talks with `year == year` take part; a session dated in another
   year is `wrong-year`. Collection is scoped to 2026 (`ARCHITECTURE.md`).
2. A session without speakers never matches (`no-speakers`).
3. A talk and a session are candidates only when a title candidate of the
   talk — the title, or what the adapter's `variants()` strips it to —
   normalises to exactly the session's title. A dropped word, a shortened
   subtitle or a prefix match is no match (`no-talk` / `no-session`); the
   two exceptions are rules 9 and 10.
4. A talk published before the session's date is not its recording. A
   session that carries an `edition` (the adapter's `editions`) pairs only
   with talks of that edition: one KubeCon event's session never takes
   another event's upload.
5. A variant that removed a speaker prefix counts only if everybody the
   prefix names (split on `&`, `,`, `+`, "and") is one of the session's
   speakers: the full name equal, honorific aside, or a surname alone
   ("Dr. Roe" for John Roe). A shared first name, an extra co-speaker or a
   company the agenda does not list is `speaker-conflict`. The speaker can
   reject a pair; it can never make one. A `"byline"` claim (Sched's
   "Title - Names, Company") is checked part by part (`_byline_names`):
   each part must be a session speaker by the same test or one of the
   companies the agenda prints in its own title, and at least one part a
   speaker; anything else is `speaker-conflict`.
6. A variant may also strip a suffix that claims the speaker's company
   ("Title \| Microsoft AI"). It counts only if the company is one of the
   session speakers' companies, compared by `_same_company`: equal, or one
   name is the start or the end of the other ("Microsoft" / "Microsoft AI",
   "DeepMind" / "Google DeepMind"), each side of an agenda's "A / B" counting,
   and never on generic words alone ("AI", "Labs"); a session listing no
   company vouches for none. Otherwise `speaker-conflict`.
7. A session that carries the `video_id` of its recording (AI Council's
   agenda does) pairs with that video only: another video with the same title
   is `speaker-conflict`. On that video the company claim of rule 6 is not
   needed, since the agenda names the recording itself. The id never makes a
   pair on its own: a retitled upload stays `no-session` (D3, title first).
8. One talk, one session. A tie may be broken only by a session speaker's
   full name standing in the talk's own title; what is still tied is
   `ambiguous` on both sides (two uploads of one panel are left alone).
9. The D3 exception for titles YouTube cut at 100 characters (decided by the
   maintainer on 2026-12-09 for ai-devcon-tessl; `_start_hits`): a variant
   marked `"start"` may match the *start* of an agenda title. It applies only
   when the upload title is 95 to 100 characters long (`YT_CUT_MIN`,
   `YT_TITLE_MAX`), a speaker prefix was removed and names only the
   session's speakers (rule 5), and the rest normalises to at least 30
   characters (`START_MIN`); it may end mid-word ("… Brownfield Codebas").
   Rules 4 and 7 reject as for an exact title. It counts only if exactly one
   session qualifies and no other talk is a candidate for that session (by
   exact title or by its own start, counting a cut upload that also fits a
   second session); otherwise the talk is `ambiguous`. Such
   a pair is never decided by rule 8's tie-breaker. A reworded title still
   never matches.
10. The second D3 exception, for titles the Linux Foundation channels cut
   with "..." before the speakers (decided by the maintainer on 2026-12-09
   for kubecon, lf-ai-dev and mcp-dev-summit; `_cut_hits`): `sched_variants`
   offers an upload "Head... Names" (split at the last "...") as a `"cut"`
   claim, and its Head may match the *start* of a session's bare agenda title
   when all of these hold: the normalised Head is at least 30 characters
   (`START_MIN`); every name after "..." is one of that session's speakers,
   each a different one (`_cut_names`: the full name, or "First L" with the
   first name equal and the surname starting with the initial, "Ajay K" for
   Ajay Sundar Karuppasamy, a hyphenated given name kept whole so "Jan G" is
   not Jan-Philip Gehrcke; nothing after "..." is dropped, a bracketed tail
   included; only the last name of a title of 95 characters or
   more may be cut off, and then counts only as the start of a speaker's
   first name, "Leona" for Leonardo); rules 4 and 7 hold, and an upload
   without a publication date never qualifies. As in rule 9 it
   counts only if exactly one session qualifies and no other upload is a
   candidate for that session, and rule 8 never decides it; otherwise
   `ambiguous`. The names only reject, the Head makes the pair. No "..." or
   no names after it means no start match.

Tests: `tools/test_agenda.py` — `cd tools && python3 test_agenda.py`, 0.1 s,
offline: the normaliser, each matching rule and reason, the seed writer, the
report, the adapters on trimmed copies of the real pages in `tools/fixtures/agenda/`
(`the-ai-conference-2026.html`, `ai-devcon-tessl-2026-sessionize.json`, `ai-council-2026.html`,
`ray-summit-2026-vllm.html`, `ray-summit-2026-anyscale.html`, `sched-2026.html`, `tmls-2026-speakers.html`, `pretalx-2026.json`, `aie-2026-sessions.json` with `aie-2026-speakers.json`), the TMLS cards grouped by title (also when the case differs), the TMLS edition heading, the pretalx lightning block without speakers (and a talk with the phrase in its title keeping them) and the PyData title shapes (a wrong name, another year's tag, another event's session for a tagged upload and an untagged title in two events rejected), the AI Engineer day forms and its byline (another company, another person, a company alone, a bracketed part and a company without `speakers.json` rejected; a company with a comma or a plus accepted), the company and video-id guards, the three tessl title rules and the start-of-title exception, the "..." rule of the Sched adapter (full and short names accepted; a wrong name, a Head under 30 characters, two qualifying sessions, two uploads for one session, another edition, a hyphenated first name cut to its first half, a bracketed tail and a missing upload date rejected), the seed override below through the
real `enumerate_seed` / `merge_source`, and a rerun through `run()` after
the agenda changed (a dropped speaker, a renamed session, a talk gone from
the corpus): the entries stay in the seed and the talks in the catalogue.

**A seed on a video a channel also lists** (verified 2026-11-10, for
`the-ai-conference`): `merge_source()` replaces the listing's record with the
seed's. `speakers` come from the seed; `description`, `published_at` and
`tags` are carried from the enriched record because the seed entry does not
name them; `source_url` becomes the seed source's `url`, so that source's
rules govern the record (an agenda seed carries no `scope`/`min_duration`
override, so the conference's apply); `details_at` becomes the seed's
`generated_at`. A `--refresh` of the channel rewrites the record from the
listing, without speakers, and `sync_seeds()` — which `main` runs right after
on every run — puts the seed's record back, so the speakers survive.

### Cache formats

**`data/catalog/<conf>.json`** (written by `refresh_conference`, `sync_seeds`,
`sync_infoq`, `enrich.py`, `infoq.py`):

```
{ slug, name, enumerated_at, count,
  sources: [ {url, label, year, count, type?, stale?} ],
  videos: { "<video_id>": record } }        # sorted by id
```

A video record (all keys seen in the caches today):

| Field | From | Notes |
|---|---|---|
| `video_id`, `title`, `duration_s`, `channel`, `label`, `year`, `source_url` | enumeration | `label`/`year` are the source's; `year` null for a channel listing |
| `description`, `published_at`, `tags`, `details_at` | enrich.py | `details_at` set means "do not enrich again"; enrich.py stamps unavailable videos too |
| `speakers`, `session_page` | seed | seed fields win over enrichment |
| `speakers`, `page_url`, `infoq_url`, `video_url`, `infoq_at` | infoq.py | `infoq_at` marks a YouTube record InfoQ claimed; `merge_source` then preserves `INFOQ_CLAIMED` across a `--refresh` |

`year_of(v)` (`atu.py:709`) resolves the year as: `year` → year in
`published_at` → year in `label` → year in `title`.

**`data/seeds/<name>.json`** (written by `import_kb.py` and `agenda.py`, read by
`enumerate_seed`):

```
{ conference, channel, label, year, source, generated_at, count,
  videos: [ {video_id, title, duration_s, description, speakers, tags,
             published_at, session_page} ] }
```

The registry source that reads it: `{"type": "videos", "seed":
"<name>.json", "url": ..., "label": ..., "year": ..., "scope": "all",
"min_duration": 0}` — the `url` is only an identifier for `source_url`.

An agenda seed (`agenda.py`) names videos the conference's channel already
lists, so its entries are narrower — `{video_id, title, duration_s, label,
speakers, session_title}`, plus `session_page` (a `SEED_FIELDS` key, so it
lands on the catalogue record) when the session came from another page than
the seed's `source` — and its source carries no overrides:
`{"type": "videos", "seed": "the-ai-conference-2026.json", "url":
"https://agenda.aiconference.com/?embedded=1", "label": "The AI Conference",
"year": 2026}`. `enumerate_seed` reads a per-video `label` before the
source's, which is how the talk keeps its `edition`; `session_title` is not
in `SEED_FIELDS` and stays in the seed file.

**`data/infoq/<edition>.json`** (written by `run_edition`, read by
`enumerate_infoq`):

```
{ edition, name, year, fetched_at, count,
  talks: { "<infoq-slug>": {slug, page_url, has_transcript, title, description,
            speakers, duration_s, published_at, video_url,
            id,                # YouTube id if matched, else "iq-<slug>"
            matched_youtube, edition, edition_name, year,
            transcript_words, fetched_at} } }
```

Only `matched_youtube: false` talks reach the corpus from this file; matched
ones already live on their YouTube record in `data/catalog/qcon-infoq.json`.

Transcript file format (shared with `transcripts.md`): `{video_id, title,
conference, language, auto_generated, source, timing, word_count, segments:
[{start, duration, text}]}`; InfoQ writes `source: "infoq"`, `timing:
"estimated"`.

### Related

- `tools/atu.py`: `load_registry`, `load_catalog`/`catalog_path`, `write_json`
  (indent 2, or compact for transcripts), `year_of`, `add_year_args`/`year_wanted`,
  `looks_ai`, `topics_of`, `segment_plain_text`, `is_youtube_id`, `INFOQ_ID_PREFIX`.
- `tools/check_registry.py`: `conferences.json` must agree with `ai-conferences.md`.
- `tools/refresh_report.py`: field-level diff of a rebuilt corpus vs the
  committed one; used by `tools/refresh_local.sh` (which runs `sync_catalog.py
  --refresh`, `enrich.py`, the fetcher, `sync_catalog.py`, `build_index.py` —
  see `publishing.md`).

## How

Standard rebuild (from `tools/`):

```bash
python3 sync_catalog.py --refresh        # ~10 min, network
python3 enrich.py                        # needs YOUTUBE_API_KEY, else slow yt-dlp
python3 sync_catalog.py                  # offline derive
python3 build_index.py
```

Adding a conference (registry schema in `data-model.md`):

1. Edit `conferences.json` and `ai-conferences.md` together; `python3 check_registry.py`.
   Prefer per-edition playlists (with `year`) over a whole channel for vendors;
   use `first: N` as a recency cap on channels. A playlist never picks up the
   next edition; `refresh_report.py` lists the conferences where one is due.
2. `python3 sync_catalog.py --refresh -c <slug>` — enumerates and derives.
3. If the conference is `scope: "ai"`: `python3 enrich.py --all -c <slug>
   --include-unknown-year`, then `python3 sync_catalog.py` again. The AI
   filter reads descriptions, so titles that never say "AI" are dropped
   until this runs. docs/STATE.md lists enrich *before* the first `--refresh`;
   that cannot work for a new slug (enrich.py reads the catalog, which does
   not exist yet) — enumerate first, as here.
4. `python3 build_index.py`; transcripts per `transcripts.md`.
5. Unlisted recordings: write a seed (`import_kb.py` or by hand in the seed
   format above) and register a `type: "videos"` source; it is folded in on
   every run without `--refresh`.

Speakers from an agenda (the site research per conference is the
"Agenda (2026)" line of its block in `ai-conferences.md`; a line marked
**restricted** means ask before fetching):

```bash
python3 agenda.py <slug> --dry-run       # the match and the unmatched report, nothing written
python3 agenda.py <slug>                 # writes data/seeds/<slug>-<year>.json
# first time: register {"type": "videos", "seed": "<slug>-<year>.json", "url": <agenda URL>,
#             "label": <the channel source's label>, "year": <year>} in conferences.json
python3 sync_catalog.py && python3 build_index.py && python3 refresh_report.py
```

A new site needs an entry in `agenda.ADAPTERS`, a trimmed fixture under
`tools/fixtures/agenda/` and its checks in `test_agenda.py`; a site on a
platform that already has a parser reuses it.

Invariants and caveats:

- `sync_catalog.py` without `--refresh` must leave a clean tree clean. If a
  no-op run dirties `talks.json` or `talks/`, something upstream is
  non-deterministic (dict order, wall clock, an un-normalised field) — fix
  that, do not commit the churn.
- `-c` scopes enumeration only. Derive always runs over every conference, and
  the shrink guard compares against the committed `talks.json`; a partial
  catalog checkout will trip it. `--allow-shrink` is for a real drop only.
- Never hand-edit `data/catalog/` for metadata fixes: `enrich.py --refetch`
  or the next `--refresh` merge will overwrite it. Fix the derive step
  (`clean_*`, speaker rules, `keep_video`) instead; those are re-applied on
  every run.
- `details_at` is the "already enriched" flag for every route (Data API,
  seed, InfoQ). Clearing it is how to force a re-enrich of one record;
  `--refetch` does it for a selection.
- InfoQ-claimed records (`infoq_at`) are governed by the `infoq` source's
  rules (`scope: "all"`) at derive time, and their InfoQ fields survive a
  channel `--refresh`. Do not "simplify" `merge_source` by dropping
  `INFOQ_CLAIMED`; `test_infoq.py` covers this.
- `infoq.py` de-duplicates against the catalog as of the run; a talk that
  reaches the YouTube channel later is folded by `claim_for_infoq` on the
  next sync. Do not lower `--pace` below 3.
- A `first: N` cap is a recency window, not a listing. When N videos come
  back, whatever the cache holds beyond them stays (2026-09-06: 16 AI Engineer
  talks, two with transcripts, were about to be deleted for having been
  pushed past `first: 900` by 15 new uploads). Only a listing shorter than
  the cap can vouch that a video is gone.
- A shorter listing is not proof either: a channel that moved its back
  catalogue still answers. 2026-12-10: W&B moved its talks to @CoreWeave,
  `@WeightsBiases/videos` listed 8 of the 288 cached, and a `--refresh` would
  have deleted 49 fully-connected-wandb talks (three with transcripts). A
  `--refresh` now holds removals of 10 or more that are over half the source
  and marks it `stale` with `listed`; a `!!` line in the refresh log says so.
  The fix is a registry edit (point the source at the new channel), not
  `--allow-shrink`. Seeds are not held: removing seed entries is the
  maintainer's own edit.
- yt-dlp's flat channel listing returns `channel: null` since 2026.08.19
  (title and duration intact, so nothing reads as throttled). `merge_source`
  keeps the cached channel; `refresh_report.py`'s channel row is the alarm if
  that ever regresses again.
- Do not run yt-dlp-route `enrich.py` alongside a transcript fetch: it spends
  the same per-IP reputation. With `YOUTUBE_API_KEY` set there is no such
  conflict.
- Year-scoped enrich runs need `--include-unknown-year`, otherwise they can
  only re-select talks whose year is already known.
- `talks/` is deleted and rewritten every derive; anything placed there by
  hand is lost.
- An agenda seed never lowers the bar to raise the yield. The-ai-conference
  matched 82 of 134 sessions on 2026-11-10 (all 82 seeded); most of the rest are
  titles the channel shortened, and they stay in the unmatched report. The only
  start-of-title matches are the two the maintainer approved (D3 exceptions,
  2026-12-09): rule 9, an upload title YouTube cut at 100 characters, for
  ai-devcon-tessl only; rule 10, a Sched "Head... Names" title, for kubecon,
  lf-ai-dev and mcp-dev-summit only. Do not add any other prefix, fuzzy or
  speaker-only matching to `match_sessions`; fix a title *format* in the
  adapter's `variants()` instead.
- An agenda seed never removes a speaker; a match that would is withheld as
  `would-remove-speakers` until a person decides. When the speaker in the way
  is a wrong guess, fix the guess, not the guard: `bwcDajorABo` ("Startup
  Showdown | The AI Conference 2026") had been given the speaker "Startup
  Showdown" by the title heuristic; the maintainer decided on 2026-11-10 to
  take the agenda's eleven names, so "showdown" went into `NOT_A_NAME`, the
  talk lost the guess on the next derive and `agenda.py` then seeded it.
  Order matters: derive first, then `agenda.py`, then derive again.
- An agenda seed pins what it copied. The title and duration in the seed are
  the catalogue's as of the day `agenda.py` ran, and a seeded video stays in
  the catalogue even if the channel later drops it (its `source_url` is the
  seed's). A rerun of `agenda.py` keeps that promise: `merge_source` deletes
  every video of a seed that the seed stopped listing, so `carry_forward`
  keeps each previous entry the rerun did not produce again (the agenda
  dropped one of its speakers, renamed the session, or the talk left the
  year) exactly as it was and reports it under "Kept from the previous
  seed". A kept entry is therefore as old as its last successful match. To
  take one out, delete it from the seed file by hand, knowing the talk then
  leaves the catalogue until a `--refresh` lists it again. **Do not delete a registered seed file to start over:**
  `sync_seeds()` then removes the seed's videos from the catalogue, and a
  `--refresh` brings them back without their descriptions. To redo a seed,
  restore `data/catalog/<slug>.json` from before the seed (git), delete the
  seed file, then run `sync_catalog.py` and `agenda.py <slug>` again; that
  is how the 2026-11-10 seed was regenerated after the rules were tightened.
- A previous edition's recordings uploaded in the edition's year carry that
  `year` (it comes from `published_at`) and so take part in matching; the
  date guard and the exact title keep them out. The 2025 talks of The AI
  Conference, uploaded January–September 2026, are in its "talks without a
  session" list for that reason and have no 2026 agenda entry to match.

## Diagrams

Selective views of the behavior specified above; omitted fields and branches
remain defined by the detailed sections in this spec. Update the relevant
diagram with a change to that flow; keep rationale in `docs/ARCHITECTURE.md`.

### Pipeline stages

```mermaid
flowchart TD
    A["sync_catalog.py --refresh<br/><i>enumerate</i>: one page request per 100 videos<br/>writes data/catalog/&lt;conf&gt;.json"]
    B["enrich.py<br/><i>enrich</i>: 1 Data API unit per 50 videos<br/>writes descriptions, published_at, tags into the same catalog files"]
    C["fetch_transcripts.py<br/><i>transcribe</i>: one Supadata credit per talk, or a metered per-IP sitting<br/>writes data/transcripts/&lt;id&gt;.json"]
    C2["infoq.py<br/>metadata + transcript per page at robots.txt's 3 s<br/>writes data/infoq/, data/transcripts/, and onto matched catalog records"]
    C3["import_kb.py<br/>offline: another corpus → data/seeds/ + data/transcripts/"]
    C4["agenda.py<br/>a conference agenda, exact-title match<br/>→ data/seeds/ (speakers only)"]
    D["sync_catalog.py<br/><i>derive</i>: offline, idempotent<br/>catalog + seeds + infoq → talks.json, talks.csv, talks/**.md"]
    E["build_index.py<br/>offline, idempotent<br/>talks.json + transcripts → talks.db, search-meta.json, tindex/"]
    F["git push main → pages.yml → gh-pages"]

    A --> B --> D
    C --> D
    C2 --> D
    C3 --> D
    C4 --> D
    D --> E --> F
    E -. "query.py / excerpt.py rebuild talks.db themselves when it is stale" .-> E
```
