---
id: SOHMJvICVWo
title: "Training One Policy Across Many Agent Harnesses | Tianqi Liu, Jackie Yuan | SGLang Summit 2026"
slug: training-one-policy-across-many-agent-harnesses-tianqi-liu
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Tianqi Liu"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-08T00:41:13Z
video_id: SOHMJvICVWo
url: https://www.youtube.com/watch?v=SOHMJvICVWo
youtube_url: https://www.youtube.com/watch?v=SOHMJvICVWo
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Training One Policy Across Many Agent Harnesses | Tianqi Liu, Jackie Yuan | SGLang Summit 2026

**Tianqi Liu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=SOHMJvICVWo) · [Conference site](https://www.lmsys.org/)

## Description

Tianqi Liu and Jackie Yuan explain how Hark trains one policy across different coding-agent harnesses. They follow a Harbor trial through Miles and SGLang, then show how they keep rollout tokens, training probabilities and rewards consistent when the harness changes.

Full agenda title: Training One Policy Across Many Agent Harnesses: Agentic RL Post-Training with SGLang, Miles and Harbor

Chapters
00:00 One policy for many agent harnesses
00:36 From math problems to interactive tasks
03:14 What happens in a Harbor trial
04:58 Connecting Harbor, Miles and SGLang
06:02 Inside the session server
07:06 Keeping token probabilities stable
08:48 Quantization-aware training and replay
11:34 Protecting the reward signal

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,150 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=SOHMJvICVWo&t=7s)** Uh, hello everyone. I'm Jackie. I'm I'm currently MTS at the park. And then let me just quickly start our our work. Yeah. So first uh we'll share high level uh design of our on whole orchestration between SG LAN Miles and Harbor. And then on and then my my colleague Andy will introduce some niches inside. Yeah. So um so nowadays the um RL environments has been changed very frequently. And then we find a very very hard issue about managing them. So like first like in the past we have the math and reasoning which is pretty easy. Like you

