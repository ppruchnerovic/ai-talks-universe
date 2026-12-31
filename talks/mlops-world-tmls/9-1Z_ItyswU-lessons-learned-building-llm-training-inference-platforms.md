---
id: 9-1Z_ItyswU
title: "Lessons learned building LLM training/inference platforms"
slug: lessons-learned-building-llm-training-inference-platforms
conference: mlops-world-tmls
conference_name: "MLOps World / Toronto Machine Learning Summit"
category: "Practitioner AI conferences"
edition: "MLOps World / TMLS"
year: 2026
speakers: []
channel: "Toronto Machine Learning Society (TMLS)"
duration_min: 25
published_at: 2026-12-28T18:21:06Z
video_id: 9-1Z_ItyswU
url: https://www.youtube.com/watch?v=9-1Z_ItyswU
youtube_url: https://www.youtube.com/watch?v=9-1Z_ItyswU
tags: ["machine learning", "artificial intelligence", "data science", "machine learning simplified", "automated machine learning", "developers", "Automated ML", "ml", "machine learning operations", "mlops", "education"]
topics: ["Data engineering & MLOps", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Lessons learned building LLM training/inference platforms

**Speaker not identified**

`MLOps World / Toronto Machine Learning Summit` · `MLOps World / TMLS` · `2026` · `25 min`

`#machine learning` `#artificial intelligence` `#data science` `#machine learning simplified` `#automated machine learning` `#developers` `#Automated ML` `#ml` `#machine learning operations` `#mlops` `#education`

[Watch the recording](https://www.youtube.com/watch?v=9-1Z_ItyswU) · [Conference site](https://mlopsworld.com/)

## Description

Eric Riddoch, FDE, AI/ML Systems, Flexion

About the Speaker:
Eric has worked in MLOps for most of his career. He led the ML Platform efforts at BENlabs, then Pattern (largest seller on Amazon.com), and then Subquadratic (a frontier LLM research lab working on cheaper attention mechanisms). Eric authored two best-selling MLOps courses through MLOps Club, and currently works as a forward deployed engineer at Flexion.

Abstract:
There are two main obstacles that make LLMOps harder than classical MLOps: data gravity (the models and datasets are big) and GPUs. How do I find 'affordable' GPUs? Neoclouds are cheaper, but they are of mixed quality. What about minimizing GPU idle time? You can treat your GPUs like a job queue, but how do you share between training and serving workloads? How do you make a queue 'ergonomic' for researchers to use? How do you make runs reproducible and avoid dependency hell? uv is great, but it makes you 'solve' dependencies by hand when it comes to CUDA. I do not have all the answers, but I will share many things I learned through working on these problems.

## Transcript

*59 words · source: supa (en, exact timings)*

**[0:10](https://www.youtube.com/watch?v=9-1Z_ItyswU&t=10s)** It's tasty. >> So >> the biggest

**[3:56](https://www.youtube.com/watch?v=9-1Z_ItyswU&t=236s)** And >> Yeah. >> quickly So

**[6:03](https://www.youtube.com/watch?v=9-1Z_ItyswU&t=363s)** >> So So So

**[8:16](https://www.youtube.com/watch?v=9-1Z_ItyswU&t=496s)** >> Yeah. >> So

**[10:35](https://www.youtube.com/watch?v=9-1Z_ItyswU&t=635s)** >> So this >> and got

**[12:21](https://www.youtube.com/watch?v=9-1Z_ItyswU&t=741s)** Yeah. Yeah.

**[14:13](https://www.youtube.com/watch?v=9-1Z_ItyswU&t=853s)** >> like if you uh

**[16:15](https://www.youtube.com/watch?v=9-1Z_ItyswU&t=975s)** >> I think >> all the tools in my pocket.

**[20:21](https://www.youtube.com/watch?v=9-1Z_ItyswU&t=1221s)** >> So >> Yeah.

**[22:24](https://www.youtube.com/watch?v=9-1Z_ItyswU&t=1344s)** Okay back. >> You're positive.

**[24:34](https://www.youtube.com/watch?v=9-1Z_ItyswU&t=1474s)** >> There's so much more inside.
