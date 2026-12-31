---
id: 3mrDdqLwbdk
title: "Hardware-Aware AI: Building Agentic Systems from Cloud to Edge with... - Kavya Sri Chennoju"
slug: hardware-aware-ai-building-agentic-systems-from-cloud-to
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Kavya Sri Chennoju"]
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-11-12T15:40:18Z
video_id: 3mrDdqLwbdk
url: https://www.youtube.com/watch?v=3mrDdqLwbdk
youtube_url: https://www.youtube.com/watch?v=3mrDdqLwbdk
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Hardware-Aware AI: Building Agentic Systems from Cloud to Edge with... - Kavya Sri Chennoju

**Kavya Sri Chennoju**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=3mrDdqLwbdk) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Hardware-Aware AI: Building Agentic Systems from Cloud to Edge with PyTorch, ExecuTorch - Kavya Sri Chennoju

Large language models have transformed how developers build AI applications but the next generation of systems won't live in the cloud. They'll interact with robots, sensors, cameras, industrial equipment, and edge devices, requiring a new approach for connecting AI with the physical world.
This session explores building hardware-aware AI applications with the PyTorch ecosystem, covering how PyTorch powers model development, ExecuTorch enables efficient on-device inference, vLLM delivers scalable LLM serving, and Arm Device Connect enables AI applications to discover, understand, and interact with heterogeneous hardware.
Using a live end-to-end cloud-to-edge workflow, we'll show how foundation models reason about tasks, invoke edge models, retrieve live sensor data, and coordinate physical devices without bespoke integrations for every deployment.
Attendees will learn to architect AI applications spanning cloud, edge, and embedded systems, and learn why hardware-aware AI is the next frontier for the PyTorch ecosystem.

******************
_In order to facilitate networking and business relationships at the event, you may choose to visit a third party’s booth or access sponsored content. You are never required to visit third party booths or to access sponsored content. When visiting a booth or participating in sponsored activities, the third party will receive some of your registration data. This data includes your first name, last name, title, company, address, email, standard demographics questions (i.e. job function, industry), and details about the sponsored content or resources you interacted with. If you choose to interact with a booth or access sponsored content, you are explicitly consenting to receipt and use of such data by the third-party recipients, which will be subject to their own privacy policies._

## Transcript

*2,647 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=0s)** Good afternoon everyone. I'm Kavya Chinaraju, AI engineer at Arm. Uh my work at Arm focuses on building reliable and efficient agentic AI solutions for the physical world. Solutions that let agents to uh observe what's happening, reason on the observations, and take real action on physical devices. A big part of that work is bridging communication gap between agents and devices. Helping agents uh a by providing a safe and reliable way to discover and operate on heterogeneous devices. Today, my talk focuses on exactly this, connecting PyTorch-powered AI agents to the physical world.

**[0:50](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=50s)** PyTorch provides building blocks for reasoning and on-device intelligence. The VL LM serves language models uh that help with planning and reasoning. While ExecuTorch brings PyTorch intelligence onto mobile, edge, and embedded devices. Arm works closely with the PyTorch ecosystem to make sure the PyTorch applications just works on Arm. Our collaboration with ExecuTorch helps developers to bring any PyTorch model and run them efficiently on Arm. But running models efficiently on hardware is one part of the story. As agents are moving uh from just generating predictions to taking real action in the physical world,

**[1:38](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=98s)** they need a safe, secure, and scalable way to operate and discover the uh ubiquitous hardware that they have access to. Device Connect provides exactly this. A common interface for AI agents and the physical devices. To see how PyTorch ecosystem and device connect can carry out real world tasks using using real physical devices, let's walk through an example. Let's consider an electronics assembly line. Um, where we have an AI agent that's given a target reference board and it needs to

**[2:27](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=147s)** understand the hardware that's available for it, understand its capabilities, and then plan and operate these robot arms. It also needs to take feedback from the camera that's overseeing the process. There are three main components at play here. One, the VLM model that is powering the AI agent to perform the reasoning and planning. And the executor model that runs visual perception closer to where camera is, detecting the frame, and checking if there is any meaningful feedback it can provide to the AI agent. And third is the arm device connect which provides discovery and control capabilities to the AI agent to operate on these

**[3:15](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=195s)** devices. One may ask, why do we need device connect at all? Why can't the AI agent use device SDKs to directly operate on them? Let's look at the problem a little bit closer to understand the why we designed and built device connect. Let's say we have two robot arms, one from vendor A and the other from vendor B, and we have a camera from vendor C. And we want an AI agent to coordinate all these three devices. First, the AI agent needs to read user manual for robot arm A, and then go to robot arm B, and then to the camera. Uh, and then we pop some custom integrations to make them work. What if we bring in a new device?

