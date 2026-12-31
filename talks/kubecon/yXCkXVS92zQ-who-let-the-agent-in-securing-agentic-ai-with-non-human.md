---
id: yXCkXVS92zQ
title: "Who Let the Agent in? Securing Agentic AI with Non-human Identity in Cloud... Mahendran Selvakumar"
slug: who-let-the-agent-in-securing-agentic-ai-with-non-human
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 12
published_at: 2026-11-20T01:39:48Z
video_id: yXCkXVS92zQ
url: https://www.youtube.com/watch?v=yXCkXVS92zQ
youtube_url: https://www.youtube.com/watch?v=yXCkXVS92zQ
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: true
---

# Who Let the Agent in? Securing Agentic AI with Non-human Identity in Cloud... Mahendran Selvakumar

**Speaker not identified**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=yXCkXVS92zQ) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Who Let the Agent in? Securing Agentic AI with Non-human Identity in Cloud Native Infrastructure - Mahendran Selvakumar, Tata Consultancy Services Limited

AI agents are starting to perform real operational tasks across Cloud Native environments including Kubernetes, CI/CD, observability, security and platform workflows. But many agents still rely on shared tokens, broad credentials or inherited human permissions.This creates risks around over-authorization, invisible delegation, weak audit-ability and uncontrolled access.
This session presents a Cloud Native security pattern for securing agentic AI with non-human identity and an agent gateway.It explores how Kubernetes service accounts,SPIFFE/SPIRE,Open Policy Agent, Kyverno, GitOps workflows, short-lived credentials and audit logs can help verify agent identity, route agent actions through a controlled gateway, enforce least privilege, bind every tool or API call to policy and require approval for risky operations.
Attendees will leave with a practical blueprint for moving from trusted agents to verified agents without giving them standing access to Cloud Native infrastructure.

## Transcript

*2,082 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=0s)** Hello everyone. Thanks for joining the session. So, nowadays we are using AA agents, correct? The AA agents restart the pods and run the pipelines and investigate the logs. So, the AA agents wants to come into our cluster. So, when it's coming to our cluster, we need to be answer one question. Who lets who lets the agents in? So, I just want to answer the simple question in next 10 minutes. So, we have few questions when I run the AA agent. So, which agent did that one and which keys did it use and who approved this one? So, for example, so we have AA agents. So, we have some issues. We have some incident in the

**[0:49](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=49s)** morning. So, we'll ask we we don't want to ask this questions, correct? So, because which agent did this one and who approved this one and who did this one? So, for example, so we have a agent. So, in that agent have the master key. Using the master key, it it will do all the activities. Like that it will do that cluster creation, it will do the cluster deletions, it will investigate the logs, it will run the pipeline, it will do the pull requests, correct? But but we need to know so what what who approved this one and what it does? So, that's what we'll see in that session. So, I am Mahendran Selvakumar. So, I work senior and cloud and DevOps Ops engineer at Tata Consultancy Services. And I run security and AWS and cloud native on

**[1:39](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=99s)** Kubernetes and also I I am part of that cloud native community. I run the meetups in that West Midlands, Birmingham. So, when when we have the standing access, the AA agent have create the four risks. So, one is that over authorization and when when we have the over the particularly the particular agent had need to perform one activity. But if it has that over authorization, it will have that entire access, it will have the admin permission. And the same things so we need to create the another another activity as that invest invisible delegation. So invisible delegation means we have four or five members in the team. So all the five members using the same agent. For example, if you if you create that any issues, if you have the any issues,

**[2:27](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=147s)** we don't know so who who asked the question, who did that questions because the a we all use the shared a agents, correct? So that's it that's also create the risk. And the next thing is that we auditable we we can't able to audit everything. The the thing is that so we have the a agent. When we have the a agent, it should perform the activity, but but we are not sure. If if any issues in that future, so we we all says the a agent did. But but who who raise the questions, who asked that one? So we don't have that asked. And also the next thing is that uncontrolled access. For example, so we we have the a agent. The a agent need the particular only that read access. But instead of that, we'll give that admin access. The admin using that admin access, it will create that cluster,

**[3:15](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=195s)** delete the cluster and modify the clusters. So [clears throat] instead of that standing access, we we need to have that verify a verified agent and the trusted agent. For the trusted agent, it it will give that five building blocks. One is that non-human identity. So when is the non-human identity, we can use the spiffy. So using the spiffy, we can able to create the non-human identity. So when we have each agent get the spiffy ID, based on the spiffy ID, it will it will it will be recorded recorded and tracked. And the next next thing is that dynamic credentials and also that in the dynamic credential, it doesn't store the credentials because it it will it will automatically rotate in that particular period. And the next thing is that so it it it it will use that AI gateways like

