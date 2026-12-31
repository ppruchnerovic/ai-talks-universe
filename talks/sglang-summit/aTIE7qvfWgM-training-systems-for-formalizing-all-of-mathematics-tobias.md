---
id: aTIE7qvfWgM
title: "Training Systems for Formalizing All of Mathematics | Tobias Gessler, Rishi Malhotra"
slug: training-systems-for-formalizing-all-of-mathematics-tobias
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Tobias Gessler"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-09T18:34:51Z
video_id: aTIE7qvfWgM
url: https://www.youtube.com/watch?v=aTIE7qvfWgM
youtube_url: https://www.youtube.com/watch?v=aTIE7qvfWgM
tags: []
topics: ["Science, healthcare & applied ML"]
transcript: true
---

# Training Systems for Formalizing All of Mathematics | Tobias Gessler, Rishi Malhotra

**Tobias Gessler**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=aTIE7qvfWgM) · [Conference site](https://www.lmsys.org/)

## Description

How do you check a proof that spans thousands of pages? Tobias Gessler and Rishi Malhotra of Axiom Math describe translating mathematics into Lean, using the classification of finite simple groups and the Stacks Project as examples.

They follow an agent through a proof attempt to show what training requires behind the scenes: an execution service that reuses compiled Lean artifacts, a search engine for existing theorems, and an RL system that coordinates those tools across many agents.

Chapters
00:00 Checking proofs at scale
01:48 Translating mathematics into Lean
03:44 Finite simple groups and the Stacks Project
07:16 Infrastructure for training a formalization model
08:44 AXILE and shared Lean builds
10:24 Searching for theorems with Atlas
11:10 Following an agent through a proof
12:26 Coordinating RL training with Snorlax

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,391 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=6s)** Tobias and Rishi. [applause] >> Good afternoon everyone. I'm I'm Rishi and the sister Tobias and we're both members of technical staff at Axiom Math and today we'll be talking about training systems for formalizing all of mathematics. In this talk we'll talk about why we should formalize all of mathematics, what formalizing mathematics even means and the training systems we built for formalizing this math and some of the stuff that Axiom's been doing so far to formalize this mathematics. Okay, so math is being written faster

**[0:54](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=54s)** than it can be checked today. The number of archive math listings per year is growing steadily and it has grown at around 84% from 2022 to 2026 and the main reason we think is because mathematicians are using AI to write their math. So just in 2026 from March to August the number of math papers disclosing AI assistance has gone from 2% to 16%. So and we expect this number to continuously keep increasing. So this begs the question that in a world where mathematicians are using AI to write math and so few of them actually understand this math who is checking and verifying this math

**[1:43](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=103s)** and how do we build more math on top of the math that people are already writing? Axiom's answer to this is formalization. We want to formalize math and specifically we want to formalize it in a programming language called Lean Um and the way we do it is we translate these math proofs into Lean code. And if this Lean code compiles, this proof is correct. So an example here is um the sum of the first n numbers should sum to n * n + 1 / 2. Um now this is a math formula. Um you learn it in high school and it's written for people. Um but the way an AI proves that this is correct is that it first uh writes out a statement and that is the theorem that you see. It says theorem

**[2:31](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=151s)** Gauss um parentheses n colon that and so on. So first you write out the statement and once the statement is down there um you use a series of Lean tactics to actually prove that the statement is correct. So in this case we use the induction tactic. We have a base case um zero which um is trivially solved and then we apply three more tactics, the RW tactic, simp only, and omega to solve the inductive case. Um and so the AI writes out this proof for the math for the Lean theorem and the Lean kernel can then compile this proof and tell us that this theorem is verifiably true. Um so in a workflow like this there are usually two problems or two problems that we want to solve which is um given

**[3:20](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=200s)** math that is written for people. Um how do we first write a theorem that um that is correct that follows the the math written for humans? And so that is the problem called auto auto formalization. And the second one is given this theorem, how do we then prove this theorem? And that is the proving part. So we're training models for both auto form and for proving at Axiom. And um some of the stuff that we have done for auto formalization so far of sorry for formalization so far is we formalized CFG. So CFG was the largest proof in math history. It was worked on by around 100 mathematicians. Um, and it was 15,000 pages across the original proof.

