---
id: Zv_EYIuSjNE
title: "Scaling On-Device AI from Research to Real-World Hardware... - M. Hiramori & T. Masui, Mitsubishi"
slug: scaling-on-device-ai-from-research-to-real-world-hardware-m
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: ["M. Hiramori", "T. Masui"]
channel: "PyTorch Foundation"
duration_min: 18
published_at: 2026-12-14T00:13:32Z
video_id: Zv_EYIuSjNE
url: https://www.youtube.com/watch?v=Zv_EYIuSjNE
youtube_url: https://www.youtube.com/watch?v=Zv_EYIuSjNE
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Scaling On-Device AI from Research to Real-World Hardware... - M. Hiramori & T. Masui, Mitsubishi

**M. Hiramori, T. Masui**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `18 min`

[Watch the recording](https://www.youtube.com/watch?v=Zv_EYIuSjNE) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Scaling On-Device AI from Research to Real-World Hardware with ExecuTorch - Masahiro Hiramori, Head Engineer, Mitsubishi Electric & Tsubasa Masui, Senior Manager, Mitsubishi Electric

Deploying AI across the physical world—from factory automation and robotics to HVAC and social infrastructure—requires running models directly on diverse edge devices with tight hardware constraints.

In this keynote, we will share how we bring a PyTorch research model to real-world edge hardware using ExecuTorch. We will cover the practical hurdles in model conversion and on-device memory optimization, why scaling the iterative optimization loop across models, hardware, and teams is the real bottleneck, and how a lightweight remote execution tool can streamline on-device evaluation for both engineering teams and safer agentic optimization workflows.

## Transcript

*2,278 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=0s)** Uh thank you for the introduction. Um hello everyone. I'm Tsubasa Masui from uh the open source program office or OSPo at Mitsubishi Electric. Uh thank you for having us uh on the keynote stage at the PyTorch Japan. Uh our OSPo uh drives cross-divisional collaboration inside Mitsubishi Electric and co-creation with external open source communities. We use open source to move our business forward. In the past part of this talk, uh in the first part of this talk, I will explain why Mitsubishi Electric, a company building a physical world device at scale, focuses on on-device AI and PyTorch. In the second part, our PyTorch ambassador uh Masahiro Hiramori will walk you through what happened when we

**[0:49](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=49s)** uh took a real research model and deployed it onto edge hardware. Mitsubishi Electric builds a wide range of equipment that powers the physical world. Our products span HVAC and building systems, factory automation and robotics, power grids, rail, data centers, and even space and defense. Today, uh we combine our manufacturing expertise in physical AI with state-of-art uh general purpose AI to put intelligence inside the equipment itself. Factory machines and robots make split second control decision on site. Data center cooling systems tune themselves in real world uh real time. That is the future we are building.

**[1:42](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=102s)** Putting AI into our equipment makes on-device inference a standard uh requirements across our products. This creates a major engineering hurdle for a a diversified manufacturer like us. Our products range from factory and robots to air conditioners and social infrastructure. Then, uh they run on different CPUs, GPUs, and NPUs. They use different operating systems and face tightly memory and power budgets. If each business units builds its own custom inference stack from scratch, we end up with silos and reinvented wheels. Under that model, uh we cannot Oh, sorry. Uh we cannot bring uh

**[2:32](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=152s)** fast-moving AI advances to our products quickly enough. How do we scale cutting-edge AI research across such a wide spectrum of hardware? That question sits at the center of our OSPOs missions, validating open, shared foundation ahead of our business units. To solve this, we focus on the PyTorch ecosystem as our open foundation. Three reasons drives that choice. First, PyTorch connects research to production with minimal friction. Because researchers worldwide built on PyTorch, adopting it lowers the barriers to collaborating with external partners and bringing new models to our business

**[3:20](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=200s)** units. Second, ExecuteTorch gives us portability across a diverse edge hardware. Active development in PyTorch community let us target a wide range of CPUs, GPUs, NPUs, and operating systems from a single PyTorch workflow. That matches our product diversity. Third, uh open source co-creation aligns with our core values at Mitsubishi Electric. Be bold, uh where we test ideas fast and learn from failure. And co-create, where we welcome diverse uh perspectives to solve hard uh problems together. We do not trick open as passive consumers. We test it fast on individual use cases, bring real

