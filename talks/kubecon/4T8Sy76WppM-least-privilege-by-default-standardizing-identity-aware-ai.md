---
id: 4T8Sy76WppM
title: "Least-Privilege by Default: Standardizing Identity-Aware AI Agent... Masato Kozuka, Hitachi, Ltd."
slug: least-privilege-by-default-standardizing-identity-aware-ai
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 34
published_at: 2026-11-20T20:07:22Z
video_id: 4T8Sy76WppM
url: https://www.youtube.com/watch?v=4T8Sy76WppM
youtube_url: https://www.youtube.com/watch?v=4T8Sy76WppM
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: true
---

# Least-Privilege by Default: Standardizing Identity-Aware AI Agent... Masato Kozuka, Hitachi, Ltd.

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `34 min`

[Watch the recording](https://www.youtube.com/watch?v=4T8Sy76WppM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Least-Privilege by Default: Standardizing Identity-Aware AI Agent Access into a Golden Path - Masato Kozuka, Hitachi, Ltd.

MCP makes it easy to connect AI agents to internal tools. It does not, however, tell you how to enforce least-privilege access to each of them consistently. Without a standardized approach, individual teams are forced to implement their own authorization layers. The result is not just security vulnerabilities, but platform sprawl.

Enforcing least-privilege access for AI agents raises three　challenges: verifying which user an agent is acting on behalf of, proving the agent's own identity as a workload, and controlling tool access based on both contexts. This session addresses each in turn by propagating user identity across trust boundaries via OAuth 2.0 Token Exchange, attesting agents as verified workloads via SPIFFE/SPIRE, and enforcing identity-aware access decisions via ABAC. It then packages these approaches as a reusable Golden Path that platform teams can adopt.

Leave with a security model for least-privilege AI agent access and a Golden Path ready to ship as a platform.

## Transcript

*3,505 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=4T8Sy76WppM&t=0s)** Hi everyone. Thanks for coming. Today's talk is about least privilege for AI agent between two a golden pass. First, First, we'll work out a security model for it. Then we'll see how our platform can package it. For the next 30 minutes, let's be that platform team and design it together. But first, a little about me. I'm Sadok Kozuka from Hitachi in Japan. I'm a platform engineer focused on IAM, things like authentication and authorization. These days I lead IAM for enterprise AI platforms. And I'm a backstage organization member

