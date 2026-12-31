---
id: dirayfPZPqE
title: "Deploying Agents For On-Call Alert Triaging"
slug: deploying-agents-for-on-call-alert-triaging
conference: mlops-world-tmls
conference_name: "MLOps World / Toronto Machine Learning Summit"
category: "Practitioner AI conferences"
edition: "MLOps World / TMLS"
year: 2026
speakers: []
channel: "Toronto Machine Learning Society (TMLS)"
duration_min: 32
published_at: 2026-12-28T18:21:12Z
video_id: dirayfPZPqE
url: https://www.youtube.com/watch?v=dirayfPZPqE
youtube_url: https://www.youtube.com/watch?v=dirayfPZPqE
tags: ["machine learning", "artificial intelligence", "data science", "machine learning simplified", "automated machine learning", "developers", "Automated ML", "ml", "machine learning operations", "mlops", "education"]
topics: ["Agents & orchestration"]
transcript: true
---

# Deploying Agents For On-Call Alert Triaging

**Speaker not identified**

`MLOps World / Toronto Machine Learning Summit` · `MLOps World / TMLS` · `2026` · `32 min`

`#machine learning` `#artificial intelligence` `#data science` `#machine learning simplified` `#automated machine learning` `#developers` `#Automated ML` `#ml` `#machine learning operations` `#mlops` `#education`

[Watch the recording](https://www.youtube.com/watch?v=dirayfPZPqE) · [Conference site](https://mlopsworld.com/)

## Description

Zachary Carrico, Senior AI/ML Engineer, Apella

About the Speaker:
Zac is a Senior AI/ML Engineer at Apella, specializing in AI products for improving surgical operations. He has a deep interest in healthcare applications of AI, and has worked on cancer and Alzheimer's disease diagnostics. He has end-to-end experience developing AI systems: from early research to serving thousands of daily customers. Zac is an active member of the Data and AI community, having presented at conferences such as Ray Summit, TWIML AI, Data Day, and MLOps & GenAI World. He has also published eight journal articles. His passion lies in advancing AI and streamlining the deployment and monitoring of models, reducing complexity and time. Outside of work, Zac enjoys spending time with his family in Austin and traveling the world in search of the best surfing spots.

Abstract:
An on-call agent swarm multiplies the cost of production alert noise. They happily burn tokens investigating alerts and coming up with plausible sounding, but incorrect root causes. To mitigate this requires understanding their biases and an alert triage layer in front of the agent swarm.

Per alert, that layer answers three questions: is this worth investigating, does it belong with other alerts as one incident, and how many agents does it get? It feeds co-firing alerts into the swarms context and throttles agent parallelization.

We evaluated the ability of agents to reach the same root cause humans achieved on incident post-mortems. We quickly found that there’s a lot of context that agents didn’t have access to or didn’t consider investigating. Understanding the context that is most helpful to identifying a root cause also allowed us to better guide agent task ownership. Through iterative refinements we improved their performance.

Identifying the production alerts that provide the greatest signal-to-noise allowed us to deploy the swarm with precision. Having humans review the swarm’s conclusions provides new training data to optimize their behavior with.

You'll leave with a playbook for deploying agents for on-call alert triaging, mistakes we made that we hope you won’t repeat, and an orchestration layer that keeps agent cost bounded.

## Transcript

*45 words · source: supa (en, exact timings)*

**[1:58](https://www.youtube.com/watch?v=dirayfPZPqE&t=118s)** uh uh >> Thank you.

**[4:01](https://www.youtube.com/watch?v=dirayfPZPqE&t=241s)** Thank you. >> can

**[8:05](https://www.youtube.com/watch?v=dirayfPZPqE&t=485s)** >> I thought >> and

**[12:11](https://www.youtube.com/watch?v=dirayfPZPqE&t=731s)** >> and >> Yeah.

**[16:15](https://www.youtube.com/watch?v=dirayfPZPqE&t=975s)** >> So if you

**[18:50](https://www.youtube.com/watch?v=dirayfPZPqE&t=1130s)** >> This is the last week >> investigating the

**[22:50](https://www.youtube.com/watch?v=dirayfPZPqE&t=1370s)** >> Um >> I think

**[25:12](https://www.youtube.com/watch?v=dirayfPZPqE&t=1512s)** Yes. You are

**[29:08](https://www.youtube.com/watch?v=dirayfPZPqE&t=1748s)** >> I think >> This is