**[4:09](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=249s)** hardware challenges and solutions back to the community and build shared standards together. Doing so, uh strengthen both the ecosystem and our own products. Now, I will hand it over to Masahiro Hiramori, our PyTorch ambassador. Uh he will share our hands-on experience uh taking a research model onto real hardware with ExecuTorch and the bottleneck we uncovered along the way. Uh Masahiro, over to you. >> Thank you, Tsubasa. So, hello everyone. My name is Masahiro Hiramori. So now, let's uh look at the engineering side. So, what happens when we uh take a research model and try to run it on the real edge hardware?

**[4:56](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=296s)** [snorts] So, real uh research models do not do not run always run on hardware right away. So, today I will cover three topics. The first, uh real conversion stopped. And second, how we cut memory on the device. And third, the real bottleneck we found in this work and the tool we built to fix it. So, imagine you are in a factory floor and you want to inspect uh one machine by sound. But uh there are a lot of machines around you and people are talking each other. So, all these sounds mix together. So, to solve this, our research team at ML, Mitsubishi Electric

**[5:44](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=344s)** Research Laboratory built TAS, uh which short for Task Aware Unified Sound Separation and released it as open source. So, it it's uh you you give it a prompt for the types of sound uh such as sound effect or speech or music, and model can separate multiple sounds from the mix at the same time. So you don't need a mod uh you don't need a different model for each of the task or use case. You you you just need one model. And we we want to run tasks on the device, not in the clouds. That's because in the factory, we need low latency and we also need uh need to protect audio data and privacy.

**[6:33](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=393s)** And the system have to keep running even when the network is unstable. So running locally on the device solves all three. So to run tasks on the device, we chose ExecuTorch for three reasons. First, tasks built task is built on type on PyTorch and ExecuTorch is part of the PyTorch core. And the second, it runs from desktop desktop class PCs down to microcontrollers, which matches our broad range of range of uh product. And third, it is under uh it is uh hosted by the PyTorch Foundation, so we can contribute directly. So putting a research model on a real

**[7:25](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=445s)** hardware has three main stages. First, convert the model uh convert a PyTorch model to ExecuTorch. And second, optimize it for the uh target hard hardware. And third, scale the loop. That means repeat this across devices and teams. So let's start with uh stage one conversion. As you can see on the slide, task turns uh audio waveform into frequency data using STFT. And next, the model creates a mask to select the target sound. And then we apply that mask to and and use inverse to turn it back to the waveform. So when we tried to convert this pipeline as is,

**[8:17](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=497s)** uh but the ExecuTorch export stopped at the very first stage, STFT. That that that because uh STFT creates uh complex number operations and the mask and inverse STFT stage used use them too. So ExecuTorch could not convert complex number operations. So we we changed the inputs and output boundary for the model. We split the convert uh we split the uh complex inputs into two real tensors, the real part and the imaginary part. And the model returns the mask as uh real tensors, not not the complex numbers. So outside the model, we apply

**[9:05](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=545s)** that mask and convert it back to uh waveform. So with uh complex operations outside, the conversion succeeded. And we we run it on the device and the output matched to the original PyTorch model. So stage one was complete and we we we did not stop at this workaround. We reported this issue to the ExecuTorch project and trying to improve the complex ops uh support in the upstream ExecuTorch. So with conversion working on the device, so let's move to the stage two, optimizing for the real hardware targets.

**[9:54](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=594s)** So our first target was NVIDIA Jetson Orin Nano with 8 gigabytes of unified memory. So the CPU and GPU share the share the same memory and we use we run tasks on the GPU using the exact torch CUDA backend. So because this uh board runs other audio apps, so task must have have to give enough room for other apps. So look at the chart on the right. So uh loading the model takes only about 240 megabytes, but during the inference, baseline peak memory usage is goes up to about 2.7 gigabytes. So that's one third of the uh that's one third of the board

