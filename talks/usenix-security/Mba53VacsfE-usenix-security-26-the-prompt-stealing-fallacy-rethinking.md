---
id: Mba53VacsfE
title: "USENIX Security '26 - The Prompt Stealing Fallacy: Rethinking Metrics, Attacks, and Defenses"
slug: usenix-security-26-the-prompt-stealing-fallacy-rethinking
conference: usenix-security
conference_name: "USENIX Security Symposium"
category: "Security conferences"
edition: "USENIX Security"
year: 2026
speakers: []
channel: "USENIX"
duration_min: 18
published_at: 2026-11-20T01:49:59Z
video_id: Mba53VacsfE
url: https://www.youtube.com/watch?v=Mba53VacsfE
youtube_url: https://www.youtube.com/watch?v=Mba53VacsfE
tags: []
topics: ["Evals, observability & reliability", "Governance, ethics & regulation", "Multimodal, vision, speech & robotics", "Prompting & context engineering", "Security, safety & red teaming"]
transcript: true
---

# USENIX Security '26 - The Prompt Stealing Fallacy: Rethinking Metrics, Attacks, and Defenses

**Speaker not identified**

`USENIX Security Symposium` · `USENIX Security` · `2026` · `18 min`

[Watch the recording](https://www.youtube.com/watch?v=Mba53VacsfE) · [Conference site](https://www.usenix.org/conference/usenixsecurity26)

## Description

USENIX Security '26 - The Prompt Stealing Fallacy: Rethinking Metrics, Attacks, and Defenses

Zehang Deng, Swinburne University of Technology and CSIRO's Data61; Haoyang Li, The Hong Kong Polytechnic University; Wanlun Ma, Swinburne University of Technology​; Ruoxi Sun and Derui Wang, CSIRO's Data61; Minhui Xue, CSIRO's Data61 and Responsible AI Research (RAIR) Centre, Adelaide University; Haibo Hu, The Hong Kong Polytechnic University; Sheng Wen and Yang Xiang, Swinburne University of Technology

Text-to-image (T2I) models are increasingly embedded in creative workflows, where well-crafted prompts function as valuable forms of intellectual property (IP). However, these models are susceptible to prompt stealing attacks (PSAs), where adversaries aim to reconstruct the original prompts used to generate images. In this paper, 1) we identify key shortcomings in current evaluation practices and propose two improved metrics: Style Similarity (SS) and a novel Prompt Significance (PS) score, which together provide a more faithful assessment of PSA effectiveness. Rather than existing metrics that rely solely on semantic similarity between original and stolen information across text or image modalities, the new metrics PS and SS assess attack effectiveness with a more practical focus by explicitly accounting for the importance of modifiers and the style replication of images generated from stolen prompts. 2) Through extensive evaluation using these metrics, we find that existing PSA methods, ranging from soft prompt stealing in white-box settings to hard prompt stealing in black-box settings, are not as effective as reported, especially in recovering high-contribution prompt components. We attribute this to fundamental constrains: white-box methods suffer from mismatched optimization objectives that poorly align with token-level visual semantics, while black-box approaches experience severe information loss due to their decoupling from the target T2I model's generation process. 3) We further introduce PromptThief, a black-box PSA framework that addresses the information loss in prior methods by leveraging reinforcement learning with STS and SS to guide high token-level contribution recovery. PromptThief significantly outperforms existing baselines across multiple metrics and real-world scenarios. 4) We propose and evaluate two defense mechanisms: an adversarial-example-based active approach and a passive scheme through feature-level prompt watermarking. Our evaluation reveals that the active defense offers only limited robustness against adaptive PSAs, highlighting the need for further exploration in this direction. In contrast, the passive watermarking scheme demonstrates strong and consistent detection performance, even under various image transformations, offering a practical and reliable path forward for prompt IP protection.

View the full USENIX Security '26 program at https://www.usenix.org/conference/usenixsecurity26/technical-sessions

## Transcript

*1,532 words · source: supa (en, exact timings)*

