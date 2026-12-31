---
id: tFhzCN0m-mk
title: "Relay and Reuse: The Dual Engine Behind PyTorch Out-of-Tree Release Readiness - Zesheng Zong"
slug: relay-and-reuse-the-dual-engine-behind-pytorch-out-of-tree
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Zesheng Zong"]
channel: "PyTorch Foundation"
duration_min: 19
published_at: 2026-11-12T15:41:28Z
video_id: tFhzCN0m-mk
url: https://www.youtube.com/watch?v=tFhzCN0m-mk
youtube_url: https://www.youtube.com/watch?v=tFhzCN0m-mk
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Relay and Reuse: The Dual Engine Behind PyTorch Out-of-Tree Release Readiness - Zesheng Zong

**Zesheng Zong**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=tFhzCN0m-mk) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Relay and Reuse: The Dual Engine Behind PyTorch Out-of-Tree Release Readiness - Zesheng Zong

For heterogeneous accelerators, keeping pace with PyTorch's fast bi-monthly release cycle is a constant uphill battle. This session shares how we sustain high quality while shipping stable releases within a month of each upstream update.
Test Refactoring & Device-Agnostic Reuse: We show how instantiate_device_type_tests and dynamic skipping break the tie between tests and hardware. The payoff: 580K+ community test cases become reusable out of the box, giving full API semantic parity at almost no extra cost.
Cross-Repo CI Relay (CRCR) & Quality Gates: CRCR wires every PyTorch PR directly to accelerator code, co-compiling and testing both in real time. By validating upstream changes against the backend before they merge, it catches regressions at the source, easing adaptation and locking in post-release stability.
Together, reuse and cross-repo CI let an out-of-tree backend ship high-quality releases within 30 days.
Benefits: this blueprint lowers the barrier to hardware integration, while CRCR doubles as an early-warning system for PyTorch Core — flagging regressions before they spread, so every user gets the newest features at once, with no fragmentation.

## Transcript

*2,382 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=0s)** Okay hello. Uh, good morning everyone. Uh, today I'd like to talk about uh, infrastructure optimization within the PyTorch community uh, for accelerator quality. Uh, I will cover two key work streams for accelerator intergroup intergroup since the start of this year. Uh, this presentation is co-authored uh, with my colleague uh, Jiahao Chen and Jiahao Tan and myself. Uh, [snorts] I would like to give them uh, the credits uh, since they have made a lot contribution to the features uh, introduced in this session. Uh, first let's get started with the challenge faced uh, for all of three accelerators. Uh, starting this year the PyTorch community uh, shifted its release can days from

**[0:50](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=50s)** quarterly updates to bi-monthly release schedule. Uh, again against this backdrop new accelerators backends have faced tangible hurdles to iterate rapidly and keep pace with upstream release. Uh, there are actually the two major challenges. Uh, first uh, for adoption uh, window for accelerator backend is shrunk drama-dramatically. While each release still have nearly 3,000 code commits and almost 500 contributed contributors from the community. Uh, they are actually actively giving contribution to the code code base. And uh, so the workload for new accept- uh, for all of three accelerators uh,

**[1:38](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=98s)** remains huge. Uh, when if we we develop at the uh, the certain version like 2.17 and we want to shift it to another like 2. uh, 14 in a parallel time. Uh, that is basically we are trying to uh, make the efforts uh, of the developer work that for two months and we need to find out the difference and changes in just a few days and almost a week. That is a lot of works. And uh the second problem is the the community CI signals invisible to accelerators. For the other accelerators, they are aware what kind of change and when this kind

**[2:26](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=146s)** of change has been merged to the main repo. And for the upstream developers, they also don't don't know the scope, what kind of the the change they've been made, what kind of still scope or computer platform they will affected. Uh so they can't see each other from the from their own side. To address this pinpoint, we propose the cross repository CR relay or short for the as CRCR. The goal is to make compatibility check and regression guards into the daily development workflow and we also decouple community test case from hardware dependencies. So a new accelerators can directly

**[3:16](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=196s)** reuses this test uh to maintain their quality. If you have checked the test repo for the PyTorch, there's almost 1,300 files test of files and which will be initialized to almost 600,000 test cases, and most of the test case, uh, mhm, may be available for the hardware backend, but you need to try to find out by yourself. And there's no direct way to categorize such test case to tell you that which part of test you shouldn't be care about it's only relative with CPU or certain

