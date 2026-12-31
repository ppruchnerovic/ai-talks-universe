---
id: Z9p3uCWcMVE
title: "Shipping PyTorch and Its Ecosystem: A Modern Release Story - Andrey Talman"
slug: shipping-pytorch-and-its-ecosystem-a-modern-release-story
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Andrey Talman"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:40:18Z
video_id: Z9p3uCWcMVE
url: https://www.youtube.com/watch?v=Z9p3uCWcMVE
youtube_url: https://www.youtube.com/watch?v=Z9p3uCWcMVE
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Shipping PyTorch and Its Ecosystem: A Modern Release Story - Andrey Talman

**Andrey Talman**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=Z9p3uCWcMVE) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Shipping PyTorch and Its Ecosystem: A Modern Release Story - Andrey Talman

PyTorch is no longer just a framework — it's a release train that pulls Triton, vLLM, and the broader ecosystem with it. A good release isn't the day binaries land; it's whether users pick up the new version on day one and have everything just work.

This talk shares how we've reshaped that story across three threads:
- A faster, more predictable release process — fewer manual steps, broader validation, a calendar developers can plan around.
- Ecosystem integration as a first-class deliverable: Triton and vLLM validated continuously against PyTorch nightlies, breakage surfaced upstream early, the release branch cut with the ecosystem already green.
- AI in the release loop — agents triaging CI, separating noise from regressions, drafting fixes — and what we've learned about where they accelerate the team and where humans still own the call.

## Transcript

*1,675 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=0s)** Um, my name is Andre Talman. I work for Meta. I'm part of a PyTorch Dev Infra team, [snorts] and this talk is going to be about PyTorch SS release, how we modified in the last year and a half of somewhere like this. And this is how the process used to be before. In the beginning of 2025, we had them very huge process. There were three main phases: feature submission, feature prioritization, and launch readiness phase. Together, those phases took about 12 weeks. Um, the feature submission started with uh people submitting us list of features in GDocs format. Uh during feature prioritization, we held multiple feature review meetings where we prioritize and classify the item features. And during

**[0:49](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=49s)** launch readiness, we started with a branch cut, producing the first RC, testing it, and uh producing final RC, and then doing final um release with all the documentation, tutorials, uh release blog, everything. So, this was 12 weeks process and very well involved. Um, so what this process looks like right now? Uh feature submission and prioritization is completely asynchronous. Uh there is no formal process anymore. Launch readiness phase is exactly like it used to be before in terms of steps. However, uh it's much shortened, so it's 3 weeks. So, essentially, we got the release process down from 12 to 3 weeks right now. Uh so, how we were able to do it? Uh for the feature submission and

**[1:35](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=95s)** classification, uh we revised it. Um instead of um prototype, beta, and stable classification, we introduced API stable and API unstable classification, much simpler. Uh each feature right now needs an RFC. So, RFC is just an issue in the PyTorch PyTorch repo. You create [snorts] it using new feature for release GitHub issue template. Uh so, the first stage, it's basically phase zero. It requires your feature work, RFC, doc string, unit test, and CI coverage. Phase one, you need to address the pin tutorials. Phase two, uh, user feedback, dog fooding with one or two early adopters, design review, tail sign-off, and final stage of forum. API stability needs to be provided, full up coverage, and long-term support. And we expect there

**[2:23](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=143s)** are no breaking changes. And if there are any breaking changes, they need to be communicated in advance. Uh, so right now, for the release notes process, it used to take a week and was scripted and manual work. Uh, so all the commits were uh, collected by the scripts, categorized it by the script, and then um, the script produced multiple Google Docs, one Google Docs per session. Users worked on those Google Docs, revised them, and produced the final release notes. And similar for blog, it was pretty much all the way manual work. Uh, so how we changed it, we moved uh, the blog and the release notes work to the release notes repo. And we use the initial release notes we

**[3:12](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=192s)** generated via skills. So, we get the commit list via skills and generate notes per section via skills, and then the person just reviews the already generated release notes, produces the final release notes, and um, the current process takes somewhere about from two to five days. So, it's a lot simpler. Um, so right now, next change that we did, we modified download.pytorch.org. Uh, we added Cloudflare and R2, um, new CDN. So, this adds uh, redundancy to the system and provides a fallback and greatly reduces the cost of the initial Amazon S3 and CloudFront uh, system that we had. And when we build wheels, we upload always to the both places, Amazon

**[4:00](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=240s)** S3 and Cloudflare R2. There [snorts] is one exception that Cloudflare is used exclusively for PyTorch Foundation projects while CloudFront is more PyTorch Foundation and meta projects. But this works for the user this is basically seamless. So they don't see any difference. And we also beat stats.pytorch.org dashboard. It's using data dog and it provides statistics for the downloads of the PyTorch, TorchAudio, TorchVision, so the whole ecosystem of projects. So right now for this flight PyTorch release, when you think about the release you need to think about the release as a software ecosystem.

