---
id: 8aI4jmLtKow
title: "DJ Patil | Why AI Drug Discovery Still Runs on Humans"
slug: dj-patil-why-ai-drug-discovery-still-runs-on-humans
conference: ai-council
conference_name: "AI Council (formerly Data Council)"
category: "Practitioner AI conferences"
edition: "Data Council / AI Council"
year: 2026
speakers: []
channel: "AI Council"
duration_min: 19
published_at: 2026-12-08T16:29:36Z
video_id: 8aI4jmLtKow
url: https://www.youtube.com/watch?v=8aI4jmLtKow
youtube_url: https://www.youtube.com/watch?v=8aI4jmLtKow
tags: ["AI"]
topics: ["Enterprise adoption & strategy", "Science, healthcare & applied ML"]
transcript: true
---

# DJ Patil | Why AI Drug Discovery Still Runs on Humans

**Speaker not identified**

`AI Council (formerly Data Council)` · `Data Council / AI Council` · `2026` · `19 min`

`#AI`

[Watch the recording](https://www.youtube.com/watch?v=8aI4jmLtKow) · [Conference site](https://www.aicouncil.com/)

## Description

AI models can propose new drug compounds. So why don't we have the new medicines? DJ Patil, Co-founder and COO of Warp Sciences, says the bottleneck is making and testing the molecules.

Warp Sciences came out of stealth in October with $215M to run the chemistry lab for drug developers. Pete Soderling and DJ talk about why AI still needs feedback from experiments in the physical world, why Warp chose to run the whole lab instead of selling a tool, and how to sell to an industry that won't change how it works for you.

Chapters
00:00 Why don't we have AI-discovered medicines yet?
[03:18] The hard part is making and testing the compound
[06:00] Where drug chemistry happens today
[11:40] Why AI needs experiments, not just a world model for biology
[13:23] Why Warp runs the whole lab (the pizza problem)
[14:29] How to sell to pharma without asking it to change
[16:53] How DJ will know it's working
[19:36] The MVP for an AI-powered wet lab

About DJ Patil
DJ Patil is co-founder and COO of Warp Sciences. President Obama appointed him the first U.S. Chief Data Scientist. He was a founding executive at Devoted Health, and before that he was Chief Scientist at LinkedIn, where he co-coined the term "data scientist."

Follow DJ:
X: https://x.com/dpatil
LI: https://www.linkedin.com/in/dpatil/

About Pete Soderling
Pete Soderling is the founder of AI Council and Zero Prime, the early-stage firm behind it. A software engineer turned four-time founder, he started a data engineering meetup in 2013 that became the first data engineering conference and grew into AI Council. He invests in technical founders at pre-seed.

Follow Pete Soderling
X: https://x.com/petesoder
LI: https://www.linkedin.com/in/petesoder/

About Zero Prime
Zero Prime is the show from the team behind AI Council, the technical conference for people building AI systems. Subscribe so you don't miss an episode.

Follow Zero Prime
X: https://x.com/ZeroPrimeVC
LI: https://www.linkedin.com/company/zero-prime-vc/home/

👉 Sign up for our "No BS" Newsletter to get the latest technical data & AI content: https://aicouncil.com/newsletter

ABOUT AI COUNCIL:
AI Council brings together the brightest minds in data to share industry knowledge, technical architectures and best practices in building cutting edge data & AI systems and tools.

FIND US:
X: https://x.com/aicouncilconf

👉 Sign up for our "No BS" Newsletter to get the latest technical data & AI content: https://aicouncil.com/newsletter

ABOUT AI COUNCIL:
AI Council brings together the brightest minds in data to share industry knowledge, technical architectures and best practices in building cutting edge data & AI systems and tools.

FIND US:
X: https://x.com/aicouncilconf

## Transcript

*3,572 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=8aI4jmLtKow&t=0s)** I'm here today with DJ Patil. He's the co-founder and CEO of Warp Sciences, which is a brand new company that just came out of stealth to help the world discover new medicines with AI. DJ, you've been a friend for a long time. It's great to have you back. >> Thank you. Yeah, good to be back and excited to talk a little bit about why we chose this mission. >> Well, you've had such a wide-ranging career and I always love to see what you're going to do next. And just to catch up our listeners, you've done amazing projects at LinkedIn, the White House, Devoted Health. You also had a couple stints as a venture capitalist investing in the best startups. So I kind of wanted to just fast forward all the way to what you're doing now because Warp Sciences is something you founded alongside a very impressive team. And so