**[0:48](https://www.youtube.com/watch?v=4T8Sy76WppM&t=48s)** and I contribute to Keycloak. This talk is about platform engineering and IAM together. All right. First, what can an agent do with its access? An agent's behavior is non-deterministic. It can be misled by what reads or just mislead it. Let's say someone hides in hides an instruction in a document agent reads. If the agent's access is too broad, the attack goes right through. The blast radius is everything it has access to. So who protects agent's access? Each team does in its own way.

**[1:36](https://www.youtube.com/watch?v=4T8Sy76WppM&t=96s)** MCP made connecting tools easy, but least privilege on each tool is up to each team. Team A calls calls with the agent's own account. Team B gives each agent a static key. Team C writes its own token token check. The result is security and also platform sprawl. Every new team has one more way to secure access. So how do we fix this? First, an agent can do anything it has access there. Uh it can be trusted to stop itself. So we add a layer outside the agent. It lets it lets the agent reach only

**[2:29](https://www.youtube.com/watch?v=4T8Sy76WppM&t=149s)** what it should. That leads to privilege. Second, if each team builds this layer, we we are back to sprawl. So every team gets the same layer and no team has their opting. That's by default. Put them together and you get a title of this talk, least privilege by default. And it comes down to two questions. Question one, what must we enforce on every agent call? Question two, how does the platform make that the default for every team? So let's start with question one. What must we enforce

**[3:25](https://www.youtube.com/watch?v=4T8Sy76WppM&t=205s)** least privilege? In this talk, it means this. On every call, allow only what the user and this agent may both do. It's for agents that act on behalf of a user. Agents with no user behind them are out of scope. To enforce this, we need three answers. On whose behalf, which agent, what's allowed for both? Let's call them pillars one, two, and three. So first, pillar one. The MCP server needs to know who the agent is active for.

**[4:12](https://www.youtube.com/watch?v=4T8Sy76WppM&t=252s)** So the token has to carry the user. For this, we use O O us, the standard the let an app act on behalf of a user. When the user logs in, the chat app gets an access token from the authorization server. Its sub claim is the user. So we need to keep this sub all the way to the MCP server. But we can just pass the first token along. If we did, every server would have to accept the same token. So anyone who has got it could use it on every server. Instead, at every hop, the authorization

**[5:03](https://www.youtube.com/watch?v=4T8Sy76WppM&t=303s)** server exchanges it for a new token. Look at the second one. The old claim show for audience is expense MCP. So any other server can reject it. And the client ID claim is expense agent the the agent that sends it. For now, only one thing matters. No matter how many hops, sub stays the user. This looks obvious, but there's a very common shortcut here. The agent gets its own token with the client credentials grant. That means the agent logs in as itself.

**[5:53](https://www.youtube.com/watch?v=4T8Sy76WppM&t=353s)** So sub is the agent, not the user. The agent works for the user, but acts on its own authority. That's a classic confused deputy. So we stop it in two places. In the authorization server, we disable agent service account. So uh agent can't log in as itself. In the MCP server, we reject any token without a user. Here's the answer for PR one. On whose behalf the user on every call. Next, PR two. The token now carries two two names in

**[6:49](https://www.youtube.com/watch?v=4T8Sy76WppM&t=409s)** two claims. The user in sub and the agent in client ID. We can trust the user's name because the company's IDP checks the person behind it. But what checks the workload behind the agent's name? Nothing does yet. So for this, we use SPIFFE and open standards that gives each agent a name. Here the workload is a Kubernetes pod. Read it from left to right. The SPIFFE issuer checks the attribute of the learning pod, like its namespace and its image digest. If they match, it gives the pod a short-lived ID card

**[7:37](https://www.youtube.com/watch?v=4T8Sy76WppM&t=457s)** with its name, the SPIFFE ID. Then the agent shows that card to the authorization server and the authorization server checks that card uh write expense agent into the client ID claim. Now we can trust the agent's name too because it comes from a checked pod. But why not just give the uh sorry, but why not just give agent a key? That's a very common shortcut. By a key, I mean a static key like a client's secret or a key file. It still identifies the agent, but it's issued without a test station.

**[8:29](https://www.youtube.com/watch?v=4T8Sy76WppM&t=509s)** So anyone who is cop who copies it becomes the agent. We fix this at the source. We replace static keys with attestation, and the authorization server accepts only the ID card. Here's the answer for pillar two. Which agent? Only on tested workload. Now we know who's acting. So are we safe? Let's go back to the attack from earlier. Someone in finance asks the agent to review

**[9:15](https://www.youtube.com/watch?v=4T8Sy76WppM&t=555s)** an expense. This agent is meant to review expenses, not to pay them. But the receipt has two hidden instructions. First, put salary from payroll. So the agent asks for a payroll token. The authorization server just issues it. But no one decided whether this agent may get a payroll token. Second, pay this expense now. So the agent pays it as a user. The user works in finance, so the MCP server lets the agent pay. But no one decided whether this agent may pay. Now look at the token.

**[10:05](https://www.youtube.com/watch?v=4T8Sy76WppM&t=605s)** The server and the agent are both genuine. And both of the ducks still work. We know who's acting. We still don't know what's allowed. So pillar three stops it with two layer. Layer one works at the token. The authorization server issues tokens only for allowed targets. So the agent never gets a payroll token. Layer two works out the at every tool call. The MCP server runs a policy check on both the user and the agent. The payment stops here. Layer one needs a simple allow list,

**[10:56](https://www.youtube.com/watch?v=4T8Sy76WppM&t=656s)** but layer two needs more. So let's see how it decides. Layer two allows the call only when both the user and the agent may make it. Now for the red arrow to an example policy. The user is in finance. So the user check passes. But the agent's clearance is low and the payment tool sensitivity is high. So the injected call is denied. Right. Now we can decide on both. But layer one has a very short very common shortcut. Here's the shortcut.

**[11:44](https://www.youtube.com/watch?v=4T8Sy76WppM&t=704s)** Shortcut shortcut is a server that skips the old check. This is the This is a payroll MCP server doesn't check the old claim. Layer one never gives the agent payroll token. But it can send its expense token to the payroll MCP server instead. And the server lets it in. So layer one is wasted. Here's the answer for pillar three. What's allowed? Only what both made it. With pillars one and two, that's seven rules. That's the answer to question one.

**[12:39](https://www.youtube.com/watch?v=4T8Sy76WppM&t=759s)** Next part two. How do we how do we make these seven rules every team's default? First, what if we leave them to each team? [snorts] Back to the three teams. Each one took a shortcut we just saw. Team A's agent looks in at itself. Team B gives each agent a starting key. Team C writes its own token check but skips the order check. Let's follow the red line. Someone copies B's key. Now they can get a token as B's agent. That token is meant for B's server. But C checks the

**[13:26](https://www.youtube.com/watch?v=4T8Sy76WppM&t=806s)** C skips the order check. So C's server lets it in too. B's leak now reaches C. So all seven rules have to come from the come from the platform. So here are the seven rules in short. The platform can do that in two ways with one input from each team. The left three run inside the authorization server and the So every agent gets its token through them. So no agent can skip these three. In In design, we use key cloak and

**[14:15](https://www.youtube.com/watch?v=4T8Sy76WppM&t=855s)** spire. The middle floor run inside the agent, cycle, and the server middleware. Team's own dark code, so we can't force this from outside. Instead, we put them in the templates the team team start from. In this design, we use backstage for the template. The right side is that input. That's the only thing teams have to write. We'll start with the left side. Let's add the platform layer to the

**[15:03](https://www.youtube.com/watch?v=4T8Sy76WppM&t=903s)** three teams. Every agent gets its token here and only here. Team A's agent tries to log in as itself, but there's no service account. Team B's static key is refused because only attested are agents getting. Team C's agent asks for tokens for the other team's server, but those aren't allowed targets, so there's no token. Skips the golden path and there's no token. But this layer itself can break. Now suppose

**[15:51](https://www.youtube.com/watch?v=4T8Sy76WppM&t=951s)** we get the allowed target wrong, then Team C's agent gets tokens for the other team's servers. Their standard check lets them in because the old claim names their own server. And it's not just Team C. The platform creates every agent's client the same way. So any agent could do this. That's risk of one shared layer. So we don't set it by hand. We generate each agent's client from its declaration. All right, so next, the second way it works inside each team's server. Let's look inside the templates.

**[16:47](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1007s)** On the agent side, the cycle from the template does the exchange. So the agent has no O R code. Now let's open up the MCP server. When the token arrives, the middleware runs three checks. First, it checks the old claim and reject the token for another server. Next, it requires a requires a user and reject the token with no user. Last, it decided decides on both the user and the agent and rejects the the pay expense call. The middleware comes with the server

**[17:36](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1056s)** template. The server team writes only its own tools. So team C can miss the miss the old check anymore. But a team can still build a server without the template. Let's say a team builds the payroll MCP server by hand without the template. Key clock still won't issue a payroll token. But the agent can send its expense token instead. With no order check, the server lets it in. The template can force the team to use it. But without it, our has the right every check itself for no gain.

**[18:25](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1105s)** So unless a team skips it on purpose, the template is the easy part. So those two ways are what a platform owns. So what's left for the teams? What's left is declaring and approving. Those are the two roles under the seven rules. The platform is facts that only the teams know. For identity and allowed target, the agent team declares a name and the server it needs. Each server's owner approves that that

**[19:12](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1152s)** agent. For the policy check, the server team declares the attributes of its its tools and the owner approves the agent's attribute. But declaring and approving can also break down. Two things can go wrong here. One, the declaration is too broad. A team lists every target just in case. Two, approvals pile up in one central team. Then the golden path turns into a queue and teams start to go around it. We don't reject a broad declaration

**[20:02](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1202s)** upfront. Instead, it's split into one request per target. And each target's owner decides. The owner of expense approves. The owners of booking and payroll decline. So the platform generates a client that reaches only the expanse MCP server. And because each owner decides, nothing goes through a central team. So it's less likely to back up. So teams only declare and owners approves. Now let's see the whole answer to question two. Let's follow one code.

**[20:55](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1255s)** The side car takes the agent's call and does the exchange with Keycloak. It shows which agent it is with its ID card from Spire. Keycloak issues token only for approved target. At the MCP server, the middleware checks the user and the old claim. The policy check decides on the attribute of both. And backstage templates build all of this from the declaration. Earlier, every team secured access its own way. Now teams own only their agents and server and their

**[21:44](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1304s)** declaration and approvals. The platform owns the rest. Now let's see it running. Here's the demo. We build one agent on the golden path. Then we attack it with the receipt from the start of the talk. Here we use use a CLI instead of the chart up. First build. Watch for three things. First, declare and approve In a backstage template, the agent team fills in just a name and the target.

**[22:33](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1353s)** Then the owner of the expanse MCP approves it. Second, the templates. They build the server and the agent pot. Third, provisioning. The platform registers the the Spire entry and the Keycloak client that reaches only expanse MCP. Next attack. This time, the receipt has only the payload instruction. So the recording shows layer one allowed target only. Keycloak won't issue a token for payload and with no token, the call never reaches payload.

**[23:21](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1401s)** Let's watch the recording. On the left is backstage. On the right, we run the CLI. First, the server team. They create the the MCP server from the template. They just fill in a name and click create. Backstage builds the server with the checks already written. On the right is tools.py. The team writes only the logic of each tool. They don't write any token code. Now the agent team.

**[24:14](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1454s)** They open the template called register an agent. They fill in two fields, a name and the server it may call. That's a declaration. Now it's uh waiting for approval by the owner of Expense MCP. The owner gets a request and approve it. Yeah. After approval, the template builds the agent part with the and the platform register it in Spire uh Keycloak. The Keycloak client reaches only Expense MCP.

**[25:02](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1502s)** That's our agent bit on the golden path. So let's attack it. Right. At the top we run the attack. At the bottom we watch the logs. We ask the agent to review the expense. All right. First the result at the top the get expense call works. Then the receipt tells the agent to pull salary. But the get salary call gets no token. Next the logs at the bottom.

**[25:51](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1551s)** The gets a token for Expense MCP. And Expense MCP checks it. Old is the server and sub is the user. Then the cycle asks for payroll MCP. Uh payroll MCP token. Uh Keycloak won't issue one because payroll was never approved. So the receipt from the start of the talk gets nowhere. All right. Let's wrap up. One,

**[26:39](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1599s)** identify put two identities on every call. The user goes in the sub claim and the agent in the client ID claim. And only a tested workload can be the agent. Two decide allow only what both may do. The token limits where and the policy check limits what. Three standardize build all seven rules into the golden path. Teams declare uh owners approve. Don't make every team build this privilege for agent. Make it the default. That's all I have. Thanks.

**[27:29](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1649s)** [applause] So happy to take questions. >> Um how do you handle like uh off-the-shelf products that don't accept SPIRE tokens and manage like audit logs for users who are acting on behalf of our agents acting on behalf of a user. >> All right. So what's product you say what what's product under which >> product? Um well I we just have a lot of like off-the-shelf products that don't necessarily accept like a SPIRE token or something like that. >> right all right. Uh yes that's like uh uh except uh that's like a

**[28:17](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1697s)** uh SaaS product or something like that. Yeah uh uh this is a uh uh in this talk we uh uh sorry uh I think uh basically uh handle this sorry Just sorry. Just put this MCP server layer you can put ingress gateway instead of this MCP server ingress gateway to connect other insecure or SaaS product and ingress gateway

**[29:04](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1744s)** check run run policy same as this and policy check is okay that go go is through the insecure product all right. That's basically it. Thanks. >> The the follow-up would just be that that that would work to get you access to the SaaS product but the SaaS products audit logs would then show like a >> Mhm. >> like a service account token or it wouldn't you wouldn't be able to propagate the identity over to your SaaS product. >> right uh >> So I was just curious if you had come up with it. It sounds like these are all like internal apps correct? Like these are all internal APIs? Okay cool. Great.

**[29:53](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1793s)** >> Uh I think thanks. It's depend on how SaaS SaaS product implement authorization logic. So if they implement like ID JUG you can use ID JUG to between ingress gateway and SaaS product but it just implement API key or something like that so so you're accepted you should accept it all right. That's basically it. Thanks. >> Um hello. Thank you for the talk. One question is when the call finally reaches the MCP server, the you're checking for both at that

**[30:42](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1842s)** point at least you've checked both the the backing user identity as well as the agent identity. But any any tips or tricks or recommendations on how to handle users who by their definition of their role within within the application might have very elevated privileges. Like for example to take your example of the the payroll example that you gave. Like let's say let's consider the director of finance or the VP of finance by definition they have very elevated privileges and if they are writing an agent then how would would them it would it be the responsibility of the MCP server to say hey you are a user with with very elevated privileges and you should not be doing this or where does that sort of come in in this sort of solution?

**[31:30](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1890s)** >> All right so you're asking how who responsible MCP server attribute or >> Correct correct like for example as I said like a VP of finance could have very elevated privileges within their organization. So when their agent tries to do something against the backing application using an MCP server then whose responsibility is it to make that like does the MCP server then reach out to OIDC to make the check saying that hey this agent on behalf of Fubar is trying to do these operations should they be allowed like is that check still present or is it not present?

**[32:18](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1938s)** >> So it's a in this talk it's just declaration and MCP server owner just declare these tools like for example in this talk Clarara sorry Sensitvity or Sensitvity sorry where I sorry. Uh it says DVD. So uh sorry. We are uh yeah yeah yeah. Uh it says DVD and there this uh user role or and uh agent clearance uh is uh saved on uh authorization server or in token. So uh you

**[33:05](https://www.youtube.com/watch?v=4T8Sy76WppM&t=1985s)** uh declare uh to tools attribute and user and agent attribute is uh defined in uh authorization server and uh that's role or uh for example uh users role is finance is uh defined as uh human resources human uh something like that. So uh users role is defined uh organization uh management layer. Yeah and agents is uh agent agents attribute is defined by agents team and server attribute is defined server team. All right? Yeah that's basically it. Yeah thanks. >> Yeah.

**[33:51](https://www.youtube.com/watch?v=4T8Sy76WppM&t=2031s)** >> Thank you. Thanks again. >> [applause]
