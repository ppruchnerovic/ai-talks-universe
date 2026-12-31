---
id: Jbb0bbGihCc
title: "Training Robot Policies from Object Storage: LeRobot's Native LanceDB Backend -D. Kobayashi, LanceDB"
slug: training-robot-policies-from-object-storage-lerobot-s
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-12-14T00:14:24Z
video_id: Jbb0bbGihCc
url: https://www.youtube.com/watch?v=Jbb0bbGihCc
youtube_url: https://www.youtube.com/watch?v=Jbb0bbGihCc
tags: []
topics: ["Multimodal, vision, speech & robotics", "Training, fine-tuning & model building"]
transcript: false
---

# Training Robot Policies from Object Storage: LeRobot's Native LanceDB Backend -D. Kobayashi, LanceDB

**Speaker not identified**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=Jbb0bbGihCc) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Training Robot Policies from Object Storage: LeRobot's Native LanceDB Backend - Daisuke Kobayashi, Support Engineer, LanceDB

LeRobot is Hugging Face's PyTorch library for real-world robotics, and its dataset format gave the community a shared standard. But robot learning data is multimodal and growing fast: long multi-camera videos, states, actions and language instructions in every episode. Training from object storage with global shuffling, and finding the right episodes first, still means copying data or stitching systems together.

LanceDB and the LeRobot team upstreamed LanceDB as the first non-LeRobot storage backend. Users keep the familiar LeRobotDataset API and read Lance datasets in place from the Hub, HF buckets or S3.

This session covers:
- How episodes, frames and videos are laid out as tables for random access
- Feeding PyTorch: map-style datasets, global shuffle from object storage, and pitfalls with parallel workers
- Using the same table to search, curate and train, with vector and full-text search
- What it took to move from an external plugin into LeRobot core

You'll leave with steps to try in your own LeRobot setup, and a clear view of when this design helps and its current limits.
