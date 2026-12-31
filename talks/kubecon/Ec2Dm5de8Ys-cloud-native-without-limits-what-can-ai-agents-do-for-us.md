---
id: Ec2Dm5de8Ys
title: "Cloud Native Without Limits: What Can AI Agents Do for Us? - Lin Sun, Solo.io"
slug: cloud-native-without-limits-what-can-ai-agents-do-for-us
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Lin Sun"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 16
published_at: 2026-11-12T23:42:05Z
video_id: Ec2Dm5de8Ys
url: https://www.youtube.com/watch?v=Ec2Dm5de8Ys
youtube_url: https://www.youtube.com/watch?v=Ec2Dm5de8Ys
tags: []
topics: ["Agents & orchestration"]
transcript: true
---

# Cloud Native Without Limits: What Can AI Agents Do for Us? - Lin Sun, Solo.io

**Lin Sun**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=Ec2Dm5de8Ys) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Cloud Native Without Limits: What Can AI Agents Do for Us? - Lin Sun, Solo.io

In Amsterdam, we explored what cloud native could do with AI agents, MCP, and a drone controlled through natural language. Now it's time for Drone 2.
What happens when AI agents become a natural part of the cloud native ecosystem? Imagine agents that can debug production issues, analyze token spending, automate routine operations, and even make us laugh, all while interacting with Kubernetes, cloud native tools, and MCP servers through natural language, with humans firmly in control.

This keynote explores what's possible when AI agents become trusted collaborators in cloud native. Through live demonstrations with Drone 2, we'll show how natural language and AI agents can transform the way we build, operate, and experience cloud native systems, pushing the boundaries of what's possible while keeping humans in control.

## Transcript

*2,025 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=0s)** Good morning. Happy day three. How you doing? I still remember back in March in Amsterdam, I stood on the keynote stage and share my perspective. The future of cloud native is aic. As part of that talk, I gave a live demo and fly a tiny aircraft on stage. I was able to get the flying piece working, but my camera was not streaming to the big screen. And after that demo, some of you were so kind and reached out to me. Guess what? The state of your live demo with the camera not fully working

**[0:50](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=50s)** actually reflect the state of AI agents back then. Some of you even encourage me, please don't give up. So, here I am with revision two of the drone. And guess what? This time I have a real pilot with me. Please join me. Welcome Corey. Give him a round of applause. All right. Do you think we will be able to see the camera today? Let's find out. Finger crossed. Can we please switch to my laptop?

**[1:38](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=98s)** Looks like that is the zone footage. Let's fly. Let's put you all on the stage. Can we have some lights on the audience? Awesome. This is amazing. Show me your best energy. I'd love to stand. And whichever audience have the best energy, we're going to take a picture on that area of the audience. Um, yeah. I love the lights. That's a good one. What do you think, Corey? Were you able to get a good uh footage? >> Yeah. >> Awesome. All right. With that, um, we're going to do a little bit magic on my laptop. I love that footage. All right. Um,

**[2:30](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=150s)** today we're going to look at a repository I built uh for this conference. uh it's called imagine and I have a particular branch which is called CubeCon North America NA. So that is my repository and thank you for sending me that picture. I appreciate that. And I'm using Argo CD to push my agents along with a bunch of Kubernetes API resources and extension to my Kubernetes cluster. So you can see it's point to my imagine repository with CubeCon North America with a particular path. Let me just do a sync. Make sure

**[3:18](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=198s)** everything is synced. You never know what's going on, especially when you are live. Let's have a quick review of my Kubernetes cluster. I have uh agent gateway running. I have ago running as you already see. I have agent substrate running. Agent substrate just went to last Friday, I believe. and uh agent substrate have uh ingress and egress running which I'm using agent gateway you can also use envoy as well I have uh the default name space I just keep everything simple the imagine agents are running in the default name space and notice my agents are not

**[4:07](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=247s)** actually running because with Asian substrate you can have your agents stand by and they get activated or resumed consumed when you're actually needing them. So these are my worker pools. So I set up a worker pool to a replica of two which can potentially run way more than two agents. I also have K agent running. K agent just reached 1.0 uh two days ago. And I have what else do I have? Uh I have a bunch of MCP server along with MCP gateway along with a key clock. So we can actually have O going out when we push and calling our MCP server. So um I also have open telemetry for your fans of open teleometry and JGA running in my

**[4:55](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=295s)** cluster. All right, that's a quick overview of what's running in my cluster. So with that, I also want to show you quickly the actors which are the agents instance. Uh right now I have one suspended which I'm hoping to resume that whenever I need the agent. It's called studio. All right. Uh so what we're going to do next is uh we're going to try to activate uh this particular agent. So just to save time I already got the agents and everything deployed through ago. So I'm going to try to activate it. And once it's activated, you can see the actor of the studio is changed to state running and it shows it's just been wake

**[5:45](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=345s)** up and I'm building it specially for this conference. So with that, Corey, I think I got everything you sent to me. So what we're going to do is um drag this picture if that's the right picture. And we got our audience on the stage. All right. Um so what we're going to do is uh because the theme of the conference is cloud native without limit. So what I'm going to do is see if this works. Make my audience fly without limit. All right. And let's see if we can get that working. And uh in the meanwhile we're going to watch how the actor is being gets

