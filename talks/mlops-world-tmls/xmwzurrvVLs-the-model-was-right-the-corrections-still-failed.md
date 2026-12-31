---
id: xmwzurrvVLs
title: "The Model Was Right. The Corrections Still Failed."
slug: the-model-was-right-the-corrections-still-failed
conference: mlops-world-tmls
conference_name: "MLOps World / Toronto Machine Learning Summit"
category: "Practitioner AI conferences"
edition: "MLOps World / TMLS"
year: 2026
speakers: []
channel: "Toronto Machine Learning Society (TMLS)"
duration_min: 22
published_at: 2026-12-28T18:15:42Z
video_id: xmwzurrvVLs
url: https://www.youtube.com/watch?v=xmwzurrvVLs
youtube_url: https://www.youtube.com/watch?v=xmwzurrvVLs
tags: ["machine learning", "artificial intelligence", "data science", "machine learning simplified", "automated machine learning", "developers", "Automated ML", "ml", "machine learning operations", "mlops", "education"]
topics: ["Classic ML & data science", "Data engineering & MLOps", "Science, healthcare & applied ML"]
transcript: true
---

# The Model Was Right. The Corrections Still Failed.

**Speaker not identified**

`MLOps World / Toronto Machine Learning Summit` · `MLOps World / TMLS` · `2026` · `22 min`

`#machine learning` `#artificial intelligence` `#data science` `#machine learning simplified` `#automated machine learning` `#developers` `#Automated ML` `#ml` `#machine learning operations` `#mlops` `#education`

[Watch the recording](https://www.youtube.com/watch?v=xmwzurrvVLs) · [Conference site](https://mlopsworld.com/)

## Description

Deji Andrew, Manager, Systems & Data Platforms, Niagara Bottling

About the Speaker:
Deji Andrew is Manager of Systems & Data Platforms at Niagara Bottling, a $3B+ beverage manufacturer operating 50+ production facilities. He works on ML and data infrastructure supporting supply chain, warehouse operations, and production planning. Over the past several years he has built and deployed production ML systems across the company's operations - including a warehouse pallet retrieval predictor, a real-time production overrun correction pipeline, and a downtime prediction system running across nine facilities - alongside the data infrastructure that supports them. His work focuses on the specific failure modes that emerge when ML systems act on physical control systems rather than digital ones. He holds a BS in Engineering from Harvey Mudd College and is completing an MS in Data Science at the University of Pennsylvania.

Abstract:
A LightGBM model was deployed across production lines to predict and correct overruns mid-job, reducing average overproduction from +24 cases to +2 on historical data. In pilot, the corrections worked: overruns vanished. But a closer look at the production data showed something different. When the order target was reduced by 21 cases, the line overproduced the new target by 18. The system was not being corrected - it was negotiating with the correction, regenerating overrun relative to whatever target the machine was now working toward. Compounding this: corrected jobs left no trace in the training data that a human had intervened, meaning the model, on retraining, would learn to stop flagging the problem it had been built to solve. This talk walks through the pilot data, explains why conservatism in the loss function wasn't enough, and argues that the real gap isn't in the model - it's in the experiment infrastructure that doesn't exist between a prediction and a PLC. Attendees will leave with a concrete mental model of reflexivity and contamination in industrial ML deployment, a framework for when not to close the automation loop, and specific reasons the standard MLOps playbook (holdouts, impression logging, A/B frameworks) doesn't transfer to systems that act on physical state.

## Transcript

*79 words · source: supa (en, exact timings)*

**[0:22](https://www.youtube.com/watch?v=xmwzurrvVLs&t=22s)** My team So typically This is the first real job we have to

**[1:58](https://www.youtube.com/watch?v=xmwzurrvVLs&t=118s)** >> So, So, >> So,

**[4:21](https://www.youtube.com/watch?v=xmwzurrvVLs&t=261s)** So the idea is >> That was the the song.

**[7:52](https://www.youtube.com/watch?v=xmwzurrvVLs&t=472s)** So So >> So, on the space, I always to So, we actually found

**[9:55](https://www.youtube.com/watch?v=xmwzurrvVLs&t=595s)** So it's >> historically >> real.

**[13:21](https://www.youtube.com/watch?v=xmwzurrvVLs&t=801s)** However, >> So,

**[16:31](https://www.youtube.com/watch?v=xmwzurrvVLs&t=991s)** >> And then we can And

**[18:00](https://www.youtube.com/watch?v=xmwzurrvVLs&t=1080s)** then >> So So in conclusion

**[20:27](https://www.youtube.com/watch?v=xmwzurrvVLs&t=1227s)** >> Uh I think we will have a few minutes for the next session for questions.