**[4:03](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=243s)** that NY gateway or some other gateways using the gateway all the calls will be comes via the gateway and we can we can use that OPA so using that OPA we can we can able to do that policy checks whether whether it should be approved whether it should be denied and whether it's need the permission so all the things we can able to do with that OPA and the next thing is that so for example so we have a agent it's need to perform the activity we have that spiffy ID we have that AI gateway and we have that OPA but the thing is so for it's need that some human approval for example so some of the so we have a tria agent so using the tria agent so we are investigate the logs correct so when we investigate the logs it it it occupy it's find out so one of the issues so for that issues we

**[4:52](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=292s)** need to delete that particular parts so for the deleted delete the parts we need the human approval so that's what we can able to do with that human approval that's also we can we can able to configure and then last thing is that every action should be recorded so who who requests the access who create that one so all these things will be recorded so this is the AI agent infrastructure for that Kubernetes so in the Kubernetes AI agent so I have a two AI agents so I have created the simple website so store web AI so in that website we have the two agents so one is that order agent another one is that refund agent so both the agent get that spiffy ID so the unique spiffy ID and also when when we and the both agents calls that

**[5:39](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=339s)** particular actions it's comes via that NY gateway and also it it has that OPA policy so the particular OPA policy will approve that one so whether whether it should be perform that activity whether should be denied the activity and on one more thing is that this all these things will be configured under that Kivano policy so because why we are using the Kivano policy the Kivano policy also approve that whether whether the particular agent should the data from the databases or configurations. And also this configurations comes with the We we we store that policies and we we we can configure all these policies via the Argo CD. [sighs] So now [clears throat] what it will do because because so we have a two agents correct? So when we have a two agent

**[6:28](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=388s)** one is the order agent another one is a refund agent. So the order agent check that order status and the refund agent do the refund activity. So next next we'll see the demo. See this is the website I have created. So see this is the website I have created. In this website I have placed some products like like that t-shirts and other things. So and also I have added that AI chatbot. So in that AI chatbot what we can do? We can able to get the product details using that order status and also the refund status. So if you see there there is a there is a user ID and all the user ID has that spiffy ID and OPA and all these details. So for example if I go to that

**[7:18](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=438s)** particular agent workflow so wait for that one. See here here we have the user. So user called Rubo Island and so there are three users. So we we don't have that IDP. So in that in that in that case we I have occupied the particular user and also it has a two way of authentication. One is that standing access another one is that spiffy ID with that one. See this is the agentic workflow in that explore for the demo I have created some dummy datas and some orders. So and also here we can able to see the flows as well. So like that a if you choose that particular zero trust authentication it will go via

**[8:08](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=488s)** that NY gateway, OPA and that human approval and all other things. See, for example, here here you can able to see that user. So when when I go to that particular user and I'm going to change that standing access. When I go to the standing access, it doesn't have that NY gateway, it doesn't have that permissions as well. What it will do? So it's it's by default it will check that refund. See, if I click that status of the order, it asks the order status. So when when we give this number, I mean the order number, it's automatically provide the details of the order. So it doesn't check the any permissions or it it doesn't check the any authentication all of the things. The same thing we we can able to check

**[8:57](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=537s)** other users access orders as well. Because for example, if I am ordering that particular product, so I other products also we can able to check. So you see, if you see here, so now I am asking that other person's order. So when I ask the other person's order, it it will show the details. It will it will provide the results. But if if you use that zero trust with the spiffy ID and OPA and that particular policy, we we can't able to do that particular thing because we can we can able to get only our order. So we can't able to get that other person's order. So that's what we are going to do. For example, so if I check that particular order, so for example, I'm going to request the refund. So if if I request the refund, so I just need to give that order

**[9:45](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=585s)** number. So when I give the order number, what it will do? So I just give that order number. It will ask the permissions. And also, as I said, we have used the threshold so the safety purpose we have the human approval. So for the human approval, it will it will very it will still pending for that approval. So once we provide the human approval, what it will do? It will provide that refund. So it it will initiate the refund as well. The same thing what can do, we can we can able to do that. So, because able to check the other user access. So, that's what we can able to do with that particular access. So, I just reset that one and this I I modify that particular PII ID. Now I am going to change that user.

**[10:32](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=632s)** So, now the user is Elan. So, I'm going to check the order status. So, if in the order status, I'm going to try with a different user I mean the order number. So, when I try that order number, what it will do? It will provide that order status. It it will provide that so what order so what is the status of the order? So, that's what the both the agents will be working because because we can we can able to do only that particular user's order. So, we can't able to check the other user order as well. For example, so see I'm just requesting the refund. So, now what I'm going to do? I'm going to give that other user's ID. So, when I give that one, so it it will it will restrict that one. See that it it it's refunded and the

**[11:22](https://www.youtube.com/watch?v=yXCkXVS92zQ&t=682s)** values will be shown. So, that's what that agents will be working. Thank you. So, key take takeaways from this one. So, because whenever you work with that A agent, building the A agent, so just verify the agent and scope the call, not the credentials, and also approve the risk and audit everything. So, we what did the agent doing? So, thanks for thanks for joining this session. So, I'm around here. So, if you have any questions, so happy to connect and we can connect in that LinkedIn as well. Thank you. Thank you everyone.
