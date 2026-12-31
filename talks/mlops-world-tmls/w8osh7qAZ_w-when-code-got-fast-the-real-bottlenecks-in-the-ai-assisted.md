---
id: w8osh7qAZ_w
title: "When code got fast: the real bottlenecks in the AI-assisted SDLC"
slug: when-code-got-fast-the-real-bottlenecks-in-the-ai-assisted
conference: mlops-world-tmls
conference_name: "MLOps World / Toronto Machine Learning Summit"
category: "Practitioner AI conferences"
edition: "MLOps World / TMLS"
year: 2026
speakers: []
channel: "Toronto Machine Learning Society (TMLS)"
duration_min: 30
published_at: 2026-12-28T18:15:26Z
video_id: w8osh7qAZ_w
url: https://www.youtube.com/watch?v=w8osh7qAZ_w
youtube_url: https://www.youtube.com/watch?v=w8osh7qAZ_w
tags: ["machine learning", "artificial intelligence", "data science", "machine learning simplified", "automated machine learning", "developers", "Automated ML", "ml", "machine learning operations", "mlops", "education"]
topics: ["AI in the SDLC & engineering orgs", "Agents & orchestration", "Coding assistants & agents", "Enterprise adoption & strategy", "Evals, observability & reliability", "Governance, ethics & regulation", "RAG, retrieval & knowledge", "Security, safety & red teaming"]
transcript: true
---

# When code got fast: the real bottlenecks in the AI-assisted SDLC

**Speaker not identified**

`MLOps World / Toronto Machine Learning Summit` · `MLOps World / TMLS` · `2026` · `30 min`

`#machine learning` `#artificial intelligence` `#data science` `#machine learning simplified` `#automated machine learning` `#developers` `#Automated ML` `#ml` `#machine learning operations` `#mlops` `#education`

[Watch the recording](https://www.youtube.com/watch?v=w8osh7qAZ_w) · [Conference site](https://mlopsworld.com/)

## Description

Naresh Kumar Batthula, Principal AI Engineer , Draftkings

About the Speaker:
Principal Developer Advocate on DraftKings’ AI Platform. I bridge engineering and leadership by translating AI strategy into platform capabilities engineers actually adopt, while carrying the developer voice back into the roadmap.
After 15+ years leading engineering at global scale, I made a deliberate move from running engineering orgs to going deep on the AI platform problem because that is where the leverage is right now. My focus is making AI a dependable, governed part of how teams build software, not a pile of demos.
What I focus on:
• Agentic development and AI-DLC: I created the AI-Driven Development Life Cycle, a multi-agent framework spanning inception, construction, and quality gates, with an L0–L4 maturity model that gives teams a clear path from experimentation to fluency.
• Productionizing AI agents:  Helping take internal agents from prototype to production with the guardrails, boundaries, and hardening needed to run them safely, including DraftCode for AI code review, autonomous PR remediation, and skill-based auto-approval, and HelpAI for agentic troubleshooting.
• Evaluation and trust : Building LLM evaluation frameworks for Code review tooling, RAG based knowledge systems, covering retrieval quality, grounding, and faithfulness through LLM-as-judge workflows, CI release gates, and production observability, so quality and access-control regressions are caught before they reach users. My north star: reward evidence, not confidence.
• Platform and roadmap influence:  Helping shape the AI Platform’s technical direction across multi-LLM access, MCP-based tooling, enterprise knowledge management, governance, RBAC, and cost-control standards.
• Adoption and enablement:  Building the community support, documentation, and developer experience that turn platform capability into real, measured adoption — the part of DevRel that actually moves the needle.
I collaborate with LLM vendors including Google, OpenAI, and Anthropic, and evaluate platforms across Gemini Enterprise, OpenAI, and AWS Bedrock. My work spans the modern GenAI stack: LLM gateway, Agentic Identity, Governance, network boundaries, Remote agents, LLM Obs using Datadog and MlFlow, N8N, MCP's, Agentic Memory, A2A, and Agent development frameworks.
Before DraftKings, I led engineering for Walmart Global Tech’s next-generation cloud checkout platform across five international markets: the US, Canada, Japan, the UK, and Mexico.

Abstract:
AI has speed up code generation, but the rest of the software development lifecycle has not necessarily kept pace. At DraftKings, as we rolled out AI tooling across our engineering org, we saw pressure move to PR review, testing, integration, and release confidence.

This talk shares where those bottlenecks emerged and takes a closer look at DraftCode, our code review agent. Its first version took a diff and returned generic feedback. That wasn't useful enough. We then worked with the teams responsible for compliance, security, and platform standards to make their rules available to the agent at the global, tool, team, and service levels. I'll walk through one concrete example, a security rule that flags hardcoded secrets, show how DraftCode applies it, and how reviewers went from catching these issues by hand to having them flagged automatically.

We also tried to build a complete AI-assisted SDLC loop. That approach saw limited adoption because many teams already had tools in place. That experience changed where we put our platform effort: on problems individual engineering teams could not readily solve themselves.

## Transcript

*68 words · source: supa (en, exact timings)*

**[0:20](https://www.youtube.com/watch?v=w8osh7qAZ_w&t=20s)** here >> The biggest challenge

**[4:00](https://www.youtube.com/watch?v=w8osh7qAZ_w&t=240s)** >> So 1 >> account for benefit

**[8:02](https://www.youtube.com/watch?v=w8osh7qAZ_w&t=482s)** So you >> this >> So

**[12:12](https://www.youtube.com/watch?v=w8osh7qAZ_w&t=732s)** >> You can see the models >> So you can

**[16:16](https://www.youtube.com/watch?v=w8osh7qAZ_w&t=976s)** >> So this is This is

**[18:38](https://www.youtube.com/watch?v=w8osh7qAZ_w&t=1118s)** >> Okay. >> I can think it's

**[22:41](https://www.youtube.com/watch?v=w8osh7qAZ_w&t=1361s)** >> Yeah. Yeah. >> Okay, we have another question.

**[24:56](https://www.youtube.com/watch?v=w8osh7qAZ_w&t=1496s)** >> I'm curious if you can share >> Yeah.

**[26:28](https://www.youtube.com/watch?v=w8osh7qAZ_w&t=1588s)** >> Sometimes Sometimes Sometimes >> It's more than time.
