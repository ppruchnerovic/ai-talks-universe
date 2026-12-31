---
id: bGJ5NSg1Z5A
title: "Dockerfiles Made Software Reproducible. What Makes an Agent Reproducible? - Per Krogslund"
slug: dockerfiles-made-software-reproducible-what-makes-an-agent
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Per Krogslund"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 30
published_at: 2026-12-02T20:40:12Z
video_id: bGJ5NSg1Z5A
url: https://www.youtube.com/watch?v=bGJ5NSg1Z5A
youtube_url: https://www.youtube.com/watch?v=bGJ5NSg1Z5A
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Dockerfiles Made Software Reproducible. What Makes an Agent Reproducible? - Per Krogslund

**Per Krogslund**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=bGJ5NSg1Z5A) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Dockerfiles Made Software Reproducible. What Makes an Agent Reproducible? - Per Krogslund, Docker Inc

Ten years ago, the OCI gave the industry one image format, so an image built on one machine runs on any other. Agents break that promise. An agent installs packages, calls APIs, and uses credentials to finish a task. Each time it needs more access, someone opens a firewall rule or pastes in a token. Months later, nobody can say what the agent is allowed to do, and a teammate cannot rebuild the setup.

Locking an agent in a box is only half the answer. An agent that can reach nothing is useless, so the real work is saying exactly what it may reach: this API but not deletes, this credential only for this host. That takes a policy language expressive enough for how people actually use agents. It also takes a runtime that is separate from the agent, so the rules are enforced by something the agent cannot rewrite or talk its way past.

This session shows one approach. A Kit is an ordinary OCI image that carries an agent, its tools, and a typed list of the permissions it asks for. A runtime reads that list and decides what to grant. In a live demo, a change in permissions appears as a diff a reviewer can reject, and a request the policy denies is blocked outside the agent. The Kit spec is open source under Apache 2.0, and Docker has committed to bringing it to the CNCF.

The session ends on the open questions. How expressive should the policy language be? What should a runtime be required to enforce? How do you test that it does? Attendees leave knowing how to try Kits and where to shape the spec.
