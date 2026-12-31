---
id: kQZ3EbO4T7Q
title: "[un]prompted.au 2026 - From Diff to Primitive... - Saurabh Kumar"
slug: un-prompted-au-2026-from-diff-to-primitive-saurabh-kumar
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted.au 2026"
year: 2026
speakers: ["Saurabh Kumar"]
channel: "Unprompted au"
duration_min: 24
published_at: 2026-10-20T03:36:49Z
video_id: kQZ3EbO4T7Q
url: https://www.youtube.com/watch?v=kQZ3EbO4T7Q
youtube_url: https://www.youtube.com/watch?v=kQZ3EbO4T7Q
tags: []
topics: []
transcript: false
---

# [un]prompted.au 2026 - From Diff to Primitive... - Saurabh Kumar

**Saurabh Kumar**

`[un]prompted` · `[un]prompted.au 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=kQZ3EbO4T7Q) · [Conference site](https://unpromptedcon.org/)

## Description

Zenshin, an LLM auditor that only hands over reproduced WebKit bugs: call-graph reachability, cross-model debate, and an ASAN binary as the final judge. Eight WebKit CVEs so far, plus the funnel numbers and where it still falls flat.

Point an LLM at a few million lines of WebKit and it will happily hand you a wall of plausible-sounding bugs, almost all false. This talk is about the machine I built (Zenshin) that instead hands me *reproduced* ones — validated by an actual call graph, argued down by a cross-model debate, and only accepted once an AddressSanitizer binary agrees. It has found 8 Safari CVEs so far, with 2 more awaiting fixes. I'll walk through the full pipeline, the design decisions that turned "plausible" into "proven," real bugs from diff to exploitable primitive, the numbers (candidate → crash → primitive funnel, cost, false-positive rate), and — just as important — where it falls flat and why turning a crash into impact is still a human job. If you're trying to get *real* memory-safety bugs out of an LLM on a large C/C++ target, this is what worked and what didn't.
