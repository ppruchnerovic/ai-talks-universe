---
id: ABS_fTs7wbU
title: "Startup Stage: Embodied AI - Kier Storey, Co-founder & CTO, Vsim | Slush 2026"
slug: startup-stage-embodied-ai-kier-storey-co-founder-cto-vsim
conference: slush
conference_name: "Slush"
category: "Business & industry events"
edition: "Slush"
year: 2026
speakers: ["Kier Storey"]
channel: "Slush"
duration_min: 9
published_at: 2026-11-26T12:52:48Z
video_id: ABS_fTs7wbU
url: https://www.youtube.com/watch?v=ABS_fTs7wbU
youtube_url: https://www.youtube.com/watch?v=ABS_fTs7wbU
tags: ["Helsinki", "Finland", "Startup", "Pitching", "Scaleup", "Technology", "Entrepreneur", "VC", "Investor", "Tech", "Festival", "Event", "Conference", "Nordics", "Scandinavia", "Europe", "Venture Capital", "Innovation", "Growth", "Business", "Slush 2026"]
topics: ["Enterprise adoption & strategy", "Multimodal, vision, speech & robotics"]
transcript: true
---

# Startup Stage: Embodied AI - Kier Storey, Co-founder & CTO, Vsim | Slush 2026

**Kier Storey**

`Slush` · `Slush` · `2026` · `9 min`

`#Helsinki` `#Finland` `#Startup` `#Pitching` `#Scaleup` `#Technology` `#Entrepreneur` `#VC` `#Investor` `#Tech` `#Festival` `#Event` `#Conference` `#Nordics` `#Scandinavia` `#Europe` `#Venture Capital` `#Innovation` `#Growth` `#Business` `#Slush 2026`

[Watch the recording](https://www.youtube.com/watch?v=ABS_fTs7wbU) · [Conference site](https://slush.org)

## Description

Kier Storey, co-founder and CTO of Vsim and a former NVIDIA Distinguished Engineer who helped create Isaac Gym, explains why simulation-based robot training stopped scaling. Vsim's simulation technology cuts robot training from days to minutes and narrows the gap between simulation and the real world.

Slush is the most founder-focused event on Earth, delivering actionable company-building advice while bringing together the who’s who in startups and tech.

Slush will be back on Dec 1–2, 2027 in Helsinki, Finland.

Stay in the loop:
slush.org
x.com/slushhq

## Transcript

*1,593 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=6s)** [music] >> Hi, I'm Kia. I'm one of the co-founders of VSim. So, VSim is an AI lab for robotics based in Cambridge in the UK. Built by the team that built essentially the world's most used physics simulator that's used across a broad range of industries including entertainment and robotics in places like Isaac Gym, Isaac Lab, Isaac Sim, Omniverse, Amazon Robotics, Unity Robotics, and probably if you put robotics at the end of a lot of things, it uses this tech that we built. And at at NVIDIA, one of the things that we actually developed was the world's first end-to-end robotics RL framework called Isaac Gym. And this actually set the template, the blueprint essentially

**[0:55](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=55s)** for how robots are trained using reinforcement learning on GPUs. However, as I need to tell I don't need to tell everyone, the robotics adoption wave has arrived. It's here today. We've reached this point where there is critical labor shortage, that needs automation. We have mature hardware. Enterprises are ready to adopt applied robotics and even edge devices are now becoming competent and capable enough to be able to do quite complex things. But software and data scarcity are the bottleneck that is holding us back from generalized robotics. So, if we compare the robotics data sets that are available today that are open with the text data sets, image data sets, and video data sets that have been used to train your favorite LLMs and VLMs, we see there's this enormous gap

**[1:43](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=103s)** between them and we need to bridge this and we view that simulation is one of the key capabilities to do this. Our technology pillars that we develop at VSim are three key things to help push forwards this. So, first is incredibly high fidelity simulation that runs very efficiently us to train huge amounts of data. This high fidelity physics simulation actually models the real world and scales and this is a crucial factor. It's able to scale to arbitrary compute which rains from low low power devices right through to high end data center compute using the maximum amount of compute it can. In Incorporated with this we bring in novel training algorithms which allow us to train in rich virtual worlds to teach foundational skills to robots allowing the robots to then operate safely in the

**[2:30](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=150s)** real world reproducing those capabilities. And to complete the the to complete the process we build rich tools. This tool set allows us to take real world data and use system identification to inversely determine what the actual properties are of the simulation that should lead to the same results we're observing in the real world and this helps us to close the sim to real gap which allows us to train policies that are able to zero shot to real hardware. Our tools are also able to monitor the deployment of the robot to gather telemetry data and performance data to allow us to evaluate whether the performance is up to standard and design new new tasks and training regimes to be able to close those gaps. However even with the technology that we're presenting we hit huge challenges