**[4:05](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=245s)** Then the AI agent needs to repeat the process for the new device and the previous integrations may not even hold up. What if we scale this to hundreds of devices, which is the case with autonomous factories? The the integration becomes quite complex and at this point the agent will start questioning its own life choices. So, this emphasizes the fact that the devices needs a common interface to expose their identity capabilities and the events that they emit. Now, let's look at it from a different point of view. What if we bring in a new agent? Say a maintenance agent to monitor the health of all the devices the assembly agent needs to operate on.

**[4:52](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=292s)** The key here is not to let every new agent rediscover how to connect with these devices. So, along with providing devices a common interface to expose capabilities, Device Connect also provides a consistent way for them to get answers to these questions. Essentially, Device Connect acts as a lingua franca between agents and devices. Thereby reducing the integration cost from n times m to n plus m, where n is the number of agents and m is the number of devices. This greatly reduces the token overhead that's caused due to the custom integrations that the agent have to do and um

**[5:41](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=341s)** reduces the custom glue code the teams have to maintain. Less custom code that implies fewer bugs and fewer moments where teams can say, "Hey, this worked yesterday." Which is very common with physical AI use cases. By improving the build and deploy life cycle of teams and partners, Device Connect aims to accelerate time to market for these uh AI-powered hardware solutions. Uh now, let's dive into the technical details of Device Connect. Device Connect is shipped as three pip-installable packages. Uh on the left is Device Connect Edge that lets you author a Device Connect

**[6:28](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=388s)** driver that is a process that lives on the device which exposes the capabilities and events of the devices to the agent. Um the function of uh that the device can do is exposed to an agent by declaring with a an at RPC decorator. And at emit decorator defines the events that the device can emit. The periodic decorator schedules um schedules work uh at at certain time intervals. And at on uh the um decorator uh defines a handler for events from other devices. For example, you can deadbolt your front door whenever your front door camera is

**[7:16](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=436s)** compromised. Um and in Device Connect agents and devices talk to each other on a um on a pub/sub mesh. Uh Device Connect currently currently supports three three messaging backends, Zeno, NATS, and MQTT. In smaller deployments, when devices are in the local area network, uh Zeno peer-to-peer is used by default without spinning up a new process to relay informations information between devices and agents. When you scale out to larger deployments, you can spin up a Device Connect router that can be either deployed on cloud or um in a local server to cater to air-gapped environments.

**[8:04](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=484s)** Device Connect server also offers an optional persistent state that maintains a roster of all the available devices. Devices renew their lease and update their availability by sending the heartbeats. Uh Device Connect Server also provides tools to commission devices and agents. This way only authorizes authorized devices and agents can um speak to each other on the mesh. And finally on the right we have Device Connect Agent tools that lets AI agents to connect to the mesh, uh discover available devices, subscribe to the events that they send, and invoke a specific device or device uh or set of devices. It can also broadcast messages to all the devices on the mesh.

**[8:56](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=536s)** Now, uh using the Device Connect drivers, decorators, and Device Connect Agent tools, let's see how our assembly agent operates on the robot On the right-hand side is the uh Device Connect driver that lives on the robot arm that exposes its capability picks and places using a RPC decorator. And once the task at hand is done, it emits an event finished that the agent can subscribe to. On the left-hand side is the snippet from agent code that uh that discovers the available devices and based on the available devices and their capabilities, uh um agent runs an inference using a BL LM model and generates a plan on how to operate

**[9:45](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=585s)** on these devices. It can also subscribe to events from these devices and uh dispatch actions to the robot arm sequentially. Now, let's see how the uh feedback from the camera can be relayed to the AI agent using Device Connect. On the right-hand side is the snippet from camera driver that uh defines a periodic decorator which captures state at every 10 seconds. And if the uh and if the arms are not busy, uh it captures the frame and then runs a uh visual perception model closer to the camera and detects any meaningful feedback and then sends the feedback to the agent.

**[10:32](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=632s)** On the left-hand side, um the agent subscribes to this event. And this information along with the hardware capabilities is passed to the uh VLLM model and it can re-plan if the things are not going as planned. Uh to see all this workflow in action, uh let's walk through a demo using two simulated um robot arms. The uh we're going to use MuJoCo simulator, which is an open-source physics simulator to uh simulate these robot arms. Each uh each has a device connect driver on them that defines RPCs like pick and place and um emits event like finished. And we have an AI agent that uh is

**[11:24](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=684s)** powered by Gwen 1.5 uh billion parameter model, uh which takes the uh target layout that the two robot arms have to assemble as input. Um the agent um periodically checks if the uh target layout match uh if the uh work-in-progress layout matches the target layout and uh re-plans if necessary. And uh finally, it orchestrates a validation step and checks if the uh final output matches the target using the executor's classifiers, which are pre-trained. Um Now, let's watch this demo. On the left-hand side, we have an AI agent that

