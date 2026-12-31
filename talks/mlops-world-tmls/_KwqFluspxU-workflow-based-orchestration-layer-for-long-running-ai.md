---
id: _KwqFluspxU
title: "Workflow-Based Orchestration Layer for Long-Running AI Agent Sessions"
slug: workflow-based-orchestration-layer-for-long-running-ai
conference: mlops-world-tmls
conference_name: "MLOps World / Toronto Machine Learning Summit"
category: "Practitioner AI conferences"
edition: "MLOps World / TMLS"
year: 2026
speakers: []
channel: "Toronto Machine Learning Society (TMLS)"
duration_min: 25
published_at: 2026-12-28T18:10:34Z
video_id: _KwqFluspxU
url: https://www.youtube.com/watch?v=_KwqFluspxU
youtube_url: https://www.youtube.com/watch?v=_KwqFluspxU
tags: ["machine learning", "artificial intelligence", "data science", "machine learning simplified", "automated machine learning", "developers", "Automated ML", "ml", "machine learning operations", "mlops", "education"]
topics: ["Agents & orchestration", "Classic ML & data science", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Workflow-Based Orchestration Layer for Long-Running AI Agent Sessions

**Speaker not identified**

`MLOps World / Toronto Machine Learning Summit` · `MLOps World / TMLS` · `2026` · `25 min`

`#machine learning` `#artificial intelligence` `#data science` `#machine learning simplified` `#automated machine learning` `#developers` `#Automated ML` `#ml` `#machine learning operations` `#mlops` `#education`

[Watch the recording](https://www.youtube.com/watch?v=_KwqFluspxU) · [Conference site](https://mlopsworld.com/)

## Description

Ankit Goyal, Principal Staff Software Engineer, LinkedIn
Jaideep Ray, Senior Staff Software Engineer, LinkedIn

About the Speaker:
Ankit Goyal is a Principal Staff Engineer at LinkedIn, where he serves as the technical lead for Machine Learning Infrastructure and lead architect for the company’s AI Training Platform. With over a decade of experience in high-scale systems, Ankit specializes in GPU efficiency, Kubernetes-native orchestration, and the development of secure, autonomous agentic frameworks.

Jaideep Ray is a Senior Staff Engineer at LinkedIn and tech lead for its AI training stack. His focus areas are large-scale model training for generative recommenders and small language models, incremental training for ranking systems, and agent loops that generate, migrate and optimize production ML models. Previously, he led ML training at Coupang and worked on search ranking, AutoML and post-training at Meta.

Abstract:
To support complex autonomous tasks like model optimization and software engineering, we redesigned our AI infrastructure by shifting from stateless, request-response paradigms toward a model of managed, long-running execution. Structurally, this involved moving away from ad-hoc scripts toward a unified agentic harness where every session is treated as a durable, managed workflow. We implemented a decoupled sidecar architecture that effectively insulates core infrastructure from the unpredictable execution paths of autonomous agents, ensuring that identity, security, and network egress are managed through a hardened proxy rather than the agent itself

Attendees will walk away knowing how to architect a secure execution harness for autonomous agents, implement asynchronous human intervention models, and manage the lifecycle of persistent agentic sessions in high-scale production environments.

## Transcript

*1,403 words · source: supa (en, exact timings)*

**[0:13](https://www.youtube.com/watch?v=_KwqFluspxU&t=13s)** We need to focus on the And we

**[2:11](https://www.youtube.com/watch?v=_KwqFluspxU&t=131s)** >> So now you walk you through like what are typical agent workflows. Before I go into agents

**[3:57](https://www.youtube.com/watch?v=_KwqFluspxU&t=237s)** And workshop defines how these tasks >> If you look at the the >> the

**[5:25](https://www.youtube.com/watch?v=_KwqFluspxU&t=325s)** spk So by default

**[6:43](https://www.youtube.com/watch?v=_KwqFluspxU&t=403s)** So all the access must go through our So all the access needs to go through And the agent And

**[8:22](https://www.youtube.com/watch?v=_KwqFluspxU&t=502s)** >> Now, For example, The real question is really

**[9:44](https://www.youtube.com/watch?v=_KwqFluspxU&t=584s)** Or you could run the You need to run the Far pool is a >> It maintain the cooler one part. part that can scale down and scale up depending on the demand of agents. When an agent needs to execute something, it can launch that job in seconds.

**[10:32](https://www.youtube.com/watch?v=_KwqFluspxU&t=632s)** And it also allows the agent to reuse the pods. So if an agent is available in next 10 seconds, the agent doesn't need to reboot, it need to leave that particular pod. Now, what pods are good? But there is another limitation, it uses a lot of time you don't have this capacity to run two jobs. So when an agent shut hands, you have two options. You can either keep the pod alive for the same agent or the agent to keep on each other. This is good for the agent but you are wasting the capacity because all this time which we are charged. Or you can terminate the pod. This is again good for the utilization but you

**[11:19](https://www.youtube.com/watch?v=_KwqFluspxU&t=679s)** are paying for the pod is going to come back from the same problem that we started with. And that was solved by creating a standby pods. We need a small and standby to create full scheduling slots on the GPU. And all of these four standby pods only one pod at any point of time can run the job. Now let's say your agent is running job on first pod, rest of the three pods are just sitting there running but they are not getting executed. And once this job finishes, the next standby will immediately ready to execute. We intentionally reduce the gap between such security jobs on standby. And with this we call this zero gap. And with this we are able to reduce the

**[12:08](https://www.youtube.com/watch?v=_KwqFluspxU&t=728s)** median startup time from 51 seconds to 11 seconds. Which means that we don't waste GPU time in between. the jobs. Thank you.

**[14:13](https://www.youtube.com/watch?v=_KwqFluspxU&t=853s)** >> you've been multiple times. And that's why agent. The second part is, and it essentially... So we've changed this again and again. We've decided to take the verification

**[15:10](https://www.youtube.com/watch?v=_KwqFluspxU&t=910s)** out of the As the... And you can also have the...

**[16:16](https://www.youtube.com/watch?v=_KwqFluspxU&t=976s)** So for us, an agent is a... And this helps us to have sessions where there is a disproportionate amount of time spent in reasoning, generation, simple tasks, and then when it requires the GPUs, it gets it from the pool. So taking all this suggestions and design patterns into all of our engineering agent, presently first, it is auto approach. This So this is an agent loop which takes your previous code and and it wants to see to generate a PyTorch model and then it will verify with 50 plus checks in different dimensions. The first one is training is

**[17:04](https://www.youtube.com/watch?v=_KwqFluspxU&t=1024s)** the model training with stable gradients. The second part is like API components, is it using the right APIs that our platform provides and the right way. And then it tells us whether the output shape and the output rates is as expected. And then how the agent evaluated this generated model against the baseline on a small subset of data to see whether it matches the performance. Once this is done, at this uh we score, we give a weighted score and tell we can make it more get some help so we keep on iterating with parallel reasoning as the feedback. And typically we see see the code metrics which the generation improves and then it goes to the review queue of the engineer where uh the

**[17:52](https://www.youtube.com/watch?v=_KwqFluspxU&t=1072s)** engineer reviews it for the general code quality and then it can get all the GPUs that it needs to do the full scale training will begin. The next example is auto research where we have multiple agents coordinating in an agent loop to actually optimize a model on a particular problem. So the input here is a research stack or what the engineer wants to achieve. The engineer provides the executable code plan, the metrics, the target metrics, and the research directions that the engineer can start good and plausible for this particular. And we have market agents. The first one being the research who goes and like scans the archives and to see how this model can be improved,

**[18:42](https://www.youtube.com/watch?v=_KwqFluspxU&t=1122s)** keeping the directions as the context. And then it goes with the planner where the planner provides an executable plan which can then be run and which we use and so on and so forth. The key idea here is that here the orchestrator is what keeps this thing running and it verifies at the end whether there was an actual improvement or not. So when the agents say that we are done, it is just a proposal and the orchestrator gets to decide how to score that and how to keep it. So when we come to like the proofs which in the point, so we have S&B farmers and LinkedIn scale. So the model parts we have run over 500 times in the last six

**[19:30](https://www.youtube.com/watch?v=_KwqFluspxU&t=1170s)** months in the model migration. And we see a very high success rate of around 90% where the 15 iterations it can generate a trainable model which matches the offline metrics of the baseline. Somewhere we have run our research over 150 times on projects and models with guidelines on how it can improve the specific model. And we see almost 20% times it can improve the model deployed in products in production. And the interesting part is my other research has done 50 experiments in each session to get the best model performance.

**[20:22](https://www.youtube.com/watch?v=_KwqFluspxU&t=1222s)** So So do we go next? What we saw is that our agents are able to reach their outcome, but every time we run them, they start at zero. They have to relearn all the things in the session itself. So we decided to build this memory system which is powered by our knowledge graphs, which have both external and internal knowledge. And the key idea here is that we have knowledge graphs which are scoped for specific tasks. So typically our agents face two kinds of problems. One is the friction in the harness itself, right? It is taking a view or trying to understand. And the second is on its reasoning and generation capabilities.

**[21:11](https://www.youtube.com/watch?v=_KwqFluspxU&t=1271s)** So we can independently improve these knowledge graphs and then feed it back into the memory for the agent harness and the coding agents to improve upon. And then it became obvious that some of these agents can actually share their knowledge with each other and it simply means sharing their knowledge bases and getting similar agents to choose the lessons. For example, a prompt optimization agent is absolutely very useful for a general model quality optimization as well, because who doesn't like faster training? So the key idea here is that complex components, it is very useful for improving your agents over time. Now, the next part, so where we are taking

**[22:00](https://www.youtube.com/watch?v=_KwqFluspxU&t=1320s)** it, we are working on three key areas. The first part is replacing the same like where open source models can take us in some of the parts of these agents. And we want to be more efficient in terms of like token usage and costs. And we see good progress there with the latest open source models. The second part is we want to keep compounding the knowledge that we have, internal and external. >> specifically So the question is like how do we

**[23:23](https://www.youtube.com/watch?v=_KwqFluspxU&t=1403s)** determine the when a model optimization agency starts? So we typically have like stopping criteria, let's say on the model that we will only accept improvements over let's say 1.5% for a particular model. This is very domain specific provided by the The second part is we also have a constraint on GPU budget or the number of iterations that we can show. So generally like GPU budget So we we are using this >> internal

**[24:29](https://www.youtube.com/watch?v=_KwqFluspxU&t=1469s)** internal experiments looking how