**[10:45](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=645s)** for one model. That's that's too large. So we first profiled the model and we examined that the attention they are created huge intermediate tensors all at once. So we split the attention queries into smaller chunks of 128 rows. Look at the orange bar. Memory usage dropped to about 1.4 gigabytes. That's one change cut memory nearly in half. So next, task separates three sounds and the baseline runs all three at once. So our uh our second change was we processed them one by one. Look at the

**[11:34](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=694s)** second orange bar. The memory usage dropped to under one gigabyte. And third, we turned on CUDA memory planning to use free buffer instead of allocating new blocks. And look at the green bars. The memory usage drops to 760 megabytes. So it means leaving plenty of room for other apps on the eight gigabytes of board. So from about 2.7 gigabytes to down down to about 760 megabytes. So which is 73% reduction. So, this this makes the model slower or hard to quality. So, we checked the speed

**[12:22](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=742s)** using real real-time factor or RTF, which is model run time divided by audio length. For a 6 second audio clip, RTF was about 0.23 before optimization and still about 0.23. And that's about uh four times faster than real time. Meaning [snorts] uh which is uh which meets our low latency goal. And the waveform for all three separates sounds matched. So, stage one is completed and stage two is done. So, now stage three, scaling this optimization [snorts] loop for each uh teams and each devices. So, let's step back from TAS and look at

**[13:12](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=792s)** the bigger lesson. So, what we actually did was uh repeat an optimization loop, which means edit the model and convert it again for the target and measure memory and speed on the actual edge device and use those numbers to pick the next change. So, in other words, converting a model is not the starting it it it's not the finish line. It's just the starting line. And this loop does not end with one device because with Mitsubishi Electric ships many products on many kind of hardware. So, each device had different memory and and speed limit. So, what worked on

**[14:04](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=844s)** Oring Nano may not work the same way on another device. So, we always have to measure on real hardware. And also one device often runs several models and different teams builds them at the same time. So we have to run this loop for each model and each device while many engineers share the same test board. And here we find a real bottleneck. To test one change on a shared uh test board, you have to do many manual tasks. Find a free board, copy the model and input data to the board and run the test and get the result back to your PC and analyze them. So as we repeat this loop,

**[14:53](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=893s)** this manual work slows us down. So that that's why we built a lightweight library called ETRPC, which stands for Executables Remote Procedure Call. So ETRPC lets you control Executables object on a remote Linux device right from your local Python code. So on on the left is a normal Python code running Executables on your PC, on on your local PC. And on the right is the same code using ETRPC running Executable models on your uh real edge hardware from your local PC. So look look at the both sides. Only the highlighted line changes. So on the right, you your Python call goes over

**[15:41](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=941s)** gRPC to a server on the edge hardware and run real and run it on real hardware. So and once you start the server on the device, anyone can anyone on the team can use that that same board from the from their own PC whenever they want. And one Python script sends the model and input data to the device and return the output and and also pick memory usage and latency and also ET dumps. [snorts] And this this is not just for people. It's also helps AI agents to optimize models. Every time a agent edits the model,

**[16:31](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=991s)** ETRPC runs it on the on the remote Linux uh device and return peak memory and latency. So which means the AI agents never log in to the real hardware. So you don't have to give a SSH access to the agent, so it's it's and the agent gets only the evaluation tool. So that means that that separates device management from the model testing. So the AI agents can run this uh optimization loop more safely. So we are planning to open source it. So to to wrap up, today we covered tasks for ExecuTorch. We cut it memory by 73% at the same speed without uh quality

**[17:22](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=1042s)** loss. And we found the real bottleneck it and the that that is scaling the optimization loop on real hardwares. In on-device AI, every device and use case has defined memory and latency limits. When we share lessons and tools from the field, we can find common problems in on-device deployments and solve them together. [snorts] At Mitsubishi Electric, we will keep sharing what we learn. That includes uh our benchmark results, tools like ExecuTorch, and upstream improvements to ExecuTorch, so anyone in the community can use them. So we we we would love to hear what problems you hit on your hardware and what you tried. So let's build the

**[18:12](https://www.youtube.com/watch?v=Zv_EYIuSjNE&t=1092s)** future of on-device AI together here in the PyTorch community. So thank you very much. [applause]
