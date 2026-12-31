---
id: hGyOjgZOTyU
title: "Traffic Handling Patterns in the Agentic Era - Pradheep Shrinivasan, Cisco & Boteng Yao, Google"
slug: traffic-handling-patterns-in-the-agentic-era-pradheep
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Pradheep Shrinivasan"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 20
published_at: 2026-11-20T01:43:28Z
video_id: hGyOjgZOTyU
url: https://www.youtube.com/watch?v=hGyOjgZOTyU
youtube_url: https://www.youtube.com/watch?v=hGyOjgZOTyU
tags: []
topics: ["Agents & orchestration"]
transcript: true
---

# Traffic Handling Patterns in the Agentic Era - Pradheep Shrinivasan, Cisco & Boteng Yao, Google

**Pradheep Shrinivasan**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=hGyOjgZOTyU) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Traffic Handling Patterns in the Agentic Era - Pradheep Shrinivasan, Cisco & Boteng Yao, Google

As MCP adoption grows, platform teams need more than generic HTTP proxying: they need protocol awareness, policy enforcement, tool-level routing, and safe egress controls for agent traffic.

This session walks through Envoy’s journey toward native MCP gateway support, including MCP protocol awareness, MCP transcoding, native MCP filters, per-user tool filtering, and integration with policy engines such as Open Policy Agent.

We will cover real-world architecture patterns from Cisco’s use as MCP/LLM gateway, Google’s egress agent gateway traffic policy with an agent registry, and sandbox ambient/local agent gateway deployments, as well the trends in agent mesh.

## Transcript

*2,839 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=0s)** Good morning and good afternoon everyone. Welcome to our [clears throat] topic slash presentation today. Traffic patterns in agent agent I'm Pradeep Shrinivasan. >> I'm Botong Yao. >> And Botong is one of the maintainers of Envoy and he will present in depth details of how to use Envoy for agent traffic handling. As we all know agent traffic is growing at an exponential pace and there are several ways companies are trying to handle this traffic and one of the common pattern that is emerging is the agent gateways. And in this talk what we will present is how we are building both at Cisco and at Google agent gateways to handle different

**[0:49](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=49s)** traffics of agents. As we all know the one of the most common agent traffic is the MCP traffic and we have been seeing MCP gateways coming up. The second most common is the LLM which provides access to models and model providers. And in Cisco what we are trying to do is also token injection API gateway. I'll talk more on this a little bit down the slides. When we started with the agent gateways we started with the clientless model. By that what I mean is the gateways exposes an URL and agents would connect to them via the URL. There's nothing between them other than

**[1:37](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=97s)** routers and switches and so forth. But as we started adding and seeing more traffic we saw more value in having client a secure client between the agent and the gateways. The value add it provides us it provides device bound identities and you can do posture checks. Basically can say, hey, is this device compliant with all my security requirements such as uh is the OS up to date? Is the firewall all up to date? So this provides better guardrails for traffic, especially in say employees laptops. And um the first uh gateway that I want to go into is the

**[2:26](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=146s)** token injection gateway. Um as we all know um we have explosion of non-human identities and what we want is to a way for us to have tokens which are valid only in the context of our flows. In this context, it is the agentic flows and if for some reason it gets compromised, it is invalid or it doesn't make sense. So this flow we are enabling using the uh secure client that's installed on the machines. So the way it works is admin will go and configure a list of domains um in the configuration portal and then he would also define uh the users who can access these public domains where non-human identities can be generated.

**[3:16](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=196s)** Then users can go to the portal and create what we are calling as phantom tokens. These phantom tokens will be then given to the agents. So when the agents try to access the public resources, say GitHub, the client captures this traffic and think it like um it makes a connect request to the gateway. This is like uh I I Cloud Relay kind of stuff. So we make a connect request and we also by provide the device bound identities and the posture along to the uh along with the request to the gateways. Now that gateways have the phantom token, the user bound identities and the posture. With these three things, we can make policy decisions whether to inject the actual token into the flow or not.

**[4:07](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=247s)** So even in the worst case if the token gets lost or compromised it doesn't matter because until all these three things are in the path it wouldn't matter and if someone is trying to use these phantom tokens directly it wouldn't work. Um the second gateway that we have implemented also on envoy is the LLM gateway. Um it's a multi-tenant agent gateway. All of these are multi-tenant gateways for where we host multiple customers and we also wanted to bring in zero trust aspects to all of these gateways. So as usual each customer gets a unique URL which is specific to them and they then will provide these URLs to the users.