**[4:04](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=244s)** certain backends like CUDA or XPU or MPS such like that. So, let's dive into the CRCR. Uh CRCR was designed to for auto tree accelerators can detect the upstream code changes at PR level just like native backend. Uh with this system downstream accelerators capture PR level code edits and the new feature addition in a timely manner catching compatibility regression earlier and resolve the adaptation work incrementally during the routine development. Ultimately, the impact from upstream changes on the downstream device devices are feedback to the PyTorch community.

**[4:52](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=292s)** Let PR authors see the consequence directly. Uh in short, the CRCR does two core things. It forward the upstream events to downstream accelerator ripples and the surface downstream test result back to the upstream community. Uh the architecture has four core component components. The upstream PyTorch repo, GitHub app, release server service, and the individual downstream accelerator repo. Uh the GitHub app subscribe downstream event when developer creates or updates a PR or push commit, the GitHub roots these events to the release server. Uh the release server fetch token via

**[5:41](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=341s)** the GitHub app and dispatch events to downstream repo. After downstream repo finish build and test runs and they send result back to the release server via the callback API. The relay then posted this result to the PR page or the main PyTorch hot dashboard. Uh we introduced the GitHub app to provide the unified identity uh removing reliance of individual developer permission. Uh this improvement uh secure and simplify administration. It also decouple token dependency between upstream and downstream repos. Uh either side doesn't need to know about their credentials. So, the downstream repo mainly just a

**[6:30](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=390s)** listen the PR push events. The uh GitHub must they be installed on both the upstream community repo and the downstream accelerator repository. Uh currently in the upstream community the GitHub app already uh installed. So, if a new accelerator need to integrate it, and they just need to install uh such app in their own organization. The downstream uh test execution follow the standard workflow. Uh parse PR metadata for event payload, build upstream PyTorch, and build downstream device plugin, run test, and finally report the results to the upstream. The upstream community provide a reusable action with standard result uh for display PR page and dashboard.

**[7:22](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=442s)** Uh this relay service is a heart of CRCR uh with two primary responsibilities. Forwarding upstream events to downstream and uh propagating downstream workflow result back to the upstream. Uh currently we categorize the stage of integrate with the CRCR for four levels. For the first level, uh it's just a uh you are just a get entrance or integrate uh in the ancient layer. It's focused purely on forwarding upstream event to the downstream. So, the event workflow going to uh uh one direction from upstream to the downstream.

**[8:08](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=488s)** Uh, so, uh, it's only receive the events and doing the test in your own organization or your workflow. But, as upstream doesn't, uh, get the feedback from your side. For the second uh level two, uh, is to, uh, the downstream will report their test result uh, back to the upstream or the release server. And then, the test result for each PR uh, will be displayed on the hot dashboard. In the PyTorch organization, PyTorch, uh, community. Uh, for the level three, uh, this will be revealed the test the test result will be revealed, uh, in the PR level. So, the, uh, contributor of this PR uh, will be aware uh, which kind of test or uh, which

**[8:56](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=536s)** workflow they have been break uh, or violated the constraint with the backend or other uh, computer platforms. At uh, level four, it's actually, oh, the different the difference between level three and level four is that the level three won't be block this PR merge. It's just uh, work as a hint to suggest the contributor that you have made some changes and this kind of change has affected to, uh, others. But, uh, it's okay for you if you think it's, uh, it's not, uh, uh, important or it's, uh, not relative with your contribution. So, you can still merge this PR directly. Uh, but, uh, when it's upward to level four, uh, it's need to, it will block current PR and

**[9:45](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=585s)** then ask you to resolve, uh, such, uh, change, resolve such errors or, uh, maybe you're trying to force push, uh, your PR to the repository. But, then I think that won't be happening very often. Currently, uh, currently the, uh, formal admission criteria for the level four are still under community discussion. And we have already have level three deployed and have already has compute platform integrated with the level three. So, you might see some PR with a special label and in the in the community, they have triggered some auto archery CI and has their result display in this PR.

**[10:35](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=635s)** For the onboarding process, it's quite simple and here is a configure file uh also called a law list in the CI repository and you can register your back end into that file and target as which level you are currently in. And then and then uh install the GitHub app and listen to the dispatch. That is that is all the thing you need to do for these features. Uh we already have VLAM, Touch and View, Touch Spire, and Risk 5, and Windows RTX integrate with this mechanism and help them to integrate interact apps with upstream and report their

