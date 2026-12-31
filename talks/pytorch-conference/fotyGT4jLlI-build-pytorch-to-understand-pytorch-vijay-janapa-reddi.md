---
id: fotyGT4jLlI
title: "Build PyTorch to Understand PyTorch - Vijay Janapa Reddi & Andrea Mattia Garavagno"
slug: build-pytorch-to-understand-pytorch-vijay-janapa-reddi
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Vijay Janapa Reddi", "Andrea Mattia Garavagno"]
channel: "PyTorch Foundation"
duration_min: 21
published_at: 2026-04-20T20:23:38Z
video_id: fotyGT4jLlI
url: https://www.youtube.com/watch?v=fotyGT4jLlI
youtube_url: https://www.youtube.com/watch?v=fotyGT4jLlI
tags: []
topics: ["Training, fine-tuning & model building"]
transcript: true
---

# Build PyTorch to Understand PyTorch - Vijay Janapa Reddi & Andrea Mattia Garavagno

**Vijay Janapa Reddi, Andrea Mattia Garavagno**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `21 min`

[Watch the recording](https://www.youtube.com/watch?v=fotyGT4jLlI) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Build PyTorch to Understand PyTorch - Vijay Janapa Reddi, Harvard University; Andrea Mattia Garavagno, University of Genoa

PyTorch's success depends on more than users—it needs engineers who understand what's inside. Engineers who can debug framework issues, optimize at the systems level, contribute upstream, and build what comes next. But ML education today produces practitioners who call APIs without understanding them. They train models without knowing why Adam needs 3× the memory of SGD, or what happens when they call loss.backward().

TinyTorch is a 20-module open-source curriculum that closes this gap. Students construct PyTorch's core components—tensors, autograd, optimizers, CNNs, transformers—in pure Python, building a complete framework where every operation is code they wrote. By the final module, they don't just use PyTorch; they understand how to build it.

The curriculum uses progressive disclosure, systems-first profiling from Module 01, and build-to-validate milestones—recreating ML breakthroughs from Perceptron (1958) through Transformers (2017), culminating in MLPerf-style benchmarking.

TinyTorch is how we grow the next generation of PyTorch contributors and the engineers who will build what comes after.

Open source: mlsysbook.ai/tinytorch

## Transcript

*2,457 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=fotyGT4jLlI&t=0s)** Hello everyone. I'm Andrea Mattei Garavagno from the University of Genoa in Italy and I'm here to present build PyTorch to understand PyTorch. But before starting, there is a little story. In theory, we should present this together with Professor Vijay Janapa Reddy, which is the inventor of this uh project. But unfortunately, there were some issues and so we thought, "Okay, you can pre-record a video. I can just play it and then talk after you." Then, this morning I discovered that there was no video at all. So, you have