**[4:59](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=299s)** Now the users will also go and get their unique credentials and provide it to the agent. Now once the agent tries to access it we have the token and the URL and then we can do things such as hey is this user allowed access to this to this model provider model and then allow access. If we also have the secure client installed we can identify things such as what's the agent that is running. For example is it Codex, Claude or something else and you can then write intelligent policies such as I allow only Codex users access to my gateway. We enable such use cases with this model and once the user is

**[5:48](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=348s)** allowed access based on the token we can we then route it to our internal LLM gateway which is also multi-tenant aware and then this is where we route the guardrails. Think of this LLM gateway similar to the gateways which are in open source such Byfrost or Light LLM and so forth. And once these Then the traffic flows through the our entire service chain where we can add additional guard rails such as DLP and so forth and finally it reaches the any of our model providers. The final gateway which we have built also on top of Envoy is the MCP gateway and we support OAuth 2.1 as the as the inbound authentication and the outbound authentication that is the

**[6:36](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=396s)** connection between the MCP gateway to the MCP server. We support multiple and one of the things we are seeing more as by the customers is the OBO token exchange. We also provide connectivity to MCP servers hosted both in the public and the private MCP servers. Just a refresher on how this MCP flow would work with OAuth 2.1. So first as usual the admin goes and defines a MCP server and pushes it to the customer sorry users and then what would happen is the client will try to access it and the first thing we have to do is redirect them to the OAuth endpoint.

**[7:26](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=446s)** Once they reach the OAuth well-known endpoint, we then have to identify which IDP that the customer has configured to. So what we do is we talk to our common broker which is which knows all the configuration of different IDPs and IDPs and then determine which IDP that we have to send send the client to. The client this so this is an example response from the broker and you will see that we have we are sending them to a duo IDP and it It have what are the scopes that needs to be present and now the agent will go to the IDP, run the entire OAuth flow including PKCE and

**[8:15](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=495s)** then it would register and return a access token and also optional refresh token. Now the agent is able to talk to the gateway. The gateway now has the user identity and with the user identity we can now do access policy which is basically is this user allowed access to this MCP server followed by tool policy, fine grain tool policy like admin can select I need user A only a subset of access whether it's read tools, write tools, what not and then it would return and allow or block response to the envoy. Now additionally admin can add guardrails to prevent prompt injection, PII reduction and any such

**[9:05](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=545s)** any such guardrails and what we would do is we would we would enforce all of those at the envoy and once that is done we will send all these requests to the entire service chain. This is broadly how the overall architecture looks like. We run all our components on VPP. VPP is a fast data plane and we have been running on top of VPP for a while and envoy sits on top of it. Envoy controller is used for configuring envoy via XDS. So if say admin adds a new MCP server or an LLM gateway it automatically gets configured into the envoy. The policy engines are custom policy engine but if you are looking for policy engines you can look

**[9:52](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=592s)** at open source OPA policy engines and AI gateway broker is our AI gateway broker is our internal control plane component and we also talk to different guardrail services so that we can enforce guardrails as needed. In order to talk more on how these would look in the implementation wise inside Envoy, I'll hand over it to Bhutan. >> Hi everyone, I'm Bhutan, uh, one of Envoy maintainers in the community. Uh, thanks Pradeep for sharing the journey to build an awesome AI gateway uh at Cisco. So, uh, today I'm going to share like how Google is building the uh agent gateway.

**[10:38](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=638s)** Uh, like uh I'm going to do a deep a little bit deep dive on how to configure Envoy. Uh, if people are not familiar with the filter chain, Envoy has a very great uh extensibility and it can build all the extensions uh on top of the Envoy. So, uh, this is the one of the common uh filter chains uh we are using internally. Uh, I I I'm pretty sure it's pretty common uh for uh a lot of deployments as well. Uh, the first components we call like agent registry. Uh, it will go to fetch the metadata from your uh agent registry server at some annotations or some basic info. And then we have all the MCP and LM uh decoder and try to understand what's uh inside your request and so that we can do some some observability

**[11:29](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=689s)** and some uh local inline R back uh based on the tool. And after that uh we uh on top of Envoy we we have uh two extension system which is called uh EXORZ and EXPROCK. And this component EXORZ is going to do all the all the authentication and part of the authorization as well. EXPROCK is going to as Pradeep mentioned before uh some got rails will be uh applied there. So, this is uh more a little bit more uh comprehensive uh diagram. So, from the left uh right now nowadays like we talk about a lot a lot of like sandbox uh agents uh need run in the sandbox. No matter is in your uh desktop,

