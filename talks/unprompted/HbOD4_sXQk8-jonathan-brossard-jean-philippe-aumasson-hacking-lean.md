---
id: HbOD4_sXQk8
title: "Jonathan Brossard & Jean-Philippe Aumasson - Hacking Lean Proofs | [un]prompted 2, 2026"
slug: jonathan-brossard-jean-philippe-aumasson-hacking-lean
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Hacking Lean Proofs"]
channel: "unprompted"
duration_min: 23
published_at: 2026-11-24T20:04:55Z
video_id: HbOD4_sXQk8
url: https://www.youtube.com/watch?v=HbOD4_sXQk8
youtube_url: https://www.youtube.com/watch?v=HbOD4_sXQk8
tags: []
topics: ["Security, safety & red teaming"]
transcript: false
---

# Jonathan Brossard & Jean-Philippe Aumasson - Hacking Lean Proofs | [un]prompted 2, 2026

**Hacking Lean Proofs**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=HbOD4_sXQk8) · [Conference site](https://unpromptedcon.org/)

## Description

Jonathan Brossard, Prince of Darkness, PSIRT.COM & Jean-Philippe Aumasson, Cryptography Team Lead, Cloudflare, speak at [un]prompted 2, 2026 on: Hacking Truth: Forged Lean Proofs and the Risk of Verifier Bugs.

Bugs in provers like Lean and Rocq can let you prove 1=0 and other
falsehoods. That's nothing new. But in the age of "vericoding" the
stakes have changed. How much trust should we place in machine-checked
proofs and formally verified cryptographic software?
We revisit seven previously reported soundness bugs in Lean and Rocq,
some still unpatched. Recognizing them as security vulnerabilities, we
requested and obtained seven CVEs. Exploiting these bugs, we show:
- Forged proofs of P = NP, the Riemann Hypothesis, and other Millennium
Prize Problems. Our proofs are deliberately short and unlikely to fool
an expert human reviewer, but more elaborate and convincing forgeries
could be constructed.
- A sabotaged Fiat-Crypto field multiplier that always returns zero,
while its original correctness theorem remains accepted.
Fiat-Crypto-derived code is used by BoringSSL and other prominent
projects.
- We also demonstrate soundness failures in Z3, including one that makes
downstream verification tools accept false claims.
We provide reproducible Docker PoCs for these results.
None of the prover/verifier projects appeared to have a documented
security disclosure policy. It's now time to treat them as security
boundaries and prioritize fixing exploitable bugs, with proper
disclosure processes, lest more false proofs and results creep into the
ecosystem, accidentally or maliciously.
Finally, we present a new 1911-line Rocq formalization of a
constructive reduction to Rice's theorem, concerning the undecidability
of nontrivial semantic properties of programs, which got us started on
this research.