**[0:49](https://www.youtube.com/watch?v=8aI4jmLtKow&t=49s)** I just want to hear it from the horse's mouth. Like what's the opportunity that excites you the most? >> Yeah, there's actually a funny enough there's a through line through all these things over the last 15 plus years. And it really starts with spending a lot of time with people in their living rooms hearing about their healthcare concerns. And the number of times I've spent hearing from a mom with a child with a rare disease, people with cancer or people who are caregivers of cancer. And so one of those things is why we started the Precision Medicine Initiative under President Obama, Cancer Moonshot, all these things is our data plays. And so we've got these phenomenal data plays. We've got and and that's what Devoted Health has really been up to is also has been how do you actually deliver care? And so this feels like

**[1:37](https://www.youtube.com/watch?v=8aI4jmLtKow&t=97s)** unfinished business of how do we help accelerate the process of getting people the new medicines, discover new medicines, and actually do it here in the United States. When you dig into these things and you think about what AI can do in the potential of it and what we're all hoping for it, the question is why don't we have the new medicines now? And what's it going to take for to show up, you know, really a lot faster? And And that's the high line of why we we turn to this portion of health care. >> Makes sense. Yeah, I guess there's a lot of common discussion around if AI is so amazing, like why isn't doing more for us now? And so it's great to hear that you're thinking about going straight to the crux of that. Um

**[2:24](https://www.youtube.com/watch?v=8aI4jmLtKow&t=144s)** >> Is it actually helpful helpful to just kind of talk through a little bit of how we see AI and what everyone's talking about in bio these days? Is it helpful? >> Yeah, that would be great. I'd be fascinated to hear your thoughts on that. >> You know, everyone is talking about oh my gosh, like we're going to find new chemicals and new drugs and new solutions with AI. Think of the analogy of if you hired a three-star Michelin chef and you said, I want you to use AI to come up with the most amazing novel recipes and it can use any product that has ever existed on Earth. And then you're going to open a restaurant and try out that recipe on day one and give it to everybody. >> Well, I do this I do this when I take a picture of the stuff in my refrigerator like every week. >> Yeah, like Well, there's a version of that, but you're like

**[3:11](https://www.youtube.com/watch?v=8aI4jmLtKow&t=191s)** you kind of If you were taste testing and enrolling it out to several thousand people, you might want to taste test it along the way. >> Mhm. >> And so where is the taste testing? Where is the evidence as you go along on this development of a new compound, a new drug? So the thing like is important is like that drug, that compound, that structure that you see it might be toxic. [laughter] It might not bind at like 100%. It might bind at 20% of the rate. If it binds at 20%, that means that you need 5 X the dosage. Every compound is going to have side effects. And then as you change one thing from toxicity, you're going to balance something else. Maybe it's not soluble. And so you go back and forth over time to actually get the chemical compound that then can go into clinical

**[3:59](https://www.youtube.com/watch?v=8aI4jmLtKow&t=239s)** trials. So this whole process of this that I'm talking about, guess where it's all moved to? It's all moved to China. It's in two organizations in China, Wuxi Pharmaron. They're actually quite good, but the problem with that is you're in different time zones. They're not really designed for the AI world that's that's here now for the iterative kind of testing. And there's a lot of IP issues that have been going on. There's been a lot of talk with what's going on in China and just in using the last week here. So what we are really trying to do is we're not there to discover new drugs. We're there to be the key partner to help the drug acceleration process. And so we are the interface between AI doing things with molecules

**[4:47](https://www.youtube.com/watch?v=8aI4jmLtKow&t=287s)** and actually making them in the lab and doing it with a lot of AI and robotics to help accelerate that alongside the chemists. >> So I think it's an important for folks to understand like what the full value chain looks like to really understand this world and and where the lab sits because it feels to me like there's multiple options in terms of should the frontier labs be opening up their own wet labs? Some have, some haven't so far. And so also there's this notion of a CRO, which is a contract research organization. Did I get that that acronym right? >> Organization. Yep. >> Which is an underknown thing or or sort of a piece of the value chain in in biotech. And so maybe explain these different options to folks so that they

**[5:35](https://www.youtube.com/watch?v=8aI4jmLtKow&t=335s)** can get a a full picture of the value chain. >> Yeah. So you're absolutely right that that there's a lot of talk about opening up these labs because I think what everyone has realized is the weak link is not about discovering the compound. The hard part is about actually making the compound and figuring out can you test. Takes something like Gleevec. Gleevec is it's an amazing discovery drug. It's a cancer drug often used for breast cancer or other types of things. And it took about 40 years from the science where somebody saw the Nature paper that's like wow, that's a really interesting scientific result to be like actually here's the compound that you are going to take. So 40 years to get this remarkable medicine. And so in that process you have to do

**[6:23](https://www.youtube.com/watch?v=8aI4jmLtKow&t=383s)** all the lab work, you have to do the real science. There is a major part of the science that is the discovery of this the portion. And then there's the next phase of it to actually make it to come up with it. That is the CRO component. And so we are trying to establish how do we enable the critical infrastructure to help accelerate that drug process and do it back here on our shore. There are multiple types here. You could do this for small molecule drugs. Small molecule drugs are things that you probably think of it. This is not fully accurate, but think of it as something you're going to ingest. Caffeine is a small molecule. Um it is 20 atoms. You have Gleevec, which is about 68 atoms. So these things are not very complex. Then you have antibodies, you have all these things. So there's a big

**[7:11](https://www.youtube.com/watch?v=8aI4jmLtKow&t=431s)** stack, just like we think of a data stack, there is a bio stack, if you will, as you think about these different medicines and compounds. What we are focused on is the small molecule world to start because we think that is where some of the biggest bang for the buck can be done. There's also the other thing is like you might be thinking just micropipettes and doing DNA and all these things. Think of organic chemistry lab. You are boiling things, you're reducing things, some of the compounds are powders, some of them are cocky materials, some of them are gases. This is like real chemistry. There are acids, there are bases, this stuff is dangerous. You do not want to necessarily spill it on you. And And part of this to your point, this is something I don't think people realize about the large foundation

**[7:59](https://www.youtube.com/watch?v=8aI4jmLtKow&t=479s)** models. This stuff is really dangerous. Like you're talking Breaking Bad kind of stuff. So if your model is to do super sophisticated things, you are able to create fentanyl plus plus. You are able to create homegrown testosterone type stuff. You can make sarin gas. And so you don't want to actually have that accessible in the model, but we absolutely do want a super intelligence for science that is going to help us on this chemistry portion of this to actually get to the real compounds faster. >> And so you've elected to be the CRO type entity where you contract out work to other drug developers and and

**[8:47](https://www.youtube.com/watch?v=8aI4jmLtKow&t=527s)** manufacturers. >> contract with us. So we are their critical partner where where as a as a partner, what they are doing is they are working with us. They say, hey, we think we have a new interesting thing. We need to make this go a ton faster. Can we work with you to do this? And we want to do it here in the US. >> And is the choice of this particular relationship model, is this because you think this is the way that you can have the most impact on the most number of people? Is it an economic viability thing? Like what what were the driving factors? Because this this is one thing I see with lots of different AI companies is that they have a choice as to how to inject their AI solution into the market. And sometimes they think, well, we'll just sell this cool AI tool to the

**[9:34](https://www.youtube.com/watch?v=8aI4jmLtKow&t=574s)** existing players. Sometimes they think, oh no, I have to build a full stack service and own the end-to-end customer relationship. So you want to like build your own law firm from top to bottom as AI enabled instead of trying to go sell your AI software to other lawyers. And so I'm just wanted to sort of peel back the covers and get behind like how you made this decision for this particular integration model in this market. >> So a couple of things in there. AI really has a tough time with the physical world in interacting because you don't have the negative signature. That's why it's going to be super awesome at math and other areas. But when you get to physics and chemistry, where you need the feedback systems of reality, that's where it's hard. Experiments have to take place for you to validate a scientific hypothesis. That's the only way. And now

**[10:22](https://www.youtube.com/watch?v=8aI4jmLtKow&t=622s)** a lot of people are going to say, well, we're going to have a world model for biology. I'm like, good luck. Like, try to have a model for the liver. If somebody has fatty liver and you're trying to get a sense of that, the way you do it is by biopsying. It's super hard to get that off of any remote sensing type thing. Even if for those of you that are using Pronova or anything else, super hard to get a clear signal. So to understand if you as Pete are going to metabolize a drug one way versus I as DJ are going to metabolize a drug, we don't have that data yet. We're really far off. That would be amazing if there's a way to do it. I hope we get there someday, but that is the realm of science in the future right now. So what we need to do here is ask ourselves, what does it take to

**[11:08](https://www.youtube.com/watch?v=8aI4jmLtKow&t=668s)** accelerate the science? And our belief is you just actually have to do the experiments. And that's I think that is the portion that you're you're eluding to there is like, are you just going to sell software? Are you selling a model? What I think everyone wants now is the equivalent of to say, if you call and you order a pizza and they're like, sorry, I only do the dough, you got to now take that dough and move it over and call somebody else who does the sauce and then bakes it. That's like crazy. Somebody just wants you to be like, can you solve this problem for us? We absolutely believe and I've certainly believed that there is a world in coming where you're going to have single individuals who are going to be able to identify an awesome potential compound. Maybe that's the next great Gleevec or maybe the next GLP or something. How are we going to enable that one

**[11:56](https://www.youtube.com/watch?v=8aI4jmLtKow&t=716s)** person to move much further into the process rather than needing whole big pharma to do this? And so that's the power of like, how are we democratizing drug discovery in the best ways and not allowing the bad stuff like fentanyl, etc. to take place. >> And and what about the organizational change that might be required in order for your customers to adopt you as a vendor? I I guess my observation would be that in healthcare oftentimes the technology seems to be ready before the organizational forms are. So what is it about this time that you think will succeed where sometimes the healthcare organization at large is very difficult for startups to crack? >> So our approach in doing this when we first got together is the four of us,

**[12:44](https://www.youtube.com/watch?v=8aI4jmLtKow&t=764s)** Kevin Wiele, Mano Poorely, and Saul Saul Reesberg. When we got together and started talking and thinking about this problem, what we realized is we are walking into Pharma's turf. And so we just really have to listen to how they're doing it. And we can't be asking them to radically adopt a new way of thinking and culture. That doesn't work. Same thing we learned at Devoted Health is if you walk into the clinic and you're like, doctors, you're all wrong and this is the new way of doing it, you're dead on arrival. So like there's no difference if you come working with us versus another CRO. We're your service layer. But what we do have to do and what we're focused on is can we do it faster? Can we do it cheaper? And can we give you higher quality results and make

**[13:32](https://www.youtube.com/watch?v=8aI4jmLtKow&t=812s)** it just like such a more seamless process? That's really our goal. >> Well, I know you've always focused on maximum impact in your career. And I was reflecting on your AI Council keynote a couple years ago when you mentioned that technology isn't revolutionary unless it benefits everyone. And so I was wondering if you could comment on that. Like what what does moving purposely look like when you're changing a system that millions of people depend on? >> Yeah, I mean in fact it's baked into our mission to to help discover new drugs faster and do it here in America. Like what are some of the most powerful compounds that we've seen out of small molecules affecting river blindness? Like curing around the world. Taking care of malaria,

**[14:20](https://www.youtube.com/watch?v=8aI4jmLtKow&t=860s)** cancer drugs. Think about Lipitor and the statins. All these are drugs that change the world. The opportunity to find potential cures for Alzheimer's, Parkinson's, so many other things are out there. And if we think about really trying to make sure that we have revolutionary drugs and compounds that are going to change the game for people, we need to make sure that they are actually first happening in real, and two is affordable. And and how do we do that? And the best way that I can think of to do that is to create a super scientific engine that is going to allow that to take place, and then let market forces drive down the costs of these new drugs so that we can have so many more of them

**[15:09](https://www.youtube.com/watch?v=8aI4jmLtKow&t=909s)** that then are going to be able to support the whole country and the world. Like that's that's really what we're after. We need those drugs now. For there's somebody that we love out there that is suffering the side effects of the drug maybe too bad, then there's no other hope. There is no other next phase for them. And that's that's really our mission. We are focused and we are super privileged. We get that. Like that's why we're able to raise a lot of money. That's why we're able to do so many things. We're super privileged. And so we need to use that privilege to be able to actually deliver compounds. And we can do whatever great insights and we can show the robots do things and we can do amazing chemistry. It only counts when new drugs are discovered and they are introduced into the clinic. >> Mhm.

**[15:56](https://www.youtube.com/watch?v=8aI4jmLtKow&t=956s)** >> That is when we can say, yep, we're on the right trajectory. That is the measure. >> So the mission is incredible and the vision extraordinary. And then there's the pragmatic startup founder engineer hat that I put on that makes me want to know what's the MVP for a company like this? Like how do you possibly MVP a robotic AI powered wet lab? And how do you think about early KPIs for this business? >> So the first goal is to actually we're going to start manufacturing compounds. Like we're making real stuff. We have real labs, real chemistry hoods. We have real beakers and pipettes and all the things that you would expect to see in a real lab. We are standing that up as we

**[16:44](https://www.youtube.com/watch?v=8aI4jmLtKow&t=1004s)** speak. We have the robotics first set of processes. And a lot of this is not like on day one that there is a minimal viable product of like the robots aren't just like and now we enter with five finger dexterity things. No, no, no. You don't need that. And it turns out like five finger is kind of like that the sensor technology is not good enough yet for a lot of these purposes because you're in a caustic environment. There's acetone, there's a lot of stuff that are going to etch out lenses and the materials, all these things. And so our real first phase of this is to actually have a real chemistry team. We have a real full chemistry team that is making compounds. The robotics or think of it as like the sous chef. They're doing a lot of the prep work and a lot of the dumb boring stuff that the chemist can't do

**[17:32](https://www.youtube.com/watch?v=8aI4jmLtKow&t=1052s)** or shouldn't be doing. And other portion of this why we want to do this is when you test a compound, you're kind of like testing small end because that's all you're doing time and materials. That's all you can do. What if you could test a thousand compounds at once and be able to test all this range? And so we want to say great, you want to test this as a drug target? Awesome. Let's increase that by an order of magnitude in what we could test. Could we try that? And so that's the direction we're going on right now to the automation is to help begin that scaling to take place. But we'll be making our first real compounds in a full-blown lab very, very soon. I think AI is ready to be really interdisciplinary. Where can we use it in these critical infrastructure things

**[18:19](https://www.youtube.com/watch?v=8aI4jmLtKow&t=1099s)** that the whole country is standing on. >> Yeah, using AI for knowledge work is one thing, but using AI in hard sciences is completely a different beast. And um I couldn't be more excited to see what the actual application models and value creation models are that we come up with as a tech industry to figure this out and how much of the end apparatus we need to own, like where we sort of inject the tech as we discussed. Um these are all very exciting things. And just as you mentioned, just creating a world model of biology doesn't necessarily solve the problem. Like that's a that's some kind of a sledgehammer that may or may not actually get the results that we need. So very excited to to track the future of Warp Sciences and how you decide to operationalize this for the sake of of biology and finding amazing drugs that that will literally save us from

**[19:07](https://www.youtube.com/watch?v=8aI4jmLtKow&t=1147s)** diseases and and and create new treatments for the world going forward. So thanks for your efforts and and thanks for the chat. >> Thank you, Pete. Always appreciate it.