**[4:48](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=288s)** So it starts with Triton. Triton branch cut and then PyTorch branch cut and those needs to work together. And then basically on those are tested then on VLLM and SG Lang pipelines to make sure there are no breakages, there are no critical issues before we even release the PyTorch. And currently here TorchVision is released with Torch and for 2.15 release that we are currently working on it will be released with Torch, but because it's ABI stable in the future it may not be released with Torch together anymore, but have its own guidance for the releases. So for this slide how we are doing the Triton pin update and Triton branch cut. This whole

**[5:37](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=337s)** process used to be fully manual, [snorts] but right now it's automated and this is internal pipeline built by Varun Dhingra who is working on the our internal Triton team. So it's series of skills. So the first skill does a select pin of the candidate of given Triton SHA within the three days it looks about three days and finds a good candidate then automatically creates PyTorch PR, [snorts] uh launches PyTorch CI CD on this PR. Once the CI CD is finished, uh the build um build board is established with one card per CI failure. And then basically triaging and investigation loop starts. This is where the human work is required because uh the fixes and investigation sometimes

**[6:26](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=386s)** uh still is right now require human presence because sometimes it's a revert straightforward fix or forward fix. Sometimes it's a performance degradation, sometimes it's accuracy. So, you need to to do some kind of triaging. And [snorts] we iterate on it until uh we get a clean CI CD and then we can land the pin and do the branch cut for the Triton. Um so, right now for vLLM for vLLM we have slightly different strategy. Uh we run um CI CD on the build guide CI system and we use controlled AB testing. So, we run full CI run to on Torch nightly and full CI run on Torch nightly baseline, which is currently 2.14.0 stable release. Um once we have those runs are complete,

**[7:16](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=436s)** we have a special GitHub action, vLLM Torch nightly triage uh workflow that runs in our PyTorch test infra repository. It [snorts] um triages it gets basically the logs of both runs and find the runs that are uh failing on Torch nightly but passing in the baseline. Then there is a uh cloud skill that run root cause analysis, um groups the failures by same basically root cause and try to guess uh where the failure's coming from. Is it PyTorch failure, vLLM failure, or is it infra failure? We also have Triton failure. It's possible in in this uh vLLM uh environment. Then there is a duplicate check. Uh basically there is a request to vLLM um repository to see if there are any of the issues that we

**[8:04](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=484s)** found are also flagged on vLLM repo. And then finally we file issues and we create a special tracker for those issues and those all of those issues are pretty much blocking for the release. Currently for the release 215 we had about 30 of those issues and we resolved all of them for this next release. And so this is the final slide with the content so it's cross repository CI relay. We work on it together with Red Hat team, Huawei team, Ascend MPU, and Meta and Linux Foundation. So it's basically was joint effort. What this system does it allows you on your PR trigger downstream repo CI. And we allow for allow list levels

**[8:54](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=534s)** currently. So the first one we just trigger the CI but the downstream repo does not report any results back to the hot. So second level is when the actually downstream repo report result back to the hot. The third level when the result actually appears on your GitHub PR. But you you need to attach specific label for that in order to trigger this. And the fourth level it's currently not implemented yet. Work in progress is when the failures on the downstream repo [snorts] prevent your PR from being merged in the PyTorch PyTorch repo. And this is all you can go to this hot pytorch.org CRCR to see this functionality. It's it's has been already implemented for a few months.

**[9:41](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=581s)** And we use it very successfully in the release. In the release specifically we using it on the nightly nightly builds with the LM. So the for the nightly builds the events are triggered on the downstream repo. So they don't need to propagate all the way and then when the nightly build is finished they just reported back to CRCR. So I think this covers the presentation. Any questions please create an issue for us and um uh general information is in release MD and um there is a dev discussion specific. Uh so, I hope I made it in time. Thank you. [applause] Um any questions?

**[10:29](https://www.youtube.com/watch?v=Z9p3uCWcMVE&t=629s)** >> I'm just wondering how the skills uh were uh how do they verify? How do they not get tricked, basically? The agents don't get tricked to think, "Oh, this passed when it didn't." If there's anything I could do about that or no? >> Well, yes, basically we had to iterate on them and um it's was basically iterative approach until we get them to to work approximately uh well, we still need to uh some human involvement in triaging because sometimes it's the error is a little bit different and the skill basically fails to identify it. So, uh right now at this stage it does require human triaging and uh tuning of the skills constantly, but I think we're getting there. [snorts]