**[0:21](https://www.youtube.com/watch?v=Mba53VacsfE&t=21s)** Hello everyone. Thank you for you being here. I'm Zonghang Dong from Sweden University. And this is our paper the prompt stealing fallacy. The whole talk in one sentence. Prompt stealing attack on text-to-image models has been measured by uh with a wrong yardstick. Once we fix the the yardstick, both attacks and defenses look different. Why would anyone steal a prompt text-to-image model like stable diffusion, DALL-E and Midjourney turns a prompt into an image, but a really good image takes skill. Look at the example

**[1:12](https://www.youtube.com/watch?v=Mba53VacsfE&t=72s)** on the right, the subjects in red and the modifiers in green. The style lives in the modifiers and they take a lot of trial and error to write. So prompts are now sold as IP on marketplaces like PromptBase. The market was about 222 million dollars in 2023 and a typical prompt sells for around $4. To sell a prompt, the seller must follow a simple image. A prompt stealing attack takes that image and reverse engineers the prompt. Black box attacks

**[2:01](https://www.youtube.com/watch?v=Mba53VacsfE&t=121s)** like PZ and textual inversion optimize and inviting inside the prompt the the model and map it back to the words. Black box attacks like P Steal and DRIFT predict a readable prompt directly from the image. [snorts] Prior work reports that those attacks are effective. We asked two questions. Are they really as strong as reported? And are we even measuring the right thing? Our answer to both is no. Existing attacks are much bigger

**[2:52](https://www.youtube.com/watch?v=Mba53VacsfE&t=172s)** than the report. And the reason is the matrix. Today's matrix reward an attack for recovering ruining many tokens but not the tokens that actually driven the image. We call this prompt stealing fallacy. The paper has four contributions and they are the full parts of of this talk. New metrics, a reevaluation of existing attacks, new attack prompt safe and new defenses where we found a real surprise. And first, this model, the prompt safe

**[3:42](https://www.youtube.com/watch?v=Mba53VacsfE&t=222s)** has three goals, O one, O two, and O three, including the functional reality O one, reusability O two, and efficiency O three. And attack the attacker is strictly black box. Submit a prompt say and image the budget comes from economics. Um, midjourney standard plan a query costs about 16th of a cent against a $4 prompt that allows at most 200 uh 16 615 queries beyond that a rational

**[4:31](https://www.youtube.com/watch?v=Mba53VacsfE&t=271s)** save would just buy the prompt. The defender is the prompt engineer. They can edit their prompt and the image before publishing as long as the image looks the same. They can try to prevent theft and an active defense or detect it afterwards a passive defense. Now the metrics pre pre work uses three similar scores as I compares to the uh original uh image with the image from the stolen prompt as TS compares

**[5:20](https://www.youtube.com/watch?v=Mba53VacsfE&t=320s)** the two prompts as text and as ITS compares to the stolen prompts with its own image using the clip. The plot shows the problem each point is metric places uh placed by how well it correlates with SIS and with STS as ITS sits down here sits down here. And in the poor metrics reason with near zero or even negative correlation the reason is clip is training captions describe objects not

**[6:09](https://www.youtube.com/watch?v=Mba53VacsfE&t=369s)** abstract style modifiers and modifiers. So SITS is almost blind to modifiers, which is exactly what a thief wants. We fixed this in two ways. First, we bring in style similarity SIS. It uses contrastive style descriptors, a model built to compare color, texture, and artist's look while downplaying content. SIS also measures reusability, swap the subject, and check whether the style survives. Second, a metric a new metric prompts

**[6:57](https://www.youtube.com/watch?v=Mba53VacsfE&t=417s)** significance prompts significance also called PS. Attack should only score well if both the text and the image match. So the PS so we we just use PS and this gives PS the widest range of the any metric. And it cleanly surprises good performance. With those four metrics, we reevaluated existing attack on 1,000 prompt image pairs from the lexicon. We also added

**[7:46](https://www.youtube.com/watch?v=Mba53VacsfE&t=466s)** three baselines that are not attacks at all Bleep Clip and GPT Soul. They just describe the image. Two of the reasons. First, look at the SIS and SIS, the metrics that ask whether the stolen image actually looks right. And the black box attacks in ride are not significantly better than the simply captioning the image. Uh SIS PS deal worth versus GPT so for all is not significant amount. White box attacks only textual inversion is significantly better. But it needs over 2000 queries which is

**[8:38](https://www.youtube.com/watch?v=Mba53VacsfE&t=518s)** more than $12 per prompt. Second looks look at the STS. Here the black box attacks do beat the captioners. They recover more words but that can never reach uh reaches SIS or SS. So the extra tokens they still are low value. So why do they fail? There are two failing mode. Lexbox attacks suffering an optimization miss uh mismatch as you can see here. And black box attacks suffer information

**[9:26](https://www.youtube.com/watch?v=Mba53VacsfE&t=566s)** loss. This gives us occur insights. Don't rebuild the whole prompt. Find the field tokens that matter most and recover those. The heat map shows why we remove one piece at a time and measured the damage. Removing the subject hurts most build uh a few modifiers like modifier two and modifier 11 matter far more than the rest. We call this token contribution. We all uh all attack uses both facts. Yeah. Let's have a look our method. The

**[10:15](https://www.youtube.com/watch?v=Mba53VacsfE&t=615s)** uh it has it has three parts. Part one is a warm up with fine tuning a model. Part two is reinforcement learning with GRPO. And part three is selected search. The only place we query the target, we sample the we sample the the trade model 10 times to build a pool of subjects and a pool of modifiers. [snorts] And for the attack results, as you can see here, 01 we got a very good results in here in order to in order

**[11:10](https://www.youtube.com/watch?v=Mba53VacsfE&t=670s)** including the in distribution, out of distribution uh and out of distribution with cross model. And you can see this is a qualitative This is a qualitative result. So you can see we got a best performance in this figure. Okay, let's look at the ablation to kick checks. The ablations shows that every part helps and all three together work best. Even selected search, alone search

**[11:59](https://www.youtube.com/watch?v=Mba53VacsfE&t=719s)** 0. 17 a SIS, so the target model's feedback is a strong signal on its own. For the transfer training on one model and attacking another that cost performance. PS draws a drops from 0.161 to the 0.133 when we train a train on stable diffusion model 1.4 and attack the E but the attack still works when the target model is unknown. Okay, let's have a look at the new defenses. All attack shows

**[12:48](https://www.youtube.com/watch?v=Mba53VacsfE&t=768s)** where prompts value lives in a small set of modifiers. So all defense token guard protects only those. So we pick them with two criteria. Uh the 10% most common modifiers are easy to guess, so we drop them. Impact we rank the rest by token contribution after pruning fewer than 20 tokens holds over 19% uh 19% of the contribution. Then we protect them in two ways. The active route uses

**[13:41](https://www.youtube.com/watch?v=Mba53VacsfE&t=821s)** adversary examples perturb the published image, so the attacks model misses the protected modifiers. So we have both white box and black box versions. And the passive route is a feature labeled watermark. The features of the protected modifiers act as an implicit watermark in a classifiers feature space and a one layer detector on a frozen encoder checks for it. It's cheap and it comes with guarantee. And here is the surprise. The active

**[14:38](https://www.youtube.com/watch?v=Mba53VacsfE&t=878s)** active defense doesn't work. At a perturbation budget of the 0.05 from barely notice SS goes from 0.8 189 to the 0.85. So why the defense that has the protected modifier themselves but other modifiers overlap with them in meaning and the attack simply uses those instead. It rewards hacks around the protected uh the the protection hiding a few tokens isn't enough when their meaning is spread across mining.

**[15:26](https://www.youtube.com/watch?v=Mba53VacsfE&t=926s)** The watermark tells the opposite story. Beat accuracy stands high under cropping brightness contrast G P E G and all of them compiled. And the bottom two rows shows that hiding adversary perturbations shocks watermark accuracy down to 0.4 to 0.6 where the stiff goes on. So the perturbation weakens your own watermark without stopping the safe. The bottom line you can't reliably prevent prompt safe by

**[16:17](https://www.youtube.com/watch?v=Mba53VacsfE&t=977s)** perturb uh perturbing a few tokens, but you can detect it. Okay. And here there are some limitations from Safe struggles with some samples as you can see here. And highly realistic photographic prompts with rich lighting are only recovered. So you can see there are lots of lighting they are we recovered is not correct. And for the takeaway points

**[17:10](https://www.youtube.com/watch?v=Mba53VacsfE&t=1030s)** let me close with four takeaways. One, the evaluation was flawed. And two that doesn't make prompts safe. Three defenses are symmetric. And four for the marketplaces auditing with assets and PS and deploy watermark now. Thank you. I'm happy to have this talk.
