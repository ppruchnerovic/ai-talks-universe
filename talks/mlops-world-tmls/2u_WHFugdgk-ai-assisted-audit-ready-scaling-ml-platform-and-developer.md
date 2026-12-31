---
id: 2u_WHFugdgk
title: "AI-Assisted, Audit-Ready: Scaling ML Platform and Developer Productivity at a Regulated Fintech"
slug: ai-assisted-audit-ready-scaling-ml-platform-and-developer
conference: mlops-world-tmls
conference_name: "MLOps World / Toronto Machine Learning Summit"
category: "Practitioner AI conferences"
edition: "MLOps World / TMLS"
year: 2026
speakers: []
channel: "Toronto Machine Learning Society (TMLS)"
duration_min: 31
published_at: 2026-12-28T18:08:09Z
video_id: 2u_WHFugdgk
url: https://www.youtube.com/watch?v=2u_WHFugdgk
youtube_url: https://www.youtube.com/watch?v=2u_WHFugdgk
tags: ["machine learning", "artificial intelligence", "data science", "machine learning simplified", "automated machine learning", "developers", "Automated ML", "ml", "machine learning operations", "mlops", "education"]
topics: ["AI in the SDLC & engineering orgs", "Agents & orchestration", "Classic ML & data science", "Data engineering & MLOps", "Evals, observability & reliability", "Governance, ethics & regulation", "Science, healthcare & applied ML"]
transcript: true
---

# AI-Assisted, Audit-Ready: Scaling ML Platform and Developer Productivity at a Regulated Fintech

**Speaker not identified**

`MLOps World / Toronto Machine Learning Summit` · `MLOps World / TMLS` · `2026` · `31 min`

`#machine learning` `#artificial intelligence` `#data science` `#machine learning simplified` `#automated machine learning` `#developers` `#Automated ML` `#ml` `#machine learning operations` `#mlops` `#education`