**[12:14](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=734s)** um um that that is given natural language commands, uses device connect, um understand what hardware is available, and takes the target layout as input. So here at first the agent discovers all the available devices and sends this information to the VL LM model. The queen then uh uh comes up with a plan and uh and the agent using device connect orchestrates these invocations. And

**[13:06](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=786s)** every 2 seconds it issues an verification command uh so that uh so the work in progress board image is captured and is checked with the target board. And finally the agent um issues a validation command and performs a final executor verification on the uh uh on the final assembled board. Yeah, this way device connect bridges

**[13:53](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=833s)** the gap between agents and devices by giving them a common interface to talk. Um now the agent has provided um a model with context from two devices, their capabilities, events, etc. What if we want to scale this to hundreds of devices? How do we make sure the agent do not bloat up the context of the uh model with um capabilities from hundreds of those devices? To support this, Device Connect provides tooling for progressive discovery. This mechanism is similar to uh how we uh approach documentation to find the function that we want to use in our code. We first uh start with a table

**[14:42](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=882s)** of contents, find the relevant section, and then go to the uh function that we uh care about, and inspect its arguments and return types, and use it in our code. Similarly, uh here Device um in Device Connect, the agent uh uses discover labels to get the categories of all the devices, and then uses discover tool to narrow down to the devices that we care about, and and then uses discover function to inspect the functions of the narrowed-down devices. Finally, it uses invoke uh to invoke the function uh with right arguments. And dispatches And dispatches it to the devices.

**[15:31](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=931s)** This way, the model's context is kept focused um for the task at hand. Um I know this is all exciting, and uh most of you want to um get your hands dirty with Device Connect. So, uh we have it covered with two learning paths here. Um the first one is device-to-device communication that uh do not need any uh router setup. Uh you can spin up uh a sensor and monitor on your development machine, and get them to discover each other, and consume each other's events. And the second one is the Device Connect Server, which provides you with a provision NATS router, so that you can connect your devices and agents from

**[16:20](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=980s)** different networks. Um we have seen at the demo with simulated robot arms. If you want to see the demo on a real robot, please feel free to stop by at the demo demo theater at 3:55 p.m. today. We can see device connect in action on your Itty Bitty. And for those who are attending Agent Con and MCP Con Device Connect's lead architect, Alex, will be giving a talk on giving agents fleet scale control of real hardware. Um so Device Connect is an open source technology and under Apache 2.0 license and it's available for the community. If

**[17:11](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=1031s)** you're a newbie or already building a real-world applications, we'd love to hear from your experience and challenges and help shape roadmap of Device Connect. Um please feel free to scan this go to the go to our website that has link to the code to do more technical deep dive. Yeah, we have few minutes for the questions, but before jumping in, I'd like to introduce Chanel, Device Connect product lead, and Alex, Device Connect's lead architect. We'll be here around here after the session just to

**[17:59](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=1079s)** talk and interact. Um yeah, let's start with your questions. I see your raised hand. >> For this Device connect kind of intermediary, what kind of latency are we kind of experiencing and is there like latency jitter between the communication inter-device or LLM to device? >> Um it's in the order of microseconds latency that we at least observe in our experiments. It also depends on your

**[18:47](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=1127s)** agent and device um SDK which might increase the latency. But for some of the experiments that we performed, it's in the order of microseconds. >> Hi. I I was wondering so I saw that you had the robot operating on the board and then every few seconds there was a verification step that was running. But I was curious like what if the robot had already made the mistake and that's what the verification step caught? Then how does it go back and kind of correct its action? Especially in the real world case where it was working on those um um the boards, not the dummy example. >> Yeah.

**[19:33](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=1173s)** >> Like if you have silicon already kind of on the board then like how do you revert back? >> I would assume there will be also machinery to undo the work as well. So when an agent discovers the devices, such devices will also be discovered and such capabilities of undoing those actions will also be discovered. So if that's the case, if the feedback that we got from camera shows us that it dispatches an action to an undo robot arm. >> Thank you. >> How does device connect handle like simultaneous

**[20:21](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=1221s)** uh of like multiple devices on like a single operation. Does that still work the same way? Yeah, for example, like uh multiple robotic arms uh like working in unison to let's say uh fold like clothes or uh or something like that. Um how do how would it function in that kind of scenario? Yeah, I can hear. >> Thank you.

**[21:17](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=1277s)** Um yeah, to repeat uh the question, um what how will Device Connect handle if there are multiple robot arms that are working simultaneously? So, the actions that can be dispatched simultaneously as well, but it's up it's it's based on the um agent's intelligence that it dispatches actions sequentially or in parallel so that the robot arms do not crash into each other, avoid collisions. So, the model needs to be better at identifying such uh troubles. Um any other questions? Yep. Uh

**[22:08](https://www.youtube.com/watch?v=3mrDdqLwbdk&t=1328s)** I don't see any raised hands, so uh we'll be around if your agents and devices are not in speaking terms, come talk to us. Thank you.