**[0:56](https://www.youtube.com/watch?v=SOHMJvICVWo&t=56s)** can have like verifiable reward with a function call and then and then do RL inside. Then afterwards like as the time goes by this coding agent so with coding agent you need to like solving a sweep bench style problem inside RL. And then it will be like some challenging like hooking it up. And then later on like nowadays we have like an entire agent to do RL with. Like you have a dynamic environments to interact with with the policy. And then we just design like we have the problem like to manage them during the RL training. And then we we we find out there's a solution for this with Miles with Miles and the Harbor. So first we want to introduce

**[1:49](https://www.youtube.com/watch?v=SOHMJvICVWo&t=109s)** where where our harness meets the RL stack. So as you may see on the left there are like harness plus environment combination. So the harness the harness can be like CLI coding agents, the browsing the browsing agent, and then core agents, which is computer using agents, and then two calling agents. They are interacting with like very very different environment. In in in CLI agents it's just interacting with like bash tool, and then in the browsing agents is like lab website, and then in core agents just like real VM. And then in two call like just the two call or maybe like MCP server. And then overall they just see a OpenAI like

**[2:37](https://www.youtube.com/watch?v=SOHMJvICVWo&t=157s)** endpoint during the training, and then on the back end there will be a middleware like to record all the trajectories in token space and then send them to a trainer. And then doing this is overall designed but we find when as we scale up the environment we find it's really really hard to manage the entire stack. Like maybe if we add one one environment, how do we like ensure everything is correct and also ensure the trajectory they are standardized. So we find there there's a lot of problem there, and also during the research on the problem cannot be standardized. And then we find there's a open source open source framework called Harbor. If you not familiar with Harbor, Harbor has official implementation of Terminal

**[3:26](https://www.youtube.com/watch?v=SOHMJvICVWo&t=206s)** Bench. And then the Harbor actually defines really good abstraction or interface for you to design around the environment. It has a task. The task can be a prompt that user has that has a agent. The agent can be like call code, can be bash tool, can be any coding agent. And also it has harness. Harness is something like agent can have like different different setup in the world, different setup in the CLI, and also environment some artifact that's actually live in the environment. And then also it has a good very a very good abstraction to define the verifier. And then everything will be standardized as reward and trajectories in the ATIF format so that we can audit the audit all the trajectories.

**[4:15](https://www.youtube.com/watch?v=SOHMJvICVWo&t=255s)** And then how do we like do RL on top of Harbor? That would be also something very interesting. So like on doing like doing Harbor we can like define anything like easily like I can define coding agents with terminal bench style and also with different harness with Harbor with like terminals through Pi Pi code and open code. And also for some like browsing agents or computer using agents like car can Codex and cloud code we can we can also plug them in and having a good Also like for the similar world like Tau 3 or like 2000 style it also can be standardized or plug in with Harbor. So how do how does Harbor fit into the RL? That's how we overall design. We

**[5:04](https://www.youtube.com/watch?v=SOHMJvICVWo&t=304s)** utilize the entire MILES ecosystem to orchestrate everything. So MILES has a really good ray style management, resource management, also has a session session server. I will go go deep with session server later. Basically it has a episode layer which like record what's happening in Harbor in token space. And then with the token space we send them into the trainer and then do the do the training. And then H LAN is just will be a server for hosting the policy model. And then MILES has a really good performance tunes on the like synchronized synchronized between trainer and sampler. And then also has different implementation like Nico like Nico weight sync or P2P weight sync to like

**[5:53](https://www.youtube.com/watch?v=SOHMJvICVWo&t=353s)** having when you scale up the model weight sync can be minimized. And then on how do we like do the session server? So session server is actually really tricky in this terms. Like with different harness, they may have different chat format. So like Codex has responses API and then Anthropic has the Anthropic API. Also other agents may have like chat completion API. So Miles has a session server that's like help you to while or standardize everything with chat completion API so that everything can be communicated in token space. And then also has a tree token tree which like in every time you see the delta between the previous turn and see

**[6:41](https://www.youtube.com/watch?v=SOHMJvICVWo&t=401s)** if it's a cache sheet and then record the new ID. In this in this sense the compaction or anything around compaction can be detected during training. And then my colleague Andy will introduce the the on stable training. >> Thank you Jackie and hi everyone. My name is Tensi and I will talk about how do we do the training more stably. So let's talk about stability starting from the tokens that we train on. So because we are doing fully async RL and these tokens almost never come from the policy that we are training on. So one long rollout can spend 10 or even 20 plus policy versions and even with the

**[7:29](https://www.youtube.com/watch?v=SOHMJvICVWo&t=449s)** same weights as you like in Megatron compute slightly differently. So we have probably a lot of tokens with very different log probabilities and that leads to a lot of instability. There's some workaround where we can use exact same deterministic kernels but usually we saw some engine throughput degradation and training speed. So we stabilize training with multiple fixes. First one is TIS. So it's truncated important sampling where we basically weigh weigh each token's loss by the trainer's probability over the sampler's probability and then we clip it to plus or minus epsilon. And this like a single mismatch token doesn't dominate an update. And we found it to be actually pretty pretty stable and we found the detached one which is simple

**[8:17](https://www.youtube.com/watch?v=SOHMJvICVWo&t=497s)** style to be better than the traditional TIS. And the second part is score centering. So on policy wise the score of a sample token has an average of zero, but off policy wise it doesn't that introduces like a drift or a bias towards from the trainer towards the sampler each step. So we found it that using top 108 log props with score centering in TIS we can actually train very long horizon like task for like stably for hundreds of plus steps. Next topic I will talk about is speed versus quality. So in agent RL most of the time is actually dominated by rollouts. So faster serving matters a lot. But the way to improve serving is to use like MTP or

**[9:05](https://www.youtube.com/watch?v=SOHMJvICVWo&t=545s)** spectral decoding. And another way is actually to use low precision. Nowadays like larger MOVs usually have 90 90 plus percent of the weight is the expert layers. And we found low precision to actually boost the inference speed by log. But the problem is like if we just use MVFE4 or MSFE4 for the sampler we get a very large log prop disagreement from the trainer perspective. So our solution is actually to use quantization aware training. So the trainer basically keeps the BF16 master weights and fate quantizes it into MVFE4. So that makes mixture that the loss and the gradient we we actually train on is similar as what the model will be served. And we serve we basically wasting the four bit weights to the astronaut server and then use W4 A16. Now basically the model we train on is

**[9:53](https://www.youtube.com/watch?v=SOHMJvICVWo&t=593s)** almost identical as the one we serve. So in the internal MOEs that we trained this is basically one of the largest gain we saw for the throughput perspective. We see about almost three times more throughput per node and we still learn the the still as fast. Um. So, another thing we want to talk about is um a thing that we have designed, which is called replay forcing. So, when we do um when we do like large MOE rollouts, uh a lot a big problem is the train inference mismatch. And uh Xiaomi team has uh developed something called R3, so rollout routing replay, which basically records each token's uh each token's expert discrete choice and then replay them uh in the trainer. But the problem with agent rollout is that uh each rollout has many segments and each of them are sampled by a very

**[10:42](https://www.youtube.com/watch?v=SOHMJvICVWo&t=642s)** different policy version. So, after a weight sync um flushes the cache, next turn will re-refill its history under the new weights. And previously, we basically reselect each expert um even though it has already been recorded. Um so, the way we do it is actually we record um the exact uh expert and some uh indexer selections under the previous policy and then replay those even in the rollout side. And this actually is uh very helpful. So, our our in our internal RL uh we found that with NVP 4 QAT plus this uh replay forcing, we are able to actually lower the log props gap to about 31% as well as we can uh drop the TIS clipping about like 58%. Um and it's basically like a no speed cost, just a little bit of mem uh extra

**[11:32](https://www.youtube.com/watch?v=SOHMJvICVWo&t=692s)** memory per per turn. Um and the last piece I will talk about is actually uh about the training reward and environment itself. Um so, under our pressure, a policy usually will find some shortcut to get the reward. And we have uh about four layers to guard it. First thing is isolation. So, each uh each rollout or each trial will get its own sandbox and sometimes multiple sandboxes. And we use Harbor to define per task DAG to decide what goes in and when. For example, task artifacts uh the tasks artifacts and hidden info are uploaded only when uh like during the verifier stage, so the agent never sees them. And the other thing is egress proxy. So sometimes actually need the internet. So a lot of solution where people just say we just turn off

**[12:19](https://www.youtube.com/watch?v=SOHMJvICVWo&t=739s)** the internet for the sandbox entirely doesn't work all the time. So we actually go through a proxy for every agent traffic that try to go out the sandbox, preventing it to do something like searching or cloning repo, downloading data sets or even asking some LLM to help. And we also have a agentic judge. So the judge not only score the result but also look at the trajectory and flags malformed behavior. And finally we do auditing. So sample tasks and trajectories are also reviewed offline by researchers and LLM agents. And what we find will go up go back into the task and verifiers for the next batch. Yeah, so three takeaways. I think first one is actually for agent IO make the trial the unit and let the environment framework on the episode. Second part is record tokens at the

**[13:07](https://www.youtube.com/watch?v=SOHMJvICVWo&t=787s)** serving endpoint, use T TO and never re tokenize a black box harness. And third thing is to keep training stable and fast. Use you know correct our policy with TIS and score centering. Try to use low precision QAT if you if you can. And then also try to use like replay forcing. And yeah these these don't solve everything. We also have like some other techniques like changing the data buffer and sampler. We will skip it due to the time constraint. Yeah, thanks so much for attending and happy happy to chat more offline. Yeah, thank you. [applause]
