---
id: cCpMvZbbPEc
title: "Wiring Beats Blending: Structure-Aware Initialization for Transformer Conversion"
slug: wiring-beats-blending-structure-aware-initialization-for
conference: mlops-world-tmls
conference_name: "MLOps World / Toronto Machine Learning Summit"
category: "Practitioner AI conferences"
edition: "MLOps World / TMLS"
year: 2026
speakers: []
channel: "Toronto Machine Learning Society (TMLS)"
duration_min: 21
published_at: 2026-12-28T18:15:37Z
video_id: cCpMvZbbPEc
url: https://www.youtube.com/watch?v=cCpMvZbbPEc
youtube_url: https://www.youtube.com/watch?v=cCpMvZbbPEc
tags: ["machine learning", "artificial intelligence", "data science", "machine learning simplified", "automated machine learning", "developers", "Automated ML", "ml", "machine learning operations", "mlops", "education"]
topics: ["Classic ML & data science", "Data engineering & MLOps", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Wiring Beats Blending: Structure-Aware Initialization for Transformer Conversion

**Speaker not identified**

`MLOps World / Toronto Machine Learning Summit` · `MLOps World / TMLS` · `2026` · `21 min`

`#machine learning` `#artificial intelligence` `#data science` `#machine learning simplified` `#automated machine learning` `#developers` `#Automated ML` `#ml` `#machine learning operations` `#mlops` `#education`

[Watch the recording](https://www.youtube.com/watch?v=cCpMvZbbPEc) · [Conference site](https://mlopsworld.com/)

## Description

Ravi Satya Durga Prasad Yenugula, Senior/ Lead Data Engineer, 2K Games

About the Speaker:
Ravi Satya Durga Prasad Yenugula is a Senior/Lead Data Engineer at 2K Games and an AI infrastructure researcher focusing on efficient LLM deployment and open-source data systems. His work spans large-scale enterprise data architecture, open-source contributions to core projects like Pandas and Apache Superset, and research on model downscaling and knowledge transfer (including ScaleOp). Ravi bridges the gap between deep learning research—such as model downscaling, quantization, and structural pruning—and scalable, production-grade MLOps pipelines.

Abstract:
1. Structure-respecting selection beats dense blending by 15-175× at zero-shot. 2. Compensation recovers function-level quality but has an ill-conditioning boundary (5× donor scale); rescale complements it. 3. The norm-placement rule is architecture-agnostic — it should transfer to RMSNorm, SwiGLU, GQA. 4. Distillation interacts asymmetrically: helps compensated init (88→83 ppl), hurts pruning init (92→97 ppl). 5. At matched budget, initialization beats fine-tuning; at large budgets, they converge

## Transcript

*2,598 words · source: supa (en, exact timings)*

**[0:08](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=8s)** Hi everyone, I'm Ravi. Uh let me start asking the room like how many of you have tried [clears throat] multiple LLMs under the same family? Like mostly everyone. And how many of you guys noticed like when 3.6 has just one in the family? They don't really two probably, but one is totally an enterprise version. You cannot really run it local and 27 probably 21 or 27 billion you could run it, but you cannot really run it on every system. So that's my uh the striking point, how could I make a model like a Qwen 3.6

**[1:01](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=61s)** 1 billion model probably and I could use it of of my use case. So that's how it started uh fueling up to make me work on this idea. Uh uh for this uh experiment, uh I started with Pythia. It's a open source uh totally open model uh where you can play around and understand the uh models. And we have quite a variety of models uh starting from 70 million to 12 billion. And the fact uh is although they are from the same family, they need to be

**[1:49](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=109s)** trained uh on a full data set independently. So really they are separate in terms of training only thing that pairs them them together is architecture. So you cannot directly just select a model and say I need a one billion. Uh and just for the future reference, we will be using Pythia in the uh discussion and it uses rotary embedding uh or rope uh as its architecture. So, so what we are looking is trying to have a simple function like this. So downsize select a big model and just pass few

**[2:41](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=161s)** parameters uh and later we can just fine tune it by adding a brief training on top of it. So it works for your use case perfectly. Uh if it is really this simple, I think we wouldn't be talking here. Uh so definitely there are three challenges that we have to work on. First the size, second the parameter and third the wiring. Uh let's take a deep dive of each of the problems. So what is the size? When we want to downscale how how small and what that small means uh is something we have to be careful. And this is a simple illusion of how a

**[3:31](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=211s)** uh LLM is uh it has a different layers that's a depth and at each layer you have a uh based on architecture uh you have a hidden state attention and an MLP and each attention is for the had different size different count of head sizes and each head has its own uh size. So uh so now as you see we have a fine ops to play, so it is not straightforward like I can take a uh model and I can generate a small model. So to to do it carefully, I just selected 1.4 billion and uh 410 million which which are

**[4:20](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=260s)** having similar architecture because the first we have to at least know is this really possible. Uh then we can make a uh function out of it. So uh so so uh we can definitely play with the sizes, but uh the things we have to be careful is the architecture. So if we discard a layer, that's fine, but we have to make sure the whole work is compensated. Uh as I said, uh Pythia uses rope embedding, so each of the embedding is a pair of a unit. So you cannot break a pair. You can discard the whole pair uh and you can play with the width. Uh So second thing is the parameter. So this

**[5:11](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=311s)** is quite easy to at least do a unit testing. You could uh uh what what we did is pass a simple same data set to the same models. So 1.4 B and uh 410 million and see if I could uh simply run a linear regression on top of the activations and and the weights to match uh is there any pattern uh across the both models. So what what we noticed is uh at weights level, there is really no direct relation and at activation energy level, uh we do see a uh stronger relation uh in terms of both rigid relation and a

**[6:02](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=362s)** procure relation. So let's take a look at what the current work is already done here. Uh we have three different uh work. One is totally different. It's not what we are doing, but it's the most industry standard tuning and distillation. So and the closest work what is related to this is weight subcolonization and blending the weights. Both of them map the bigger model weights to the smaller model and uh try to discard some of them. It depends upon the how you discard them. So uh we will we will take a look at both of them and the industry standard is mostly the puning and distillation.

**[6:51](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=411s)** The major drawback there is so you have to run the teacher model at each and every step. And if you have to do this over and over, it going to be uh expensive and not really uh feasible to a consumer level where I could just supply a function and do it. So let's take a uh poll like if we take a blending approach and try to blend uh these two models, uh what do you guys think? Will the blending will work or will it create a noise? Okay. So see, it's worse than the

**[7:42](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=462s)** random. Yeah. So [laughter] why why it failed is again the architectural part. So blending is you take you take the weights and you try to put some statistical function around it and try to get a average or mean uh value out of it. But uh what it misses is again, as said the rotatory pair rope. So you have a pair so you break like you take a uh weights of a one pair one part of a pair versus another part of a pair. So it doesn't really mean anything so it creates a noise and there is a attention head it is per head so if you take simple uh blending across the heads so

**[8:35](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=515s)** again it's the same thing uh it creates a noise and there is also uh same thing applies to the activation and layer normalization they are per the feature so you cannot take 10 features and try to blend all the 10 features from that head. So uh so what what does what do we do to solve this? So one thing is to uh select the whole pair instead of selecting part of a pair and we discard whatever we don't require. So that's why we have to wire carefully than blending it uh randomly. So that comes to the fix and proposal of

**[9:28](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=568s)** this paper. Uh so this is the simple recipe or the pipeline. Uh first you select uh uh select the weights uh and then you either rescale or compensate. So whenever you are discarding the work that work needs to be uh carry forwarded to a different uh uh layer or a new uh neuron. So you have to either rescale it or compensate it depends upon whether there is a normalization happening across that part. So if we go closer so this is how a unit of Pythia exists. So there is a part that requires a a

**[10:18](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=618s)** rescale and there is a part which requires a compensation uh because there is no layer normalization happening at the before the output and there is a layer normalization happening when it is coming into the input into the blue box. So and what that what does rescale and compensation is coming from the prior works. So we will be applying the same things but the structure how we apply is a different. So so let's go into the experiments first uh just selecting the weights uh just first step not not we are not

**[11:07](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=667s)** doing the second step. The first step is pretty much covered in a sub colonization paper. So if we simply run an experiment and try to benchmark with the perplexity the just the weights only one uh selecting just based on the model weights. It did really better than the random. Uh so now let's apply the second step to this and see how it works. So second step is doing compensation and rescale. So if I just did a compensation uh it had a better start and finished finished it better as well. But if I add

**[11:57](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=717s)** only the rescale it had a worse start but it did improve at the finish and all of this is just at 30 million uh tokens. And uh now as at this point we never stack both of the changes together and once we stack both of them together so this is how the experiments looks like. So uh if you see the base dotted line there so that's the actual benchmark of the uh 410 million model uh that's coming from a 300 billion token uh training and we have our uh closest line 83 that's coming from our recipe that's uh coming

**[12:47](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=767s)** just at 30 million tokens budget which which is 10,000 times smaller than the actual training. So again we did only for one seed and we have to replay it to make sure this is real so we did it for six uh six seeds and repeated the same experiments and same results every time. So uh next we only tested the blending and the subcolonization not the distillation. So if we try to put our process with distillation with our approach initialization did also had a better start and at

**[13:36](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=816s)** finish it did improve it it is better than the industry standard. So until now we have only experimented with one model so uh let's try this with a second model so which is Quinn. So now again time for the quiz so how do you guys think like will this model which we trained on one family will it holds Quinn or not because it's a total different architecture it's a different normalization different activation function and a different attention function. So what do you guys think will the rule holds or will it breaks? Uh, sorry, the rule hold.

**[14:28](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=868s)** Okay so the the rule hold. So definitely our process did uh compensate uh for the Quinn as well and we were able to get better uh better performance with lower budget training. Uh but the interesting facts is until the second experiment we have only talking about the selection based on the weights, not on the energy. So we did apply the energy as well and replayed all the experiments uh from prior to now and we saw both of them had better performance with energy selection and compensation and rescale. So

**[15:19](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=919s)** previously at the weights it was 18 times and the Pythia is like 18 times better than the random initialization. Now it is like 19 times better. Same thing with Quinn, it performed 23 times better. So it did over perform than our previous experiments. So why this? Why there is a difference of uh uh 19 versus 23? Because both of them has a different uh energy carried across these units. In Pythia the work is more spread so if you discard something so the accuracy definitely falls lower. So that's why we have only like 19 times uh better coverage than the random start.

**[16:09](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=969s)** But in Quinn it is more concentrated to certain uh certain neurons or the layers. So whenever we discarded few of the heads uh which are least important, so still it did not really uh went down to that lower as by here. So here is our final recipe. So you so we select based uh based uh we select the model's energy based on rather than the weights and then we apply repair wherever we need, either it could be a rescale or compensation and we added training layer briefly at 30 million. Again, this is uh uh at a smaller scale. So every everything has a limit. So

**[16:59](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=1019s)** let's also look at the limitation. First thing is the lower budget. We we did pass at the lower budget. So I repeated for uh for few seats to how it looks at a higher budget one billion. So it did tie with the existing uh approaches. Uh so our our our method only wins at lower budget. So whoever want quickly and add a small uh domain knowledge on top of it, so it works. So another thing is we started with a uh smaller model one 1.4 billion. So I repeated with a bigger model uh 6.9 billion. So it it did break at one seed

**[17:51](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=1071s)** uh mainly because of the stacking uh of both compensation and uh rescale. Uh but at least it did work worked out for rest five of the seats. So there is a little bit noise if you are picking a big a big donor and trying to create a small donor. Uh uh and 20 uh as I said in the size, we have knobs, but we did not really dropped or played with all the knobs. We only played with uh only with not like totally removing the layer. So that is one limitation uh currently. So we have to be make making sure we do not drop the whole layer uh altogether. Uh so uh

**[18:42](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=1122s)** now the takeaway is we have a function that take that reads a big model and check which normalization it has and apply either rescale compensation at every unit and uh trimes the model briefly at a lower budget and generate a model. So yep, thanks for your time and everything is out open. You can uh get to the code and replay the experiments if you want to have the checkpoint uh checkpoints. >> I think you mentioned on the norms that you're rescaling. Are these on the architectures that have double norms as well or is it just on the single norm? >> Oh, at this point it's single. Yeah.

**[19:32](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=1172s)** >> Single norm. Have you tried it with double norms, the architectures or not? >> Um no. I mean, uh I tried with all existing models. So uh so no. So the the models which I picked doesn't have that architecture. >> Uh I asked if uh [laughter] I asked if the experiment was tried on the models that have a double norm. So like ROC, for example, >> Okay. >> or things like that. That was a good answer. >> Okay. I will add it to my next experiment. >> Any other questions? Oh, go ahead.

**[20:19](https://www.youtube.com/watch?v=cCpMvZbbPEc&t=1219s)** >> Oh, sorry. >> Oh, yeah. >> Oh, yeah. >> Uh you mentioned um fine tuning on some other things. Can you go and tell a little bit more detail on what exactly you do did with fine tuning or I guess it's there like like what tasks and stuff of like how all that worked or if you learned anything in particular with that? >> Oh Oh Yes. Um So let's take this slide. So this is with the distillation so uh kind of fine tuning. So So without distillation, our model was at 82.2 and after the uh fine tuning distillation, so it went down to 80.
