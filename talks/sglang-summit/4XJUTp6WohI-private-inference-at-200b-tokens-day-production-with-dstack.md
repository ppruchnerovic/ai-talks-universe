---
id: 4XJUTp6WohI
title: "Private Inference at 200B Tokens/Day: Production with dstack and SGLang | Hang Yin"
slug: private-inference-at-200b-tokens-day-production-with-dstack
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Hang Yin"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-09T18:33:44Z
video_id: 4XJUTp6WohI
url: https://www.youtube.com/watch?v=4XJUTp6WohI
youtube_url: https://www.youtube.com/watch?v=4XJUTp6WohI
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Private Inference at 200B Tokens/Day: Production with dstack and SGLang | Hang Yin

**Hang Yin**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=4XJUTp6WohI) · [Conference site](https://www.lmsys.org/)

## Description

Phala’s Hang Yin asks how a client can check who has access to its prompts on a hosted inference service. He traces a request through dstack, from the client’s verification of the software and hardware to a gateway that checks each SGLang worker.

Yin then measures what confidential computing costs in production. CPU wakeups, encrypted copies, and communication across GPUs affect performance differently. He closes with how the team diagnosed failures from request metadata while keeping prompt and response text private.

Chapters
00:00 Who can read a hosted inference request?
01:58 Running a model in protected hardware
02:42 Verifying the hardware and software
04:54 Attestation across a fleet of workers
06:50 Measuring confidential-computing overhead
09:20 Encrypted copies and GPU communication
12:52 Closing the performance gap
13:20 Debugging without prompt contents

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