**[4:07](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=247s)** And um, this a lot of the mathematicians um, that wrote this like they don't understand like no mathematician actually understands the whole proof. So and people take this proof for granted to build more stuff on top of this. Um, so we actually formalized this whole proof in Lean. It came out to around 43 million lines of code. And this is the largest Lean formalization so far. Um, the purpose of this was to just check um, if this statement is actually true since like there were 15,000 pages spread across so many journals and we don't even know if it's true or not. Um, but the next project that we did which was stacks um, this was a 7,000 page math textbook um, on algebraic geometry. Um, and the purpose of this was actually to build an efficient reusable library that

**[4:57](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=297s)** others can build on. So um, we wanted to formalize every single statement in this math textbook and make it so that every mathematician that um, wants to use any one of these statements can use use them and build on top of that. And the goal for this project was to unlock way more future formalizations. So um, we ended up formalizing around 16,000 plus definitions and theorems with this project. Um, in this diagram that you see on the left um, the transistor like square that you see is one uh, statement that we wanted to formalize. And but to actually uh, like prove that statement or formalize that statement um, we actually ended up using 20 to 30 other theorems that the model had already proved. So our agents need to be capable of um, indexing large

**[5:46](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=346s)** sections of context and memory to actually prove more and more um, statements as it goes uh, forward in its formalization process. So um, with that I would like to share that the scale of Lean formalizations is increasing exponentially um, over time. So we used to write like thousands of lines of Lean code. This was like used to be written by humans. And then we kept scaling that up exponentially. We got Entropic using AI to formalize Fermat's Last Theorem. Then we got OpenAI with their math repository drop. And finally we got Axiom doing a 43 million line CSG formalization. And to put that into perspective, this 43 million lines of code is larger than the Linux kernel, Fromium, Firefox.

**[6:37](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=397s)** And it's the largest open source codebase ever by lines of code. And in comparison, Stacks is at 15.8 million lines of code. It's again a library that needs to be used by other mathematicians. The most famous Lean library that's used by mathematicians is Mathlib. And that's at 1.5 million, which is much smaller than Stacks. So our agents are very, very capable. >> Yeah, so I'll talk a bit about how we are building agents that are able to produce these proofs at large scale. So there's three main pillars that that are needed. First one being Lean infrastructure to actually compile these large projects. So you can imagine if there's if you have a project that spans like many millions of lines of code,

**[7:26](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=446s)** compiling the whole project is takes quite a while. So it can be up to like multiple hours or even days to compile a single project, even on a very well-equipped machine. And in order to speed that up, we built our own custom infrastructure to compile and compile these proofs at at scale and being able to like efficiently reuse built artifacts across different agent sessions. The other very important part is is search. So one of the main efforts for us with formalization is to actually reuse formalizations that we've previously produced. So it is somewhat trivial to basically go ahead and just like throw an agent at a problem and have it formalize it. But um if you do that um and the agent like proves everything from scratch all the time,

**[8:14](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=494s)** that's like very inefficient, right? Like you obviously always want to build on top of the things that you've previously formalized and produced. And in order to do that efficiently, we've built a um search infrastructure um over over all of the theorems and uh math that's already out there. And the last part I'm going to talk about is our RL infrastructure. We've built a custom um infrastructure called Snorlax on top of uh SQLang and and Megatron um to train uh models that are able to produce these um formalizations. So um first about ExeLe, which is our um lean execution and and compilation engine um for for agents. Um the first thing that we've uh put a lot of emphasis on is is we need to be able to like scale very very easily. So the whole system is designed to basically uh