**[12:18](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=738s)** uh agent substrate, uh Kubernetes, or even cloud run some serverless uh container based. So uh the agent need to uh get access to the uh 1P3PM CP servers, LM endpoints, or even normal uh HTTP uh requests, uh TCP requests. So uh some common problems I think uh we need to solve. One is the agent identity. Uh there's a lot of discussion on top of that. Uh how how how do you identify this agent? Agent can come and go. Uh and one of solutions we we will use some specific ID from the VM certificate. Um and another thing is we need to identify this agent uh for the policy enforcement, like which agents can call which tools.

**[13:07](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=787s)** Uh at the same times like all the authentication need to be uh handled. Like we have the bounded uh workload access token and the token exchange that will be handled by the EXLD in Envoy. Uh as we mentioned at the EXPROG is going to connect to your like uh like model armor or some bedrock uh from like different provider has uh have different like other real services. And in we build in-house like token management, uh like uh model model routing PDP, so that it can do the intelligent LM uh traffic uh handling. So uh here's another layer like and Envoy has a very good like control plan. Uh it will deliver from a lot of like uh

**[13:55](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=835s)** centralized uh control plan service. Another very important component is like agent registry. Uh sometimes uh we we want to build a trust uh build your own trust uh MCP server uh with some annotations and some LM providers with different models. Uh so like uh we can get more attributes for to like to instruct as the data plan in runtime. So this is a common common pattern we we are using right now for everywhere. By everywhere I mean like it's a distributed for for all all the environments. The environments includes your local desktop for example right the codex and cloud.

**[14:44](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=884s)** You running your laptop and we need a agent we need a agent gateway to control your policy and it will connect to your cloud provider like GCP has that support and cloud run as well. And agent compute engine and agent substrate and agent substrate is one of the most interesting project right now like how to make the agent orchestration more efficient. It always use there for ingress and egress policy and traffic control and again like Kubernetes is very important. So that that means like AI gateway will handle all the identity policy routing and and telemetry to support the

**[15:33](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=933s)** the agents A2A traffic and CP traffic and traffic all the and as well as the normal like HTTP traffic. So we talk about like the the agent gateway everywhere so we are we are the the future I mean I no one can really foresee the future but I can see the three or the five areas like I'm paying attention to the first one is the agent orchestration. The agent substrate is getting up and and we are solving the how to make our infrastructure more efficient and it's also an open source project from Google. And and the second thing is the identity based security and egress control. Also, we always want to apply

**[16:22](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=982s)** on the default off fine grained policy. So there's always issues there and some latest traffic and some malicious traffic, how to how to better detect that kind of traffic and we need to put more research on that. The third thing is smarter MM routing. Right now like there's a statement this week in the in inference routing like someone, I forgot the name but mentioned 80% of your usage will not be handled by the frontier model, like only 20% of your workload will be handled by the frontier model. So the cost based or intentional where model routing will be the next really interesting area to focus to continue to cut the cost make your fleet

**[17:13](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=1033s)** efficient. And the the first thing is a protocol evolution. I'm pretty sure like when when MCP was firstly out and a lot of people are unhappy. I'm pretty sure like this is stable and and is making it made our like proxy work harder to handle this kind of like traffic, but MCP is getting better and better with all the folks help and it's the transitioning to stateless. And and there's some talks talking about some events task. We need to keep an eye on that to evolve the proxy for that. Similarly like A2A like A2A is not very hot right now, but there's some interesting area like AP2 to handle the agent payment.

**[18:02](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=1082s)** We we need to put an eye pay attention for that. The last thing I want to mention is the multi tenancy and isolation. When we are building the agent gateway in Google like is there's a lot of like multi tenant problem flow, so we do not want this agent to this agent's traffic impact like another agent's traffic in the gateway layer and that means we are introducing to like the tenant level identity based overload management or some like quota based boundaries for your deployment fleet and this very interesting distributed problem to solve as well as in the in oneway itself. So last but not least like we are strong

**[18:50](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=1130s)** community. I want to call out like oneway's AI native and it's also security hardened by whatever like product Glass vein and Fable and Missiles. We we did a thorough scan on that and we are responsible for this kind of stuff and check it out. The first product is called agent router previously oneway AI gateway. It is a Kubernetes gateway and to support all the LMs and MCP. And recently we introduced the developer experience with Python SDK similar to the light LM experience. Oneway core proxy is also becoming AI native. We have the native AI support for LMs and MCP as well as A2A. Some major providers are already there and we also introduced the new AI

**[19:40](https://www.youtube.com/watch?v=hGyOjgZOTyU&t=1180s)** filters to extend your your payload. Again like oneway has so many extensibilities like EXPRO is always there like you can play with your your like deployment experiments. Like last but not least please contribute. We we need you and we are very strong community. Thanks. >> [applause]
