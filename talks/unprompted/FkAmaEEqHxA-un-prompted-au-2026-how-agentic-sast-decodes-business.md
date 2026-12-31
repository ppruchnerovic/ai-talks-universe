---
id: FkAmaEEqHxA
title: "[un]prompted.au 2026 - How Agentic SAST Decodes Business Context to Hunt Privilege Esc. - Sylvia Xu"
slug: un-prompted-au-2026-how-agentic-sast-decodes-business
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted.au 2026"
year: 2026
speakers: ["Sylvia Xu"]
channel: "Unprompted au"
duration_min: 18
published_at: 2026-10-20T03:31:20Z
video_id: FkAmaEEqHxA
url: https://www.youtube.com/watch?v=FkAmaEEqHxA
youtube_url: https://www.youtube.com/watch?v=FkAmaEEqHxA
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: false
---

# [un]prompted.au 2026 - How Agentic SAST Decodes Business Context to Hunt Privilege Esc. - Sylvia Xu

**Sylvia Xu**

`[un]prompted` · `[un]prompted.au 2026` · `2026` · `18 min`

[Watch the recording](https://www.youtube.com/watch?v=FkAmaEEqHxA) · [Conference site](https://unpromptedcon.org/)

## Description

Traditional Static Application Security Testing (SAST) is highly effective at identifying syntax-based vulnerabilities like SQL injection or Buffer Overflows, but completely blind to RBAC Privilege Escalation. These bugs do not violate language syntax; they violate application-specific business logic. A tool cannot detect them without deeply understanding the "business context": what roles exist, what permissions they imply, and how objects relate to their owners. This talk presents a paradigm shift in AppSec: Semantic-Grounding SAST. We introduce AuthMatrix, an agentic scanner we developed internally that extracts business context directly from source code to construct a dynamic "Knowledge Base." This knowledge base codifies complex roles, feature flags, and app specific user role boundry (e.g., ignore the difference between superadmin and admin). Guided by this context, LLM-based subagents execute semantic reasoning to hunt for authorization discrepancies with 89-94% precision. Attendees will learn how to build agentic pipelines that reconstruct business semantics, paving the way for automated logical vulnerability detection in massive, enterprise-scale web applications.