**[9:02](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=542s)** have like many thousands of agent sessions running concurrently. And um lean compilation by itself is very computationally memory expensive. So we want to be able to share all these build artifacts that are produced um throughout um the agent sessions with each other. So if two agents work on the same projects, you need a way to um share those artifacts and and and reduce the cost of compilation a lot um if you if you scale up um these efforts. And we go even a step further where, inside each, um, inside each ExeLe session, we basically cache the elaboration state of, uh, every given file such that if an agent edits a, a single, um, file multiple times, even the file doesn't get compiled from scratch each time, but rather we build on top of the elaboration state of the

**[9:49](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=589s)** previous, um, edit before the previous edit. And that makes the whole system very efficient and very low latency because if we do RL rollouts or even inference uh at inference time, we want to be able to like reduce the tool call time as much as possible and speed up compilation um yeah. And all this is exposed to the agent uh very very um neatly through um tools that are very close to original lake which is the lean tooling. Um along with some other tools such as verified proofs to prevent re-attacking. Yeah, the second part is is our search engine called Atlas, which basically allows our agents to search over the whole corpus of math that we've indexed, both from informal sources such as, like,

**[10:36](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=636s)** public math papers but also textbooks, for example, as well as a lot of our internal formalizations that we want to build on top of. So if you ask our agent to prove a theorem we first want to see and search if there's already other theorems that have been formalized that we can build on top of rather than always like building the whole thing from scratch and yeah that's what we have at the search for. Yeah, it allows allows agents to do very low latency search across the whole corpus of of of math that is sort of built up in a in a whole in a graph structure. Um, yeah. In a, in a agent trace, this is a simplified version of, of one of our genetic traces. But basically, what we want our agents to do is operate similar to, like, a normal, traditional

**[11:24](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=684s)** coding agents, and also integrate with the custom tooling that we've built. So, leverage the, the search tooling and exile, like our lean structure, efficiently. And the nice thing about mathematics, and Lean in particular, is that you can basically, if you, if you're given an initial theorem, you can basically, you basically know when your proof is correct. So you can have the agent run against the compiler basically and the agent is is going to know when it when the job is done basically. So if the proof compiles if the whole proof compiles without any there there are some caveats but without any compilation errors then you basically know that your your the job of the agent is done. There are some edge cases that you need to take into account and we built some tooling for example if the agent goes

**[12:12](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=732s)** ahead and alters the the theorem, the theorem might suddenly become trivial while even including some minor changes in the theorem. So you uh you need to catch those those cases. Um but uh yeah, we we have a verification engine inside Axle as well. And all of this is integrated into our um RL infrastructure called Snalex where um basically we have one driver that that manages the whole um RL training cycle. Um so our driver is going to sample tasks depending on the current capabilities of our model um such that the tasks are on the edge of the capabilities for the model. And then we have a decentralized system with multiple RL workers where we dispatch um tasks to each uh RL worker. And what the RL worker then does is it's going to schedule um uh sandboxes and run our agent harness.

**[13:02](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=782s)** And um our yeah, our sandboxes are connected to the infrastructure I mentioned earlier which include Axle and Atlas. And by using Axle we like share all the build artifacts across all our different uh agent containers. And uh yeah, our RL workers can um are using SG Lang as our as our inference engine to uh sample rollouts. Um and then yeah, our rollouts can take uh yeah, um can can be long running sessions. And as soon as one rollout's completed, our rollout worker is going to send a completed um completed rollouts back to our driver, which then um once we which which has a queue, and then once we have a whole batch uh for training, we um we yeah, we we we do a training step and uh sync our weights back to our our our

**[13:50](https://www.youtube.com/watch?v=aTIE7qvfWgM&t=830s)** samplers in an async way. Um yeah. Our goal is to um formalize all of mathematics. Um we've already released some very large projects with uh many millions of lines of code and there is more to come. Uh we believe that uh we the current exponential is going to continue for um some more some more time. And the next thing is going to be uh our mission to verify all of code. So yeah, we are we are probably also going to release some some cool things things there very soon. Yeah, if that is something you're interested in, please come talk to us or visit our website or just send us an email and we'd be happy to talk to you. [applause]