**[11:24](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=684s)** test result and the reflect their their quality directly to the end users in the community head head dashboard. So, uh the second uh since we are working on is to uh trying to improve the reusability of uh the test the case in the core repository, and we are currently working on refactoring PyTorch test case. Uh, uh, CR CR, just providing a mechanism that we have efficient way, or we can know the changes timely. But what kind of changes, what kind of test you are running on your own accelerator, versus the most important things on determine the quality uh,

**[12:13](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=733s)** whether this, when you catch up with the latest release, whether you are accelerator functionality is still stable. As the previous experience that we are trying to, even if they have they are a lot of test and they running data on the upstream, but some test are running with the device specific. You can see a lot when they create device with a specific device type like CUDA or MPS or something like or have the annotation on that test method. Even though this kind of test are not relative with the device specific you see the actually method or operator that they are trying to validate is actually generic but that kind of

**[13:01](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=781s)** declare initialize all the device is block reduce of other when other trying to reduce this test. So currently we are working on to fix this problem and what currently we currently proposed the four layer test suite refactor plan and the testing for structure layer adding injection and filtering capability downstream back in the can supply JSON or young configurations to automatically skip on support test case during the test initialization. Refactoring also working on refactoring the test cases trying to remove hard code to

**[13:51](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=831s)** open up as many test case test case as possible for all accelerator back ends and also target on with the semantic label. And it establish government rules ensure new and modified test comply with the standard so back end can reduce them natively without repeating patching them each release. So for the infrastructure level offers three core capabilities. Uh the first one is multi-level filtering. Uh like filter at operators, models, uh test case, and test class. Uh It's a composable by uh each back end because uh as for the new accelerator want to integrate with the PyTorch framework,

**[14:41](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=881s)** they want to uh keep their test workflow green and the to do the integration gra-gradually. So, if you trying to integrate a lot of test uh at one time, it might be uh unhelpful for you to uh continuous integration uh during your daily work. And so, we provided such a configuration for each back end of that they can determine uh the scope of test that they can they want to run in their daily work. Uh also, uh it's also provided the configuration injection API. The back end defines types and uh cases to skip. And uh capability registration, the back end declares support feature to uh test framework

**[15:31](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=931s)** which only execute relevant test at one time. And also, we are uh trying to separate the test cases. There are over uh over 600,000 test cases. We want to categorize them by uh by who which part you should care about. Uh for the generic, the mostly running on CPU side or it's okay if upstream says uh CI is green, you don't need to worry about this part. And for the accel-for the device specific like CPU, CUDA, and MPS, XPU, that is the test cases for uh their compute platforms. So, you don't need to uh uh take care about that part as well. So,

**[16:18](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=978s)** most of the uh OctoML Accelerators will be focused on the test case marked as accelerator tag. Uh for this type of the uh test, it will automatically initialize it to multiple device type and run each test uh when you when you're trying to execute it if you if you uh in different uh computer platform environment. So, the tagging is not really work and requests requests deep test refactoring. Uh stripping the hard coded logic and convert uh code only decorators from uh allow listed to block listed pattern.

**[17:07](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=1027s)** Some test case mix mix generic accelerator specific and device specific cases. Uh these are submitted to smaller and single purpose test case and tagged accordingly. Uh we add also add the linter checks into the workflow to validate that test modification in PRs uh follow this specification. So, ensure that when new contribution or updates of this test remains reusable. Uh we also updated the community test runner entry point allow back end to filter and run test by tag uh while single command. The tag filter works uh uh seamlessly with parallel executions. So, combine the CRCR and the refactoring

**[18:00](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=1080s)** test suite uh close to the full Agile development loop uh during the daily development every PyTorch PR propagate events down to wire downstream to downstream wire CRCR and downstream workflows using tag filtering execute only uh accelerator hardware tests. Uh the root cause of failure are fixed by the upstream upstream authors for upstream bug or by back end the team for the downstream bug. The quality validation happens continuously and reduce hardware resource consumption. Uh, the work on CRC and test suit the refactoring is still ongoing and we have created a dedicated project in the

**[18:48](https://www.youtube.com/watch?v=tFhzCN0m-mk&t=1128s)** community and if you are interested interested in, uh, please join our select channel to collaborate and improve the system. Yeah, that's all for today's, uh, talk. Thank you so much.
