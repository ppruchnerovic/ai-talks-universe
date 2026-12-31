---
id: YfPu3VJ8Eio
title: "Building Reproducible AgentOps Pipelines with Kubeflow and... Alyssa Goins & Ana Biazetti, Red Hat"
slug: building-reproducible-agentops-pipelines-with-kubeflow-and
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 12
published_at: 2026-11-20T20:06:09Z
video_id: YfPu3VJ8Eio
url: https://www.youtube.com/watch?v=YfPu3VJ8Eio
youtube_url: https://www.youtube.com/watch?v=YfPu3VJ8Eio
tags: []
topics: ["Agents & orchestration", "Data engineering & MLOps", "Inference, serving & GPU infra"]
transcript: true
---

# Building Reproducible AgentOps Pipelines with Kubeflow and... Alyssa Goins & Ana Biazetti, Red Hat

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=YfPu3VJ8Eio) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Building Reproducible AgentOps Pipelines with Kubeflow and MLflow - Alyssa Goins & Ana Biazetti, Red Hat

The role of AI agents across the software development lifecycle has exploded recently – but every step of an agent feedback loop incurs inference costs that can limit the viability of an agentic application at scale. Reproducible AgentOps workflows are a valuable option for automating the model optimization that improves both agent productivity and cost.
This talk presents a pipeline-driven approach to AgentOps, highlighting the Kubeflow Pipelines (KFP) MLflow integration. We use the KFP to build a workflow that loads a model, evaluates baseline performance, applies compression techniques and then reevaluates agent performance for the updated model. We then deploy our optimized model with KServe and use MLFlow to track the complete experiment/pipeline.

## Transcript

*1,759 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=0s)** Thanks for having us everyone. Um, my name is Alyssa Goins. I'm a software engineer at Red Hat. Uh, >> I'm Anna Biazetti, and I'm senior principal software engineer also at Red Hat. >> And today we'll be doing uh a demo of kind of a end-to-end workflow for rebuild uh building reproducible agent ops pipelines with KubeFlow and MLFlow, uh specifically KubeFlow pipelines. >> Yes, so let's get started with the problem we are solving. Uh, we are looking at agents growing so fast and how we have agents now doing the flows and having more and more data as they interact with the LLM and with the tools.

**[0:49](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=49s)** And in that loop where they get additional information, get additional context, they are doing these multi-turn loops and using huge amount of tokens and increasing the cost of the inference being used by the agents. So how can we solve this? There are many solutions being looked at. The one that we are presenting at here is to have a continuous optimization flow where you can do a model compression using pipelines. So once you do that, you get a small smaller hardware footprint, uh so you can use fewer or cheaper GPUs and you have a higher throughput uh and you have a reduction on the memory bandwidth. You

**[1:38](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=98s)** can also have larger batching and concurrency using the KV cache headroom and reduce the latency of your inference requests. So that's the problem and the solution we are proposing. And here is the architecture and the tooling that we are using for this First, we use KubeFlow pipelines, uh which helps you orchestrate the workflow and all the steps needed in this example to do the um the compression and the optimization of the models. Uh we also use MLflow, uh which is also an open uh source project by the Linux Foundation. And uh MLflow and KubeFlow are integrated.

**[2:27](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=147s)** Uh you can plug have a plugin for uh MLflow as part of pipelines as Alyssa will show. And MLflow can then help you keep track of that uh what is happening on the pipeline, all the parameters that are being used, the metrics that are being collected, and then you can have information as the pipeline runs, what is being shown on this uh the MLflow. And finally, once you do the compression, you want to deploy that in an environment. And in this example, we have KServe also from KubeFlow um uh running with VLLM to run the actual compressed model. Uh in general, KubeFlow pipelines um and hopefully most of you know about it,

**[3:16](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=196s)** it provides this great integration across all different kinds of uh ML ops and agent ops solutions. So you can use pipelines to implement uh training loops, to implement fine tuning, to implement data processing, and in our example, to uh have a continuous optimization loop for models with compression. Uh it has the SDK which provides the Python a centric user experience. And then it also has a UI that you can use to understand the graph, the DAG uh of your workflow. So moving on, uh as part of pipelines, we are already had the concept of

**[4:06](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=246s)** components and we are evolving that. If you want to scan the barcode, you go to the repo that has sample components that you can use. And in that way, instead of having just monolith pipelines, you can have components that can be reused across multiple pipelines. And finally, the the pipeline that we have implemented for this solution includes ingesting the base model, evaluating running a baseline evaluation on that model, then running an LLM compressor, each one of these being a step on the pipeline then deploying that model and using K serve to to run it,

