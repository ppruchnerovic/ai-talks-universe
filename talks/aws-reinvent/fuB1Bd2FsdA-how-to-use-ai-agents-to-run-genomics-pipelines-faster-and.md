---
id: fuB1Bd2FsdA
title: "How to Use AI Agents to Run Genomics Pipelines Faster and Cheaper"
slug: how-to-use-ai-agents-to-run-genomics-pipelines-faster-and
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 14
published_at: 2026-12-14T11:03:18Z
video_id: fuB1Bd2FsdA
url: https://www.youtube.com/watch?v=fuB1Bd2FsdA
youtube_url: https://www.youtube.com/watch?v=fuB1Bd2FsdA
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "200 – intermediate", "academic / researcher", "agentic ai", "application integration", "aws healthomics", "developer / engineer", "ind219", "industry solutions", "kiro", "mark schreiber", "solution / systems architect"]
topics: ["Agents & orchestration", "Science, healthcare & applied ML"]
transcript: true
---

# How to Use AI Agents to Run Genomics Pipelines Faster and Cheaper

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `14 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#200 – intermediate` `#academic / researcher` `#agentic ai` `#application integration` `#aws healthomics` `#developer / engineer` `#ind219` `#industry solutions` `#kiro` `#mark schreiber` `#solution / systems architect`

