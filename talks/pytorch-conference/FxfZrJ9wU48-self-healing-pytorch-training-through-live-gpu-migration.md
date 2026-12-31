---
id: FxfZrJ9wU48
title: "Self-Healing PyTorch Training Through Live GPU Migration - Pavneet Ahluwalia & Gavin Cohen"
slug: self-healing-pytorch-training-through-live-gpu-migration
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Pavneet Ahluwalia", "Gavin Cohen"]
channel: "PyTorch Foundation"
duration_min: 31
published_at: 2026-11-12T15:43:26Z
video_id: FxfZrJ9wU48
url: https://www.youtube.com/watch?v=FxfZrJ9wU48
youtube_url: https://www.youtube.com/watch?v=FxfZrJ9wU48
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Self-Healing PyTorch Training Through Live GPU Migration - Pavneet Ahluwalia & Gavin Cohen

**Pavneet Ahluwalia, Gavin Cohen**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=FxfZrJ9wU48) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Self-Healing PyTorch Training Through Live GPU Migration - Pavneet Ahluwalia, Together AI & Gavin Cohen, Clockwork Systems

Anyone running large training jobs knows the 3am page: one link flap, GPU fault, or node failure, and the entire job is down. The cause is structural — every training step ends in a collective that needs all ranks. One dead or hung rank stalls the rest until the NCCL watchdog fires, and since a communicator cannot be rebuilt around a missing peer, the whole job aborts.
The standard recovery mechanism, checkpoint and restart, carries a heavy penalty: reprovisioning nodes, restarting the job, restoring the latest checkpoint, and recomputing every step since. A single failure typically burns 45–90 minutes of wall-clock time across every GPU in the job.
Together AI and Clockwork Systems will present the TorchPass powered training failover system, which keeps training jobs running through infrastructure failures. TorchPass reroutes traffic around degraded or failed links and, when a GPU, its memory, or another component fails, live-migrates the affected rank's device and communicator state to a spare resource — resuming from the same step with just a brief pause.
We'll walk through the architecture behind TorchPass, the end to end system from monitoring, health checks to failover and then demonstrate a live multi-node training job making continuous forward progress through injected link flaps and GPU failures. You'll leave with a clear model of when live migration beats checkpoint-restart, and a way to quantify recovered goodput and its dollar value for your own cluster using the ClusterMAX TCO Calculator.

******************
_In order to facilitate networking and business relationships at the event, you may choose to visit a third party’s booth or access sponsored content. You are never required to visit third party booths or to access sponsored content. When visiting a booth or participating in sponsored activities, the third party will receive some of your registration data. This data includes your first name, last name, title, company, address, email, standard demographics questions (i.e. job function, industry), and details about the sponsored content or resources you interacted with. If you choose to interact with a booth or access sponsored content, you are explicitly consenting to receipt and use of such data by the third-party recipients, which will be subject to their own privacy policies._
"
