---
id: pRDOtYgzO4Q
title: "Teaching Robots in the Moment: The Story of GEN-1.5 | Felix Wang | SGLang Summit 2026"
slug: teaching-robots-in-the-moment-the-story-of-gen-1-5-felix
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Felix Wang"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-09T18:33:22Z
video_id: pRDOtYgzO4Q
url: https://www.youtube.com/watch?v=pRDOtYgzO4Q
youtube_url: https://www.youtube.com/watch?v=pRDOtYgzO4Q
tags: []
topics: ["Inference, serving & GPU infra", "Multimodal, vision, speech & robotics", "Training, fine-tuning & model building"]
transcript: true
---

# Teaching Robots in the Moment: The Story of GEN-1.5 | Felix Wang | SGLang Summit 2026

**Felix Wang**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=pRDOtYgzO4Q) · [Conference site](https://www.lmsys.org/)

## Description

Felix Wang tells the story of an experiment at Generalist: could GEN-1.5 learn a new robot task from a short human demonstration? Early fine-tuning runs taught the model to finish tasks, sometimes in ways that departed from the demonstration. During a visit from his parents, Wang tried a different approach. He showed the robot how to open a book and put that demonstration directly into its context.

He shows how the robot responded and explains why Generalist sees the quality and variety of its pretraining data as central to learning new skills on the spot.

Chapters
00:00 Can a robot learn a task in the moment?
01:28 The analogy with prompting GPT-3
03:15 Testing ten short tasks
03:53 Improvisation and following the demonstration
05:03 Trying a demonstration in context
06:22 What changed in the robot’s behavior
09:30 Why pretraining matters
12:17 Robot demos: improvising tools and recovering from mistakes

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*1,989 words · source: supa (en, exact timings)*

**[0:17](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=17s)** Good. Okay everybody. It's time. So it's 1:00. I have 15 minutes and I have a lot to cover, so I might just start on time. Okay. I'm from Generalist. I'm a member of technical staff here. Today I'm going to tell you the story behind Gen 1.5. Gen 1.5 is a robot foundation models we recently released. Yeah, it's pretty cool. I'll show you specifically how [snorts] we discovered the physical prompting capability of Gen 1.5 in this talk. So this is my colleague At 3:00 a.m. testing the model. He showed the robot some behavior of stacking Yeah, he was going crazy at 3:00 a.m.

**[1:22](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=82s)** Probably sleep deprived. But but also this is amazing, right? The model can do something like this. And this is very similar to the experience we had with GPT-3 in the very early days where you give it a prompt such as who wrote Romeo and Juliet and an answer and you ask another question who wrote War and Peace. GPT-3 will be able to tell you it's Leo. And then you could give some other patterns, for example, elephant emoji followed by apple emoji. And then again the GPT-3 will be able to auto complete this. So we are seeing something similar in the robotics space where given some demonstrations in the form of, you know, physical prompts and a foundation model, in this case, our flagship gen 1.5. You can literally just put the prompts in the context window of this foundation

**[2:11](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=131s)** model and the model will pay attention to the prompt, the behavior in the prompt, and start to imitate. And if you swap the prompts with a different behavior, a different demonstration, the model will immediately on the fly adapt to that prompt and generate a different behavior. This is in real time. Nothing is fine tuned. And this model is a frozen model. We don't change the weights. We only swap the prompts. This is what we call physical prompting. So how did we stumble upon physical prompting? So it starts with Andy, our chief scientist and co-founder, asking me, oh, Felix, can we probe the uh few-shot capability of what gen 1.5? And then why is it important? Because

**[3:00](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=180s)** few-shot adaptation is a hallmark of foundation model, which is defined as a large large model that's able to adapt to a wider range of tasks with very few steps of gradients. So towards that goal, we start experimenting. Can we do just 5 minutes of human data? I collect 5 minutes for 10 tasks. They look like this. You open the lid of a jar, you open uh a pouch, you scoop a cube into a bowl, and then you can also remove the vacuum pads for cleaning. And then if you collect 5 minutes data and then do 10 gradient steps on our foundation model, you'll be able to actually roll out the policy on robot just as you witnessed here. It's pretty robust. Okay, 10 gradients work. What about five

**[3:50](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=230s)** gradients? Can we push it further? It turns out yes. The model can learn the task, but now it starts to sometimes solve it its own way. For example, on the left, this is the behavior we taught the robot, which is use one hand. But on the right, sometimes the robot would just use two hands to open the lid. It still does the task but in a different way. So if five gradients work, can one gradient work? And with just one minute of data. In this case, the model no longer follows the demonstration, right? It just does random stuff, but it's reasonable, but it's not what the demonstration tells it to do. So one gradient doesn't always quite work for the task that we try. And what we notice is as we reduce the number of gradient steps we take to fine

**[4:37](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=277s)** tune our foundation model, the success rate of the robot following the prompt starts to drop. And what we observe instead is the this improvisation capability starts to arise, probably because now the model is closer to pre-trained checkpoint. And if, you know, one step doesn't work, how could zero gradient ever possibly work? Which is in context learning. How can we actually land physical prompting? Here enters my parents. So I was It was a Monday, August 3rd. I was working on one step models for a Gen 1.5 blog post. My parents were visiting from China and they wanted to see some robot demos. And then I said fine to them when they text me and then because nothing was working at the time. Nevertheless, I showed them the one step

**[5:25](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=325s)** model results and it was very embarrassing because the robot just wasn't working. Then I think about some bugs that we saw previously, which is when the robot does something bad or makes a mistake, it tends to repeat the mistakes right? It's a bug like this. For example, the the robot is supposed to scoop the blue cube into the ball, but instead it does this nail polishing behavior. And it just keeps doing it. Once it gets into this bad pattern, it just keeps doing it. It 's a bug. Can we turn this bug into a feature? That is, if we somehow put the right behaviors into the context of model, can you try to replicate the right behavior? And at the time I actually just finished implementing several context managers

**[6:14](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=374s)** and I thought maybe I'll YOLO test them in front of my parents. I had very low confidence because prior attempts didn't work at all. Nevertheless, I tried this demonstration of opening a book and it just worked. Wow. And that was the first in context success I've ever had in my life just from a pre-training base without

**[7:01](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=421s)** any task specific fine tuning. And I entered the state of ecstasy just like my colleagues I showed you earlier in the slide deck. And I asked my parents to sit in the corner and wait for me to try a couple more experiments. And I tried this twisting lid off experiment. This is literally me just putting demonstration in the context of the language model. Another language model, sorry, the robot foundation model. And then I tried removing the vacuum pads. And that from the robot camera view,

**[8:12](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=492s)** actually you can see me were clearly that I'm clearly I was in disbelief. I couldn't I couldn't believe my eyes, right? And you can see my parents in the corner waiting for me. They actually been waiting for me for an hour. So an hour passed and parents gently reminded me that they were still in the room and they would like to go home and sleep. And I happened to broke the robot hand and a few moments later, so we went back home. But that night I just couldn't sleep at all because I couldn't understand how it could work. It's we never trained for prompting capability and just emerged out of blue. Uh but nonetheless it was a really good day for robotics. So I want to go back to this slide and explain why this is amazing result.

**[9:00](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=540s)** Because we actually never trained model to pay attention to the prompts. The model was only pre-trained on massive amounts of data and what I show you is literally just put some behavior into its context window. And I I thought that was just an coincidence. So the next morning when I was able to replicate the results in front of my colleagues, I just immediately fell on my knees and I started to pray for the gods to the gods because I wasn't hallucinating. This is actually real material progress in robotics. So why does prompting could ever work? We noticed that in pre-training the data is quite cyclical. That is the data collectors they collect one behavior, it tends to repeat that same behaviors. And if you actually collect internet scale physical interaction data, the

**[9:49](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=589s)** model will learn this pattern that is if it sees one behavior, chances are it should repeat that same behavior. So this emergence really comes from putting pre-training as a first-class citizen. And towards that goal we have manufactured thousands of data collectors in this the form of robot hands, uh the the data hands actually. And then we ship them to the entire world and then collect data, high quality data, and store them in the SD cards of those cameras. And then we ship the SD cards back and then upload them in parallel. Thousands of those SD cards upload videos in parallel in this uh custom built uh data uploader.

**[10:35](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=635s)** And then so far we accumulated more than 1 million hours of human data, high quality human data with very accurate action labels. And then we have since continued our hero pre-training round over eight months continuously with that amount of data. And the result is amazing. That is across the different generations of foundation models, as we increase the pre-trained data size and diversity we start to notice that the amount of post-trained data you need decreases dramatically. And we're at Gen 1.5 right now and that tiny dot represents just a single demonstration that you can use to prompt your model. And this is where we are right now. We believe we have entered the GPT-3

**[11:25](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=685s)** moment era for robotics. And if you look at the language model journey, right? Um you have GPT-3 and then you will have GPT-3.5 after the instruction fine tuning and RL RLHF and then ChatGPT and then GPT-4. Um that's an incredible fun journey for language people. And if you missed up that opportunity to experience that, this is the time for you. In robotics, we're going through the same progress, same journey right now. We're learning so much from the language space and we're trying to replicate their progress, their stages right now in this moment in history. There are many parallels to LLMs, but there are also differences. So if you if you want to experience this journey from GPT-3 to GPT-4 come join us. And this is uh

**[12:15](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=735s)** our league. I think I still have three minutes, so I might show you some uh extra robot videos that might be fun. So our Gen 1.5 model demonstrates a lot of improvisational intelligence. So in this examples, we taught it to sweep this blue cube into the bowl. And it's able to actually try a different strategy. For example, instead of giving it a brush, if we give it like a trash can, it will sometimes just pick up the blue ball and put it in this trash dust pan and then use that as a tool instead of the brush to complete the task. And sometimes even uses the ball to sort of scrape to push the cube into the dust pan to complete the task. All of these come from pre-training.

**[13:02](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=782s)** We never scripted anything. And then if you give it a banana rather than a brush, we'll use the banana as a brush to sweep the cube into the bowl. Some other examples, it tries to pick up the LEGO cube, but then the LEGO gets stuck and then uh out of its own on its own it tries to recover by just nudging that cube out of the the stuck um LEGO block out. And then this is another case where it learns to first move remove the piece of paper before the ball, you know, is able to for the robot to put the cube in. We have lots of lots of these kind of examples and we're only starting. Yeah. So with that, I would like to um maybe answer a few questions if you may.

**[13:54](https://www.youtube.com/watch?v=pRDOtYgzO4Q&t=834s)** >> We do have Q and A session.