**[3:19](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=199s)** with foundational models. Put simply it's impossible to pre-train for everything if you're looking at truly general models because simply put we're asking ourselves to train a robot to do things where we want the capabilities that we observe humans to be able to have. If we do train something that has that level of capability what we're going to be faced with is a model that is so large and so complicated that with modern hardware it will take a significant amount of compute to be able to actually inference this and get a result. And this creates two key challenges for deployments all linked to performance and responsiveness. So the very first thing is the fact that these models that are incredibly large will have to produce trajectories over a long horizon. These long horizon trajectories lead to low precision in terms of control simply

**[4:09](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=249s)** because it's not able to do micro adjustments. In addition to that, we introduce new safety challenges because the models themselves are too slow to react to kind of changing environments [snorts] to be able to interact with humans in a way where it can operate safely. And this limits the applications of what we can use general models for. Next button. So with VSim, we're building additional technology to help address this. This is a very big slide with a lot of details, so I'm going to do this very short. Essentially, what we do is we build a technology stack that allows the robot on chip to be able to reconstruct the environment around it in a simulatable space. From this, it's able to work with the data that we're provided from the models to actually predict the outcome of these actions, and it can evaluate

**[4:56](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=296s)** these against the desired outcome to determine that the outcome is what we expect. This is done in real time in super high fidelity, running thousands of parallel simulations to see different possible outcomes that can occur. This allows us to ensure that these models, when they are outside of distribution, actually are producing outcomes that we expect. In addition to this, this system is able to continuously run during actions when the robot is operating. It's able to adjust its expectations and its evaluation based on real world observed data, and that allows it to refine the problem domain and refine its predictions so that it can actually see ahead and detect problems before they occur. This includes situations where a human might cause interactions that might interfere with the robot. And this introduces a huge capability to

**[5:45](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=345s)** help us move forwards towards first deployments. And the reason why this allows us to do this is because it introduces a level of safety and security that allows us to know for certain that when we deploy these robots, they will operate safely, that they won't do things that are detrimental or dangerous. And this is all made possible by the simulation and learning technology we developed to them at at VSim, which has allowed us to basically speed up the training aspects by over a thousand times. introducing the VSim product line. So at the very first product that we've developed is something called VLab. So this is an integrated design, simulation and digital twin tool that allows us to be able to build rich virtual environments that we can test models in and we can train in.

**[6:32](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=392s)** It allows us to take real world data and calibrate a simulation model from real world observations. And this includes not just calibrating the robot, but also calibrating the things that you might be interacting with, tactile sensors, soft materials and all of these things. It allows us to capture demonstrations and then use those to be able to train these skills automatically and allows us to be able to deploy and debug these policies and also monitor the robot as it's performing these actions together, telemetry data and be able to understand exactly what the process is that's leading it to make the decisions that it's making. In VLearn we developed the world's fastest robotics ML framework. Put simply, this is allows you to train models up to a thousand times more efficiently than other systems. And this is hinges on two key elements, incredibly fast high throughput

**[7:21](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=441s)** simulation and extremely high fidelity um high efficiency, sample efficiency learning algorithms. What it allows us to do is to generate the kind of experience that you would get over years of real world uh data capture in seconds using either consumer or data center hardware. And due to the accuracy of the simulation and the system identification described in VLab, it allows us to zero shot these to real hardware. Now VBot brings in continuous monitoring and evaluation potential on the edge for the robot to ensure that the robot operates safely in in the space that it's given. So therefore it can operate outside of distribution in novel, dirty kind of unstructured environments. And this technology also allows it to

**[8:07](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=487s)** learn behaviors and skills on the edge to adapt to things that it hasn't seen before. So rather than just validating the models themselves, it's also able to learn new novel skills using basic skills and adapting them to specialize them for the specific scenario it's faced with. So the use cases for this span from three key things. First is pre-training, robots rapidly learning new skills in simulation, then evaluation, taking those models or those policies that you've trained and testing them in a complex digital twin environment to see how it's going. So as you can see in the middle, we have our robot there. On the left, our robot is learning to walk. On the middle, we have a robot walking around an environment that's run in simulation. And on the right, we have a robot wandering around in our lab interfering with our staff

**[8:55](https://www.youtube.com/watch?v=ABS_fTs7wbU&t=535s)** collecting things, delivering them between team members. All of these run on exactly the same systems and on the actual edge on the robot, it's running the exact same software on edge hardware as we're running in simulation here in the evaluation lab. And that's it. That's essentially what we do in VSim. We build new technology to allow us to train rapidly. Thank you very much. [applause] Okay.