[Watch the recording](https://www.youtube.com/watch?v=fuB1Bd2FsdA) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Sequencing costs less than ever, but turning that data into answers is still slow and expensive. Bioinformatics teams spend weeks building and debugging pipelines, managing infrastructure, and paying for idle compute while scientists wait on results. This lightning talk shows how AI agents can write, validate, launch, monitor, and troubleshoot genomics workflows from plain-language requests, so researchers can get to analysis without becoming infrastructure experts. Workflows run on AWS HealthOmics, a managed service for running bioinformatics workflows at scale without managing servers. We’ll share performance and cost results from popular open-source pipelines, and you’ll leave with practical patterns you can apply to your own work.

## Transcript

*1,751 words · source: supa (en, exact timings)*

**[0:02](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=2s)** Yes. Now I would like to present you with Snorri. Imagine it is the Monday before reInvent. You are looking forward to having family for Thanksgiving. You've just downloaded the latest blockbuster game onto your console, and you're hoping to have a relaxing week. When your manager sends you an email, Mark, I need you to analyze a thousand human genomes as soon as possible and I need you to do it without breaking the bank. It's the kind of memo that can make your blood run cold because you as the genetics expert know how this kind of analysis can be. What I would like to do today is to show you how you can bring AI together with a tool

**[0:54](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=54s)** like AWS Health Omics to make this possible. The first part is the AI and the agent. What you need is an agent that can help you write your workflow to validate that workflow for you, detect any potential problems make sure everything is properly set up on the health omics service launch the workflow for you and then monitor it when the workflow completes if it has failed you want it to be able to diagnose the failure and fix it if the workflow succeeds you would like it to actually analyze the telemetry of the workflow and optimize it so that you can make sure that Your

**[1:43](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=103s)** resource allocations are ideal and optimal. And there are ways that you can speed up the workflow so you can get through your 1,000 genomes quickly. Putting this together in this example, I'm going to show you. On the left-hand side, we have the Kiro agentic tool. This is an agentic IDE. But realistically, you can use any agentic tool that can work with skills and MCP servers, so bring your own favorite tool. The skills provide the agent with the context about how healthomics works, the best practices for using the service, and the context of the requirements of the service.

**[2:36](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=156s)** The healthomics service itself provides the compute. It's going to abstract the compute away you just need to provide the workflow and the definition. Connecting the two parts is going to be the Healthomics MCP server. This is what enables the agent to talk to the service and run the workflows for you. Healthomics itself is a purpose-built service from Amazon that helps healthcare and life-science organizations analyze and scale genomic and multi-omic data. There is no infrastructure to provision or maintain. You just bring the workflow definition in either Nextflow, WDL, or CWL, and then Healthomics does the rest.

**[3:27](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=207s)** For this particular example, the most important thing is that it is also agentic-ready. There is a collection of skills and MCP servers that allow your agents to interact with the service. I'm going to present you with a edited highlights demo of my interaction with the Kiro IDE to build the pipeline, review the pipeline, launch it on Healthomics as a pilot study, get the feedback from the pilot study, optimize the workflow, and then run the entire cohort as a production run at the end. Finally, I'm going to ask the agent to generate a report. So we start off with a prompt. Basically, I'm

**[4:20](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=260s)** saying the scenario, I have the thousand and genomes. The information is available in the CSV file. And the agent examines that CSV file, takes a look at what I have in my working directory, figures out how large each one of those files is in S3. Then it starts loading some of the skills and SOPs to gather context around how it can use the Healthomics service to solve this problem. You see here it is in the thinking phase. Basically it's coming up with a strategy for how it's going to put these pieces together. Now it is starting to build

**[5:08](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=308s)** out a directory structure. One of the first things it has done is to create a script to split up the human genome chromosomes into 100 different fragments so that it can run this analysis per sample in parallel. So here it is completely generated from scratch, a Python script to do that. And now it has generated three different WDL files that together build out the steps of the workflow. This is the regions which have been produced so this is for each fragment for each parallel shard it's telling the shard which region to use finally it is realizing that it needs certain

**[6:02](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=362s)** resources it's going to need a dictionary file it's going to need a reference genome index and then this phase and probably one of the most important phases I prompted it to examine what it had generated as if it we're a senior bioinformatician. I wanted to look for any critical or serious problems and to highlight those. What it has come back with is a list of potential issues. I then approve the corrections to those. I ask it to make sure that all the resources are in place and it is now running some scripts talking to AWS. It's going to ensure that all of the files have been

**[6:54](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=414s)** correctly loaded and that they're available in S3. It's also going to validate that the files in S3 have the correct E tags. And then it's going to select 10 samples that are representative. So it's going to find a small sample, a large sample, a few samples in between. It also has the intelligence to realize that some of these samples are going to come from XX chromosomes, some are XY, so it's going to select a sample of those as well. This is to run a pilot study that we're going to use to collect telemetry to optimize the workflow before

**[7:45](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=465s)** we try and run up on the full 990 remaining. Here it has loaded the IAM guidance, so what it is doing is creating an IAM role that has the minimum level of permissions to let the service resources exactly what it needs to access. It's also validating that the IAM role actually does what it thinks it does, so it is going to check that the IAM role gives it access to the files. It also checks that it doesn't have write permission to the inputs, so it's making sure the workflow can't overwrite the inputs. This has skipped ahead, so the

**[8:42](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=522s)** pilot took about 70 minutes. The results have come back from the first 10 samples, and what I've asked it to do is look at the resource allocation to each workflow task, find places where the CPUs and memory have been over allocated. It has actually also interestingly identified a shard in the workflow where that shard runs much longer than the other shards and recommends placing a split in that shard. So it has enough intelligence to realize that not only can it optimize for CPU and memory, it can also optimize the total runtime to make it even you may have also noticed that it actually made a

**[9:33](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=573s)** recommendation to change one of the applications used in the workflow because of the scale that we were operating with so then I say you know please update the workflow based on this information approve the changes and then I ask it to launch the full scale study Skipping ahead again, after several hours, the full study has now finished and I finish by asking it to generate a report that I can send to a manager that will contain all the details of how the workflow was generated, what the workflow does and what the results were and the final times and costs. So the results,

**[10:28](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=628s)** and perhaps the most important result is with an agent, this process from end to end, including the compute analysis, took 14.64 hours. Based on my previous work in the bad old days when you had to code everything by hand, this would have taken me at least 60 hours. That difference is four times faster. It's also the difference between me enjoying turkey on Thanksgiving, me missing Thanksgiving, and still being working on the plan to reinvent. Also importantly, and this is often not accounted for, if you take just the first three tasks, that is where most of the hands-on keyboard time happens,

**[11:15](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=675s)** and that is 38 times faster. So, a lot less busy work for your scientists. The other thing I want to highlight is the value of performing these pilot studies and then using that data to optimize your workflow before you go to full scale. If we had just run the unoptimized workflow that the agent generated at the start, it would have taken considerably longer and cost more. The optimized workflow reduced the walk time by 38% and the cost by 23%, coming in at a cost per sample of around $3. $1,000 effectively saved from not optimizing the workflow.

**[12:09](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=729s)** As a takeaway, I think there are four patterns that you can apply. Keep a human in the loop, but keep at a high level. So the human brings the domain expertise and the judgment to decide whether the agent's recommendations are sound or not. But hand all the busy work and all the heavy lifting to the agent and to the AWS Web Services. Another very valuable thing is to ask the agents to review their own work. They do a very good job of spotting many mistakes before you even deploy the workflow. In this case, even surprisingly to me, there were no mistakes. So the pilot run had no

**[13:00](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=780s)** errors and then the final workflow run also had no errors. So the agents are getting very good at producing pipelines that contain no semantic errors at all. But by using the automated review, we're able to produce a pipeline that was much more efficient. Finally, start small, collect data, use that real data, feed it back to the agent, and ask it to make optimizations and improvements. Thank you for your attention. If you would like to replicate this kind of work and set up your agents to use these skills and interact with healthomics, the QR codes

**[13:52](https://www.youtube.com/watch?v=fuB1Bd2FsdA&t=832s)** will give you a sample agent setup up for most of the main popular agent tools today. And the QR code on the right will give you access to the open source MCP server if you want to inspect that and find out some more about how it works. Thank you again.