**[4:53](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=293s)** and finally validating that model with the evolve and that we can compare to initial evaluation. So this is the end-to-end pipeline and now Alisa is going to show us how that works. >> All righty. So we'll start out our demo in the KubeFlow Pipelines UI. And so here, get this started. All righty. So we're currently looking at the graph representation for our uploaded pipeline for the end-to-end model compression and benchmarking workflow that Anna went over on the previous slide. So before we kick off our pipeline run, we're going to quickly go over some of its components, starting with our original model serving component. So the model we've chosen to demo here

**[5:42](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=342s)** is Quan 2.5 Coder 3B. And so here in the original component, the first component, we deploy deploy the original pre-compressed model for inference with K serve. So we'll continue here. And then we immediately move into benchmark inference. And so for here, we're using VLLM bench serve for some initial throughput latency testing to get a benchmark before we perform model compression. All right. So our next pipeline component which we have here is scaling down the model. And so I ran this pipeline for the sake of open source on a kind cluster on my local machine which is Intel Core Ultra 7 processor. And so

**[6:31](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=391s)** this step preserves some much needed compute for our model compression. All righty. After scaling down we reach our most important step which is model compression. So for this step our pipeline uses GPTQ quantization and a W 8 8 scheme. And yeah, so we have kind of the the compression components back right here. And then shifting down to our compressed model and our compressed metrics. So our compression step of our pipeline outputs two artifacts which are is our metrics artifact which we will take a deeper look at in a moment when we shift to our ML flow console and also our compressed model which is arguably the most important artifact. [snorts] And so the next and final steps are serving our compressed model. We're

**[7:18](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=438s)** reusing our serve with K serve component and performing some additional benchmark inference to benchmark the performance increases that we've seen with compression. [snorts] All righty. So the final section of this first part of the demo we're briefly going to take a look at the K flow pipelines SDK which is how we built this compression pipeline. And I think what's really important to note about our SDK here is how customizable it is and how quickly you can change around your pipeline steps, your pipeline components. You're really not locked into anything. Here you can see also we're using we have a variable indicating that we're using a local GPU. We have our calibration recipe and a simple recompilation and re upload would

**[8:06](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=486s)** allow you to upload different pipeline in a couple snaps and basically under a minute. All right. So we're going to shift back to our KFP console and this is where we start our pipeline run and so we're going to kick it off. And now this is where we shift into our next section of the demo. The pipeline is 3 hours long, so we're obviously not going to be running that live, but here we go. All righty. So you'll notice that we've shifted into out now we're shifted into our MLflow Runs console. And so MLflow as Anna went over a couple minutes ago is another open source platform for machine machine learning lifecycle orchestration and you'll probably wonder okay, why are we using the MLflow console to look at some of our metrics

**[8:55](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=535s)** instead of the KFP console? And so a big shout out for the decision to add our MLflow plugin for Kubeflow Pipelines goes to Matt Matt Prail who is a Pipelines maintainer. He's not here with us right now, but he played a really integral role in the KFP MLflow integration. And so what our team had found was that MLflow simply had a better console for one experiment organization and two metrics observability which we are going to take a look at now. And so in KFP's 2.17 release which was released in July of this year we introduced Kubeflow Pipelines plugin for MLflow which essentially once enabled allows users to automatically upload their

**[9:42](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=582s)** Kubeflow Pipelines runs to MLflow and to take advantage of the additional MLflow visualizations in their console. And so we see here our compression component. We're able to visualize one the input parameters which include our recipe and our model ID as well as more importantly our metrics. And so here unlike KFP we're able to kind of use um graph um visualization for um our compression run, which is really helpful. And so here we're very quickly just going to take a look at our KServe console. Um and so the role that KServe plays in our pipeline is it allows us to serve our models for benchmarking. And so here we have our original model, um and here we have our um compressed

**[10:31](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=631s)** model. All right. And now very quickly um I'm just going to display the two um benchmark reports that were output as artifacts from our um benchmark steps of our pipeline. Um the numbers are going to be much prettier on the next slide, so you don't really need to pay attention um to the sort of very small font numbers on this slide, but it also kind of demonstrates the command that was run, the VLM bench serve, um as well as the comparison that we have for both latency, um time to first token, and a couple other important metrics. And as promised, the numbers look much better here. Um and so what we saw with this pipeline, uh three times faster for time to first token, um double the

**[11:19](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=679s)** requests throughput, and 37% of the memory footprint. And now I'm going to hand it back to Anna. >> So closing, uh we just wanted to um summarize how you can create your own agent op scenarios using KFlow, uh KFlow pipelines, as well as the integration with other components like KServe and also MLFlow. You can use that to standardize all your different steps and create components for them. You can automate them creating an end-to-end flow, and then you can govern them and keep track of those experiments using MLFlow. And uh you can use that to do the continuous um optimization like

**[12:08](https://www.youtube.com/watch?v=YfPu3VJ8Eio&t=728s)** what we did for the model compression, but you can also use it for other scenarios, like fine tuning, data processing that may be needed for your agent ops. Thank you.
