---
id: ViiU9y9chnk
title: "Tim de Waal - Prompt, Patch, Prove | [un]prompted 2, 2026"
slug: tim-de-waal-prompt-patch-prove-un-prompted-2-2026
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Tim de Waal"]
channel: "unprompted"
duration_min: 25
published_at: 2026-11-24T20:07:52Z
video_id: ViiU9y9chnk
url: https://www.youtube.com/watch?v=ViiU9y9chnk
youtube_url: https://www.youtube.com/watch?v=ViiU9y9chnk
tags: []
topics: ["Prompting & context engineering", "Security, safety & red teaming"]
transcript: false
---

# Tim de Waal - Prompt, Patch, Prove | [un]prompted 2, 2026

**Tim de Waal**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=ViiU9y9chnk) · [Conference site](https://unpromptedcon.org/)

## Description

Tim de Waal, Member of Technical Staff, OpenAI, speaks at [un]prompted 2, 2026 on: Prompt, Patch, Prove.

Attackers can analyze firmware in hours. Defenders may wait weeks for an update. Can defenders build temporary, testable repairs without pretending to replace the vendor?
On an authorized ASUS RT-BE82U laboratory router, we used an agentic coding model to analyze build 39099 and repair two published vulnerabilities: CVE-2025-15101, an authenticated command injection in the root web server, and CVE-2026-11851, an authenticated SQL-injection path. The model traced request data into the exact ARM sinks, proposed hash-locked patches, generated negative tests, and helped reconstruct the firmware package.
I will show the original and patched assembly, what the model got wrong, the evidence gates that caught it, and a reusable prompting protocol for defensive binary repair.