**[0:49](https://www.youtube.com/watch?v=fotyGT4jLlI&t=49s)** to stick with me. I'm sorry, guys. But uh besides that, now I can start telling you about Tiny Torch. Tiny Torch is an educational project that lets you build your own ML framework from scratch, line by line. This is the philosophy. Don't import, build it. Because, as you know, traditional ML education teaches you how to combine together pre-baked layers, you do your own training scripts and you're done. You have your ML application. That's I mean, easy. Or easier than building your own layers from scratch and doing your own training

**[1:40](https://www.youtube.com/watch?v=fotyGT4jLlI&t=100s)** receipts. And by doing this, you create a near irreversible understanding that at this time is critically needed cuz the electricity consumption by region from data centers is expected to ramp up by a lot in the next 4 years. So, we have to do something about this. Or at least, if we would don't do anything, we are projected to pay the highest bill. But if we teach new generation how to build ML framework from scratch, we let them know all the tiny nasty details of ML. And maybe we can try to lower our projection and pay a lower bill.

**[2:29](https://www.youtube.com/watch?v=fotyGT4jLlI&t=149s)** And that's the aim of this presentation and of this effort by Professor Janapureddy. And we do this while recreating ML history through milestone, starting from the first Frank Rosenblatt neural network, going through CNN, attention transformers up to MLPerf benchmarks, so that we take the whole ML history in this project. And we do this while using PyTorch syntax, so that you can have a smooth transition from an educational framework to a production-grade framework. You are not wasting your time by doing this. The learning path is a divided in four

**[3:21](https://www.youtube.com/watch?v=fotyGT4jLlI&t=201s)** progressive tiers. We start from the foundations, where we build the tensor class, our own autograd, the layers, and the training loops. Then, we move on with the architecture tier, where we focus on convolutional neural networks attention transformers and generative pre-trained transformers. And after that, we start thinking about optimizing things. We learn how to measure, how to profile workloads. And then we start to act. We reduce the memory consumption, the computational consumption, and we go on and we conclude this path with

**[4:08](https://www.youtube.com/watch?v=fotyGT4jLlI&t=248s)** a torch Olympic, which is a capstone project that in my opinion is perfect for ending a semester of teaching. So that you can have your end there after this. And this is for everyone. No No machine learning experience is required. Just a little bit of Python and linear algebra. And this can be for students who are willing to go in deep into the rabbit hole of what under the hood of machine learning. And it is also for instructors who maybe want to transition in a to a new way of teaching ML systems. And also for self-learners seeking to a career change. So,

**[4:57](https://www.youtube.com/watch?v=fotyGT4jLlI&t=297s)** without further ado, let's dive ahead into tiny torch. The workflow is this. You install your application and you set up with a few common CLI commands and then you start progressing in your journey, which is divided into modules. You do some modules and after some time you approach a milestone, an historical milestone, and you run through it recreating ML history from scratch. And then you repeat the process. You iterate over and over until you reach the capstone project. And as you can see, the installation is easy. You just have to copy-paste a

**[5:45](https://www.youtube.com/watch?v=fotyGT4jLlI&t=345s)** bunch of commands in your CLI. And we support Mac OS, Linux, Windows. So, there is plenty. And then, after running those commands, you get this nice CLI screen where there are a bunch of commands suggested. We can, for example, start a module, look at the system health because you can break things, and that happens. And we can have a just a look at the status of your progress. So, let's try to do this. We run Tito module status. And after a while, we see that there is a list of modules. There are 20 modules.

**[6:34](https://www.youtube.com/watch?v=fotyGT4jLlI&t=394s)** We also have a nice progress bar, which is void right now because we have just started. And we see that the first module, the tensor module, is ready to be start. So, we can go ahead and run Tito module start 01 to get into our first module. Here is the command. And after some time, we see that a lot of stuff happens. And after that, a Jupyter notebook is started on your browser. So, we can have a look at this. Every notebook starts with an introduction that states what you are

**[7:24](https://www.youtube.com/watch?v=fotyGT4jLlI&t=444s)** going to do and give you the basics to uh face those this module. And after the textual introduction, we have the code, the actual code. We give a code skeleton to guide you through the development of the ML framework. And as you can see in the first module, we are implementing the tensor class, which is the foundation that is needed everywhere. And there are some methods of this class like the addition, which is already done because come on, you're not interested in doing addition with tensor. But maybe you are interested in doing matrix multiplication,

**[8:13](https://www.youtube.com/watch?v=fotyGT4jLlI&t=493s)** in developing your own algorithm to perform matrix multiplication. And that's what you have to do. Here there are some comments that guide you through the process. So there is some suggestion, there is the approach, and then you can start typing. And there are also some unit tests so that after you have write so you have wrote some code, you can check if it is good. And if it is bad, you can change something, check again, and continue until you pass all the unit test and you can proceed. Anyway, this is just an example of method that you don't just have to

**[9:00](https://www.youtube.com/watch?v=fotyGT4jLlI&t=540s)** do matrix multiplication. You also have to do other stuff in every notebook. And after you complete your notebook, you can type title module complete. And you can see that all the running all the unit test are run to check your solution. And if your solution is good, it is exported to the real code base, the code base you are building. And after that, we do some integration testing so that we check that everything works well. And if it is the case, we update the progress bar. And after this, congratulation, you have completed your first module.

**[9:50](https://www.youtube.com/watch?v=fotyGT4jLlI&t=590s)** And you can also share your progress with the community. And compare in this little rotating globe. And as you can see, we are almost at 700 members. And consider that Tiny Torch launched in late December. So, in my opinion, this this is a good start. And after running into some modules, we meet the first milestone. So, if we type tito module status again, we can see that some something changed. For example, the progress bar is not void anymore.

**[10:38](https://www.youtube.com/watch?v=fotyGT4jLlI&t=638s)** And we have completed the first three modules. So, we unlocked two milestones. And we can proceed to run the first one. Milestone are prompt experience where your code is used to recreate ML history. So, in this case, we are using the code you developed in the first three modules to reproduce Frank Rosenblatt neural network. Here we have two clusters of points which are clearly linearly separable, and we want to classify them with a neural network. This is the architecture

**[11:24](https://www.youtube.com/watch?v=fotyGT4jLlI&t=684s)** by setting weights randomly. And as you see, we got really lucky because 90% of the case we guessed the right class of the point. But this is just by chance. There is no learning here, just forward propagation with random setting. And these are the weights that have been used. And as you can see, here there is the diagnosis. You have been lucky. And we suggest you after this to run this script multiple times because the random seed is not fixed. So every time you get a different outcome. And uh at the end you can always share your progress with your

**[12:14](https://www.youtube.com/watch?v=fotyGT4jLlI&t=734s)** mates. And these are This is just the beginnings. Those are just the basics. We There is a clear progress. Then we implement autograd, layers, training loops. We move on. We do convolutional networks. Attention layer, transformer, GPTs. So we arrive up to the state of the art for education at least. And then we move further by start profiling things, applying quantization, acceleration techniques. And we end, as I told you before, with a project. So here are some highlights from our demo

**[13:00](https://www.youtube.com/watch?v=fotyGT4jLlI&t=780s)** For example, here from the GPTs notebook, we have the forward pass to implement, which is something maybe you are interested in. And in the related milestone, your code will be used to build a small GPT able to reverse text sequences, which is something remarkable for an educational project in my opinion. It's not easy to reverse sequence with small GPTs. And you are doing all of these with your own code that you have built. And then we can also have another look at the MLPerf notebook in which we have

**[13:50](https://www.youtube.com/watch?v=fotyGT4jLlI&t=830s)** to update the KV cache in this case, which is another hot topic. And by doing this, you can speed up 11 times the execution of your small GPT. In the case of GPT-2, the KV cache was just 1% of model size. So, this is a a good trade-off that most everyone is willing to accept for this. And you are doing this with your code. I want to stress this concept. So, the key takeaway of TinyTorch are that this is an educational framework for building better ML system because we want to pay lower electricity

**[14:42](https://www.youtube.com/watch?v=fotyGT4jLlI&t=882s)** bills, not higher. And we do this while using PyTorch syntax so so that you can have a smooth transition to a production grade framework. So, here I have a call for action for you. As you saw before, a lot of people is using ML framework to build their application, but very few are actually building ML frameworks. So, I want to you to try to transition from the group on the left to the group on the right while trying TinyTorch. Also because you guys are using a tiny torch every day, so you know it very well and you can give us

**[15:32](https://www.youtube.com/watch?v=fotyGT4jLlI&t=932s)** really valuable feedback. And also, maybe you can try to catch some bugs that are always there, of course. This is just a preview. It it hasn't been tested in classroom yet. We plan to test it in the next winter semester. So, there is plenty of time you can engage. It's also you can contribute. It's open source. You can contribute to the GitHub. Every PR is welcome. So please take a look at it. But, we are not done yet. Here there is more than tiny torch. Tiny torch is just a small part of a larger ecosystem where we have the machine learning system textbook from Professor Vijay Janapa Reddy

**[16:21](https://www.youtube.com/watch?v=fotyGT4jLlI&t=981s)** who which contains all the ML theory needed in tiny torch. So, it can be paired well and this is all open source. You can find it on a GitHub. And we have also hardware kits for physical AI for people who want to join the community. There is a a community online doing a lot of fancy projects and showcasing them online with us. Here there is also a QR code that you can scan to access all these resources. So, please take some time to do it. And and this is because it's not just about

**[17:10](https://www.youtube.com/watch?v=fotyGT4jLlI&t=1030s)** energy efficiency. It's not just about lowering our electricity bills. There is more. There is also reliability. There is also scaling. Cuz right now we have these amazing stuff in our hands and we're trying to see what are the limits, what we can do with this. So we are rushing to build applications. But no one is caring about reliability, about scaling. So we are in a situation where we need new expertise. We need people that knows not only to build AI application, but also how it works under the woods.

**[17:58](https://www.youtube.com/watch?v=fotyGT4jLlI&t=1078s)** Also hardware, also system engineering. We need a lot of knowledge. Knowledge that can be uh used by an AI engineer. We are trying to push AI engineering. Something similar has been done in the past by the NATO alliance with this science committee in 1968. They had the same problem in the past. There was a digital electronic coming out. Programmable logic. You could do a lot of new stuff and everyone was rushing doing new application of that, but without worrying about reliability,

**[18:47](https://www.youtube.com/watch?v=fotyGT4jLlI&t=1127s)** about efficiency, about scaling, just trying to have the next good product. So the NATO alliance asked for an effort to make new professionals, new professionals able to build reliable, efficient, and scalable systems. And this is how software engineering was born. And with the all of these material, we are trying to do with the same thing. We are trying to promoting the AI engineer. So, if you want to help us to get involved, a QR code is always available in the slide. So, you can

**[19:35](https://www.youtube.com/watch?v=fotyGT4jLlI&t=1175s)** scan it. And here there are some highlights of the community. As I was saying to you before, we do applied AI workshop to help educator teach ML using our material. And specifically, we do it in the global south. We also disseminate tinyML kits to university to help new professionals. And we do show and tell where we welcome everyone to talk about their new ML project that they have developed thanks to these material.

**[20:23](https://www.youtube.com/watch?v=fotyGT4jLlI&t=1223s)** So, there is a QR code for everything, but also everything is linked. You can reach from the other websites all these material. And the community is going going fast. As you can see, we reached more than 20K stars on GitHub. So, we are very happy about this. And now that's that's up to you. If you guys want to to help us, you can do that in many way. So, thank you very much for your attention. That's all from my part.