**[6:35](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=395s)** created or resumed. In this case, it's not resumed because uh the director uh and the scout is helping to kind of generate a film to make you all fly. Uh all right. Um I'm Okay. H okay. We got a rate limiting arrow. Okay. All right. Let's see if we can fix that. Um so with that, I do have I do have a agent I develop. It's called platform agent in case there's something I need to fix. So, I'm going to hop over to K agent UI and these are the agents that you just saw to help me make you all fly and I'm going to call this platform agent to help me troubleshooting this. I'm going to say um I got let me paste the error. What's

**[7:25](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=445s)** the error message? I think it's called uh reimity exceeded. Change the limit to 1 million tokens just to be really high. I don't think we need that high. Open a PR for me. uh grab the repo from MPAST from the imagine argo CD application we just review together. I hope that will do it. All right, let's see. All right, with that I'm going to fire up to the agent and you should be able to see the agent gets accur uh activated

**[8:15](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=495s)** right here and it's running. It's calling a bunch of MCP tools. So let's have a quick review of the agents uh for this particular agents here uh through agent detail. You can see I'm using um the default uh runtime provided by K agent and it has access to GitHub MCP tools. It also have access to uh some of the Kubernetes MCP uh tools. Uh with that uh we're going to hop back to our chat. Oh, looks like the PR is already ready. Wow. Are you all ready to reveal the PR? >> Yes. All right, let's do it. All right. Um, okay. If we can count correctly. Does that looks good? Can you

**[9:06](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=546s)** all see in the back? Yes. Should we just merge this? Looks reasonable, right? The number looks good. I think we have enough tokens. Hopefully. Yeah. All right, let's do that. Approve. All right. By the way, this is uh agent gateway had a rate limiting policy and apparently our rate limiting token was a little bit low. So, we just increased it to 1 million tokens. Hopefully, that would survive the whole thing. Uh I don't believe we would burn that much token. We'll see. All right, with ago we've synced everything down to my cluster. Now, let's go back to this. I'm going to say

**[9:54](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=594s)** um I think the arrow is fixed. Make my audience fly. All right, let's see if we can do this together. Finger crossed. And in the meanwhile, we're going to watch how the actor is moving. So notice the platform uh actor is already been suspended. We just got the scout actor work uh working and finished. Now hopefully the other uh DP which is photographer director of photographer agent will be uh let's see okay looks like it's running. Um it's just taking a little bit time. Oh this one is also running. And one

**[10:42](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=642s)** thing really really interesting is um you can see um some of the some of the actor are sharing on the same pod. Uh I think it just disappeared. So one of the actor the DP actor was sharing the same pod as either studio or director before I was able to catch that. Um so you can monitor the status through um the at extension for cubectl command to get the actors. You can also view the actors as with k agent. So k agent is completely rebased on agent substrate. So you can see I got two worker pools in my environment. I got a bunch of actor template. Uh you can see the actors running and suspended in my environment.

**[11:30](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=690s)** You can also see the workers. So in Asian substrate the workers are just like regular Kubernetic pods and then you can place multiple actors into uh each of the pod. Let's see how our movie is being produced. All right, it's looks like it's trying to generate the film and rolling out the credits. Um I'm hopefully we will be able to >> Welcome Thank you for being part of the cast. All right. Uh, do I

**[12:37](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=757s)** do I have permission to publish this on my GitHub repository? Yes. Majority wins. Yes. Raise up your hand. All right. I see a lot of hands. I'm going to go ahead and publish then. Publish. All right. Uh because my MCP um server on the publish server was gated by a gateway like agent gateway uh through uh MCP O. So I need to log into my key clock to get the proper token to verify I have the right audience and subject before it can be published. All right, we should be able to see the film now. Now, if you enjoy the show, feel free to go to my repository and you should be

**[13:26](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=806s)** able to see the film uh just pushed by by my agents now. So, uh enjoy. All right. Uh you might be wondering how is open telemetry going, right? We want observability here, too. So with that uh we're going to hop into JGA and to see how is our agents doing from a distributed tracing perspective. So you can see we had two turns with the studio agent. The first 10 we got a bunch of errors and these errors were related. Remember that uh rate limiting error we got if we hop over here uh we can verify hopefully that's r limiting exceeded error. That was the first arrow uh HTTP code 429 we got. And the second one uh if we hop over here that's the one we

**[14:17](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=857s)** ask our studio agent to generate the movie for us. So if you can see uh where we spend most of the time is to actually generate the video to make you all fly uh in the movie. So that's about 45 seconds. I'm using Google's video model to help me to do that. All right, with that, I hope you all had fun. I am so glad to see the drone too and also my agents collaborate together and be able to produce something interesting. It's nice. Six months ago, I couldn't get the camera working. Now, we've come along to so much further than that. We got five agents running in agent substrate and some of the agents

**[15:05](https://www.youtube.com/watch?v=Ec2Dm5de8Ys&t=905s)** also running in K agent. uh on top of the agent substrate. I believe with the right guard rail and the right sandboxing, we could potentially start to trust our agents with more work. With that, I have one challenging for you. What would you want to build tomorrow for things you have never dealt or even imagine to build yesterday? Think about that and let's fly cloud native without limit and see how far we can fly. Thank you so much.