[Watch the recording](https://www.youtube.com/watch?v=2u_WHFugdgk) · [Conference site](https://mlopsworld.com/)

## Description

Manikandan Paramasivan, Principal Architect - Data, ML and AI, KOHO Financial
Ravika Nagpal, Staff Developer, KOHO Financial

About the Speaker:
Manikandan Paramasivan is a Principal Architect at KOHO for Data, ML and AI. With 20 years of extensive experience across various domains and roles, Mani is a seasoned Technology Leader and Cloud Architect with experience working in both big enterprises and dynamic fintech startups. His career has traversed roles as an application developer, solutions architect, data engineer, data architect, cloud architect,  machine learning and AI Specialist.

Ravika Nagpal is a Staff Developer at KOHO, building the platforms and guardrails that help teams deploy, monitor, and evaluate machine learning systems reliably in production. Her work sits at the intersection of MLOps, model monitoring, and AI governance, drawing on a background across machine learning, NLP, data engineering, and financial services technology. She's driven by a simple idea: responsible innovation needs practical guardrails, not just good intentions.

Abstract:
Building ML models is not the hard part for most teams anymore. Getting them from a data scientist's notebook to a governed, monitored, production system and keeping them there without a platform team standing between every developer and every deploy is. It gets harder inside a regulated fintech, where every model decision needs an audit trail, every alert needs a documented escalation path, and every ""quick fix"" has to survive a compliance review.

This talk walks through how our ML platform team at KOHO, a Canadian fintech, built a developer-first MLOps stack on AWS that treats governance as a byproduct of good engineering rather than a tax on top of it and how we're now layering AI-assisted workflows (Claude Code skills, agentic guardrails) on top to remove the remaining manual toil from model onboarding, monitoring triage, and incident response.

We'll cover the architecture, the AI-assisted developer tooling built on top of it, and what changed operationally as the company moved toward a full banking license, where ""move fast"" and ""pass the audit"" had to become the same sentence, not a trade-off.

Audience takeaway: a concrete pattern for developer productivity that survives regulatory scrutiny, plus where AI agents genuinely help

## Transcript

*1,856 words · source: supa (en, exact timings)*

**[0:20](https://www.youtube.com/watch?v=2u_WHFugdgk&t=20s)** So >> So, we have we have

**[4:10](https://www.youtube.com/watch?v=2u_WHFugdgk&t=250s)** >> marketing and data So all of this data So as you can see

**[6:03](https://www.youtube.com/watch?v=2u_WHFugdgk&t=363s)** >> after sitting all the day in this pipelines. And then we use BPD for making this data structure and reusable. And finally we have to make a back to the So we got the data that part. So we set up a

**[7:59](https://www.youtube.com/watch?v=2u_WHFugdgk&t=479s)** So now if you >> one side we want to move fast with the board models. So, on the other side we are So this is where

**[9:25](https://www.youtube.com/watch?v=2u_WHFugdgk&t=565s)** SageMaker Studio >> in that process we we we >> Okay.

**[13:43](https://www.youtube.com/watch?v=2u_WHFugdgk&t=823s)** >> So, when you talk about the infrastructure side of the things Yeah, I look at we were there and that is why >> who likes that working within an year and that's why we are just basically. Uh if you if you look at there there are some in talks up there but then we did some changes in that. It is that in mind how to changes conscious decisions that come.

**[14:31](https://www.youtube.com/watch?v=2u_WHFugdgk&t=871s)** Data comes into the computing and we have a score contract which is a feature that uh because I'm just quite the with the track and then the same notebook is used for the state maker. Now when we deploy the model, it step with the model. And the bottom right has a scoring. And when we want to And underneath all of this is a cloud which helps in crafting the spec, config and model target in this step. But it is still Now I'm moving on to the each bit of the

**[15:24](https://www.youtube.com/watch?v=2u_WHFugdgk&t=924s)** nine boxes that So first one is a very small uh So it is a feature we call it a feature. Most of the developers do want to get a whole sequence into their notebook, or they get onto the whole feature store from the... But we use the string on track, which is just a level file consisting of what feature a model uses, what is their type, which DVD mark it it talks from, and with which point and for which point of...

**[16:12](https://www.youtube.com/watch?v=2u_WHFugdgk&t=972s)** Now, training notebook is the same feature. >> So the classic problem of that oh it works in my notebook but not in production. That is no longer. So that is your train which is the decision that moves away from the development. So if you have written the code, it will work in both cases, notebook as well as production. So you define your features just once. Now the auditor comes and asks who which all models it was used in. What do you think before this how much time would it be taking? Will it be days, minutes? Or your answer would be let me ask around.

**[17:01](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1021s)** For us it was ask us ask me around but now it's just one second. The second thing we changed was keeping many more notebooks in So the problem with the Jupyter notebook is if I do change and sell them before, I have I have to go and rerun the cell and then search it. How many of data scientists out there have written this comments in your code in the Jupyter notebook? Right? And then you go back and after a few months someone asks you why you made this change? Here is the tracking. How did you train it? That is the question that I get asked.

**[17:50](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1070s)** So that is what that is the thing that I am So while you are running your reactive notebook, it takes care of it through the reactive cells like you change one cell, all the dependencies cell will be re-run. And then you put it in the GitHub, it will be a PR review simple Python code. Not like your Jupyter. >> The third thing that we added was model cards. I think a most of the time we ask users we have deployed the model, the model has shifted to production and

**[18:39](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1119s)** the auditor comes and ask, okay, now who approved this model? At what what was the decision that was taken? What were the limitations or considerations taken off for that decisions? Are you going to go back to your documents to find that thing or are you going to argue with your peers? Why did you make this changes? So this was a thoughtful process that we came up that you should be having a model card and that should go along with the code. So it is part of the Git and it is not and it is not part of some console form. So model registry as your paid history gives you who approved what and when. What were the fairness considerations? It has two parts. And we file with a

**[19:29](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1169s)** YAML contract as well. From the top you will have what model, what version, who approved, what were the and on the below it has a simple and defined which has fairness considerations inside. Now your model has shipped, but can you tell is your model really healthy? So when some model goes live, we usually don't look at the model for some time. We think that we did the training, we did the inference once, it should be good. But that should not be the case. We should be monitoring our inferences on daily basis. For some of the things it could be out if it is a

**[20:17](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1217s)** real time. Most of the models that go that we are currently using are batch. So what we have done is we have used the sequel transformer and we have put the sequel into the warehouse because warehouse is where all the executions are already. So we have a sequel template for that PSR, CSR and which runs directly inside the warehouse. And then on top of that, we have looked at the numbers that passed through the regulators or the software. So we have started with the tier damage of P1, P2 and P3. And to be honest, when we were running

**[21:05](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1265s)** it, we were putting it in that it's totally like when I was putting it and just thinking that we can run the whole monitoring our tier two back rather than putting it in warehouse. Like we found the classic. Now putting it in into the warehouse, we can run it in just two seconds. Let's talk about the index. In credit risk, it takes months to detect whether the customer has done anything. Now, if your model is running in production and you have labels which are waiting for the majority to happen, you are running blind for months without even noticing that there is an issue.

**[21:57](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1317s)** So we have considered a phase. On that view, we start with the drift, prediction drift, feature drift and schema drift. And definitely schema drift comes first. We run the schema drift first. If a column is missing, that means there's no point running the model further. Your data is not even there for the model to give you the right prediction. After one month, we have some proxy in that which are our early outcomes. So if your desired separation drops, that means your model is not working as expected. So you can take actions way before the deliverables match. And when the deliverables match, that is

**[22:45](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1365s)** like months later for us, maybe six months for a for a big project, or two months for a small project. Then you can have a full validation between AS fire score blockers which are the person started. The thing is in simple language, same concept. So now if you want to add more events into it, you just need a simple config file. Nothing changes in the pipeline logic. Now comes the AI part. So we have paid all of this, but do we really want developers to actually memorize all the configs, all the monitoring configs, all the SQL? Or can we utilize AI? And yes, we have done that. So

**[23:34](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1414s)** what we have started with is our simple rule is like if someone has a title or someone has to remember it properly or any kind of convention, that it has to be. Nobody that part of organization should be accountable for any So we have asked Claude to use the SQL that is written by the data scientist with AI expertise to create our pipeline configs, to create our monitoring paths, and to help us design the whole AI pipeline. And that is what Claude was talking about. So Claude Claude does do that job for us. Data scientists write the SQL. Claude scales, runs over it.

**[24:22](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1462s)** It converts the SQL into the whole pipeline, and then it generates a config file, which is again reviewed and that is where the human comes into picture. The thing that used to take days for one day to perhaps is done in minutes now. So what do you think like how agents should be? Should autonomy be provided or it should be something that should be governed by humans? For for us, I think agent autonomy should be own your clock. Think of it as a ladder. Currently we are at deterministic skills where fixed input

**[25:11](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1511s)** and outputs are there and human reviews every graph that the bot generates. In the future, the next step would be guided agent workflows, like agent assembles context. So if there's a P1 error, the agent should be assembling the context and providing providing it to the human to see whether the response should shine and teaches that to it. And later, autonomously the bounded autonomous actions start. But there are clearly red lines for that, that no agent should be approving our model changes. No agent should be triggering a redeploy. No agent should be writing the production, rewriting the whole production code without a PR. And every consequential consequential action has a meaning.

**[26:06](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1566s)** So these are some of the questions that we can answer now based on all the practice that we have. For example, if someone asks who approved what, we have the PR reviews for it. For explaining the transaction disorder, we have model card which is And all of this is not because we wanted something for the compliance, this is because we wanted our developers to be more efficient. So I believe governance comes automatically if we are making our own life skills. Three takeaways are mature blender suit tools and make your tools. Every new tool is new audit scope. Governance should be a byproduct of good engineering. The evidence falls out of the PR, the

**[26:53](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1613s)** config and the run scale of it. AI agents earn autonomy. Thank you. How would you identify

**[27:58](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1678s)** that the person is actually going to So consider it as a credit card. So if you have taken a loan or credit card today, then don't going to be safe that you are defaulting as per my model until I see in 44 three consecutive months. So that is the >> So if you

**[30:10](https://www.youtube.com/watch?v=2u_WHFugdgk&t=1810s)** So So >> So one thing
