---
id: Nblb4N2q6eg
title: "Felipe Zimmerle - Agent Authorization Is Not a Vault Problem |"
slug: felipe-zimmerle-agent-authorization-is-not-a-vault-problem
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Felipe Zimmerle"]
channel: "unprompted"
duration_min: 20
published_at: 2026-11-24T20:05:34Z
video_id: Nblb4N2q6eg
url: https://www.youtube.com/watch?v=Nblb4N2q6eg
youtube_url: https://www.youtube.com/watch?v=Nblb4N2q6eg
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Felipe Zimmerle - Agent Authorization Is Not a Vault Problem |

**Felipe Zimmerle**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=Nblb4N2q6eg) · [Conference site](https://unpromptedcon.org/)

## Description

Felipe Zimmerle, CTO, KonaSense & Rodrigo Branco, Vulnerability Researcher, Anthropic, speak at [un]prompted 2, 2026 on: Agent Authorization Is Not a Vault Problem.

Almost every agent-approval product shows the human a summary produced by the thing being approved. The signature covers bytes, the human reads prose, and nothing binds the two.
We built the device that has to see, display and approve the exact bytes before a key signs: a real USB authenticator that gates ssh logins and FIDO2 assertions on a physical button. Then we attacked our own protocol before implementing it. Our first design had the desktop signing bytes chosen by the remote server, which is a signing oracle wearing a co-authorization costume. Our bring-up firmware answered plaintext control frames on an unprivileged HID channel.
The transferable finding: any co-authorization design that reaches for a detached signature over the operation has probably built the same oracle. All open source, MIT OR Apache-2.0.
