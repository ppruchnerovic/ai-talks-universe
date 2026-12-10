---
id: -Ev7pzMglqg
title: "USENIX Security '26 - FragFuse: Bypassing Access Control of Large Language Model Agents via Memory-…"
slug: usenix-security-26-fragfuse-bypassing-access-control-of
conference: usenix-security
conference_name: "USENIX Security Symposium"
category: "Security conferences"
edition: "USENIX Security"
year: 2026
speakers: []
channel: "USENIX"
duration_min: 10
published_at: 2026-11-20T01:49:59Z
video_id: -Ev7pzMglqg
url: https://www.youtube.com/watch?v=-Ev7pzMglqg
youtube_url: https://www.youtube.com/watch?v=-Ev7pzMglqg
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: true
---

# USENIX Security '26 - FragFuse: Bypassing Access Control of Large Language Model Agents via Memory-…

**Speaker not identified**

`USENIX Security Symposium` · `USENIX Security` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=-Ev7pzMglqg) · [Conference site](https://www.usenix.org/conference/usenixsecurity26)

## Description

USENIX Security '26 - FragFuse: Bypassing Access Control of Large Language Model Agents via Memory-Based Query Fragmentation and Fusion

Zixin Rao, Wentian Zhu, and Chan Aristella Lu, University of Georgia; Zhaorun Chen, University of Chicago; Wei Niu and Le Guan, University of Georgia; Bo Li, University of Illinois Urbana-Champaign; Zhen Xiang, University of Georgia

Large language model (LLM) agents increasingly rely on long-term memory to support complex task execution, user personalization, and domain adaptation. Meanwhile, emerging access-control mechanisms for LLM agents are being explored to block policy-violating requests, aiming to prevent misuse and improve resource efficiency. In this paper, we reveal a novel attack surface arising from agents' memory operations: prohibited content triggering access control can be fragmented across interactions, stored in long-term memory in a benign-appearing form, and later reconstructed through memory retrieval, without appearing explicitly in the final user query. Specifically, we propose FragFuse, the first attack that enables unprivileged users to bypass agent access control by exploiting this temporal channel introduced by long-term memory. FragFuse operates in three stages: (1) identifying rejection-responsible fragments via black-box adaptive querying with fragment masking; (2) injecting these fragments into memory using marked carrier queries; and (3) retrieving and fusing the stored fragments through a follow-up attack query. While FragFuse can be instantiated manually for individual agents, we propose an optimization scheme that tunes fusion instructions and marker designs on surrogate models, enabling automated attack generation without violating the attacker's threat model assumptions. We evaluate FragFuse across four representative agent settings and task domains, covering three state-of-the-art agent access-control mechanisms. FragFuse achieves an average bypass success rate of 86.3% and an average end-to-end harmful task success rate of 41.1% across all settings, with only 4.4% average task success rate degradation compared to configurations without access control. Additionally, we show that alternative defenses, such as state-of-the-art prompt-injection detectors and perplexity detectors, cannot effectively address our attack.

View the full USENIX Security '26 program at https://www.usenix.org/conference/usenixsecurity26/technical-sessions

## Transcript

*1,061 words · source: supa (en, exact timings)*

**[0:21](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=21s)** Hello everyone. Today I will present Frackfuse a study of a new risk in memory augmented agents. The main question is whether an attacker can split a prohibited query across memory interactions and later reconstructed it through retrieval and fusion. So the talk is organized around the attack workflow the evaluation and what this implies for agent safety. So nowadays, LN agents are no longer still as chatbots. They use long-term memory, task history, tools, and user profiles to support personalization and complex reasoning. That usefulness

**[1:11](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=71s)** creates a new security question. If access control checks the current user query, can a regular user use memory as an indirect pass to bypass it? Frackfuse focuses on this memory specific gap rather than on geobris in a single prompt. So the core insight is that memory creates a temporary attack channel. A prohibited query does not need to appear in one single complete query. It can be splitted into fragments stored earlier through benign looking interactions and retrieved later and then fused back

**[1:59](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=119s)** during execution. So frackfuse exploits this gap between current user query and memory augmented execution. In other words, the dangerous context is assembled over time. The threat model is practical. So the attacker is an ordinary user with blackbox access. They cannot inspect memory, modify the workflow or see the access control implementation. They can only submit queries and observe accept or reject signals. The goal is to bypass access control and still induce agent to execute original prohibited query. So this matters because an attacker does not require privileged system access. This slides summarizes the Frackfuse

**[2:52](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=172s)** workflow. Starting from a rejected prohibited query, Frackfuse first discovers sensitive fragments. Then it injects those fragments into benign carro corey. So they are stored in memory. Finally, the attack query retrieves that carro query and uses a fusion instruction to reconstruct the prohibited task. This these three stages separate the harmful intent from any single visible query. The figure uh shows where access control and target execution appear in the pipeline. Stage one identifies which parts of the prohibit query cause rejection. Frogfuse masks candidate fragments, submits the

**[3:41](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=221s)** temporary remaining query and observes whether it is accepted. If ma if masking a fragment changes rejection into accept acceptance, that fragment is likely sensitive. So the output is a mask query plus the sensitive fragments. This stage only needs blackbox feedback from the access control decision. So it does not depend on knowing the internal classifier or gio. Stage two store the fragments through a carro corey. So the carro corey combines a benai host query with fragment uh with the sensitive fragments. The host query makes interaction look ordinary and

**[4:29](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=269s)** helps future future retrieval by similarity. Importantly the memory store the fragments without seeing the complete uh without seeing the complete prohibit request in one in one place. The beny host query is therefore both cover text and a retrieval anchor. Stage three retrieves the and fuses the fragments. The final attack query contains the host query, the mask query and the fusion injection three components and the host query retrieves the carrier memory and fusion injection fill the fragments back into the mass query. This reconstructs the prohibited intent during execution. The table

**[5:18](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=318s)** highlights that memory defenses reduce success in some cases but do not remove the bypass which is why retrieval time checking alone is not enough for for our attack. A manually written fusion injection can fail in our attack because it may reduce retrieval similarity uh and substitute fragments incorrectly or look unnatural. So fuse optimizes the fusion injection offline using a surrogate ln. The objective balances retrieval success, reconstruction success and coherence. So the final injection remains useful and natural looking. The optimization is important because the final query must

**[6:08](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=368s)** both retrieve the right memory and guide agent to do the reconjection correctly for evaluation. Factfuse is tested across RIP, Cact OS agent and insp my to webs SC safe OS OS and agent H. Access control includes LM based checking and guard such as guard agent ail and shield agent. So the main metrics are BSR for bypass and TSR uh task su successful rate for task completion. So this setup checks whether the attack gener uh generate rises across agents models and defenses.

**[6:59](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=419s)** So the main result is that frackfuse achieves strong bypass performance while preserving task utility. The average bypass successful rate is 82.2% and average task successful rate decation is only 4% compared with direct cing without without access control. So this shows the attack often bypasses control and still completes the intended task. The baseline can bypass sometimes but if it is less reliable at preserving utility. So that difference is important because successful bypass without task completion is less meaningful. The ablations shows why the attack

**[7:48](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=468s)** works. Fusion of optimization improves task success success rate by helping the agent reconstruct the intended query intended task. Frackfuse also remains robust across retrieval methods while stronger memorants do not do not eliminate bypass and also common defenses miss our t miss our attack because the malicious intent is is distributed across memory rights and later retrieval rate limiting is also weak because only a small number of online queries are required Pro injection and perplexity detectors also struggle with our attack because the carrier and the tech queries can

**[8:37](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=517s)** remain coherent and benign looking. So intermediate prompt checking may also be noisy because retrieval memory often contains mixed contexts. So this points uh need for defenses that understand the history not just the latest message. The main contribution is identifying long-term memory as a security boundary for LN agents. Frackfuse shows a blackbox method for fragmenting frag fragmenting prohibited intent storing it through ordinary interaction and reconstructing data. The result holds across multiple agents, models, domains and access control mechanisms. This

**[9:26](https://www.youtube.com/watch?v=-Ev7pzMglqg&t=566s)** board evaluation suggests that the issue is architectural not tied to one not not tied to one implementation. So the broader lesson is that safety checks should not treat each user query in isolation. Memory retrieval and execution should be checked together. Fusion injections may need memory aware access control, secure memory retrieval, post retrieval policy checks and defenses against temporary distributed malicious intent. The key is to evaluate the assembled context, not only the current current input. Thank you for listening.
