---
id: ldhFlABY9Rs
title: "Four days, zero lines: the AI force multiplier with GitHub Copilot"
slug: four-days-zero-lines-the-ai-force-multiplier-with-github
conference: github-universe
conference_name: "GitHub Universe"
category: "General software conferences"
edition: "Universe 2026"
year: 2026
speakers: ["Jeff Doolittle"]
channel: "GitHub"
duration_min: 14
published_at: 2026-11-15T14:36:38Z
video_id: ldhFlABY9Rs
url: https://www.youtube.com/watch?v=ldhFlABY9Rs
youtube_url: https://www.youtube.com/watch?v=ldhFlABY9Rs
tags: ["github", "git", "git and github", "github tutorial", "how to use github", "github for beginners", "code", "coding", "programming", "developer", "software", "software development", "GitHub Universe", "GitHub Universe 2026", "GitHub Copilot", "Trimble", "GitHub Copilot governance", "Jeff Doolittle", "GitHub Actions", "GitHub Actions automation", "developer toil elimination", "tech debt", "tech debt redemediation copilot", "platform engineering", "AI", "GitHub code security", "dependabot", "automated compliance"]
topics: ["AI in the SDLC & engineering orgs", "Coding assistants & agents", "Governance, ethics & regulation"]
transcript: true
---

# Four days, zero lines: the AI force multiplier with GitHub Copilot

**Jeff Doolittle**

`GitHub Universe` · `Universe 2026` · `2026` · `14 min`

`#github` `#git` `#git and github` `#github tutorial` `#how to use github` `#github for beginners` `#code` `#coding` `#programming` `#developer` `#software` `#software development` `#GitHub Universe` `#GitHub Universe 2026` `#GitHub Copilot` `#Trimble` `#GitHub Copilot governance` `#Jeff Doolittle` `#GitHub Actions` `#GitHub Actions automation` `#developer toil elimination` `#tech debt` `#tech debt redemediation copilot` `#platform engineering` `#AI` `#GitHub code security` `#dependabot` `#automated compliance`

[Watch the recording](https://www.youtube.com/watch?v=ldhFlABY9Rs) · [Conference site](https://githubuniverse.com/)

## Description

How do you clear a massive governance backlog without destroying developer velocity? In just four days, Jeff Doolittle of Trimble used GitHub Copilot to build an automated system and rapidly clear the backlog without manually writing a single line of code. In this GitHub Universe 2026 session, you’ll learn how to use AI not just as a coding assistant, but as an architectural force multiplier. You'll leave knowing how to combine automated GitHub Actions with custom Copilot prompts to eliminate developer toil, easily enforce remediation lifecycles, and tackle technical debt across your engineering organization.

Speaker:
Jeff Doolittle, Distinguished Engineer, Principal Architect, Trimble

Watch more videos from GitHub Universe 2026: https://www.youtube.com/watch?v=AArI948SDz8&list=PLENrlACZ7mnU

— CHAPTERS —

00:00 The 436 repository compliance backlog
01:23 The friction of deferred organizational debt
02:29 Building OSS overseer with GitHub Copilot
04:13 Prioritizing human judgment over code generation
05:25 Designing trust and reversible enforcement
06:40 Lowering friction with self-service remediation
08:38 Achieving 100% compliance across repositories
10:29 Turning automation into a force multiplier
12:14 Architectural strategy for eliminating technical debt

Stay up-to-date on all things GitHub by connecting with us:

YouTube: https://gh.io/subgithub
Blog: https://github.blog
X: https://twitter.com/github
Insider newsletter: https://resources.github.com/newsletter/

About GitHub
It’s where over 180 million developers create, share, and ship the best code possible. It’s a place for anyone, from anywhere, to build anything—it’s where the world builds software. https://github.com

## Transcript

*2,386 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=0s)** 30 of our 33 public repositories were out of compliance internally, 406. Every single one of them. Simple rules like fix critical vulnerabilities in 30 days, carry a company approved license. Name a maintainer that we can reach. Some of these are public design system that's used by our integrators. And we were finding security holes sitting in public code. That's not a headline you want to wake up to on a Monday morning. 436 repositories out of 439, and only three were clean. This isn't a story about careless engineers. These are talented people who care deeply about their work. This is a story about a backlog, the kind that every organization has that sits there untouched indefinitely,

**[0:51](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=51s)** because fixing it the normal way would take weeks, months. Once you count the edge cases and nobody has those months to spare. So what did I do? I fixed it in four days. Now, let me be precise about this because it sounds like hype. I wrote zero lines of code. Now stay with me, because zero lines of code is not the point I'm here to sell. It's the setup for a much more useful one. This isn't really a talk, by the way, about compliance. Compliance is just an example. It's about the work your teams keep deferring. I'm Jeff Doolittle. I'm a distinguished engineer and principal architect at Trimble. And one of my side jobs is overseeing open source compliance. They didn't hire me for that, but I'm passionate about it. And we had to solve the problem. So in the next 13 minutes, I'm going to share with you what I actually built, the honest version of how

**[1:40](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=100s)** and a pattern that you can take home and run with the backlog that you have been waiting to address, because you have work that waits to every engineering org. Does anyone, whether you have open source or internal shared repositories, you have to deal with these kinds of things and it's the important work that never gets done. It's the audit that doesn't get run. It's the policy nobody has time to enforce. It's the onboarding that nobody automates. It's unglamorous work. It doesn't ship a feature. It doesn't make the roadmap. And so it waits. Ours was open source governance. Look, the policies are reasonable. Good hygiene. But we had a 436 repository gap between policy and reality. The gap isn't a failure of intention.

**[2:30](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=150s)** It's a failure of friction. You see, nobody had made getting compliant easier. It was just easier to ignore it. There was no signal. There was no path. There was no accountability loop. And so here's the trap a lot of us live in. You can identify the gap quickly and easily, but then building the right system to close the gap takes weeks or months. So it sits and it never gets touched. The cost of building it can't be justified against everything else that's urgent and important. Unless you change the economics of implementation. So here's what I actually did. Day one I didn't open an editor. I wrote a specification constraints Prompts I described what the system should do. It's called the OSS overseer, and I asked GitHub Copilot to implement it. I read what came back, found the problems, tightened the constraints, and went again.

**[3:23](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=203s)** By the end of day one, the loop had produced a system running its first real audit against all 439 repositories. There's plenty of code in the system, so when I say zero lines, I just mean I didn't write any of the lines of code. But there's a lot of code batch queries against GitHub's GraphQL API parallel execution Python, because LLMs love their Python rate limit handling state persisting across runs. None of that complexity went away, but I didn't write it, I decided it. I used the non-deterministic LLM to build deterministic tools and pipelines policy as code, not policy as prose so that no model gets to reinterpret my intention. The code was never the hard part.

**[4:14](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=254s)** Let me show you the part that AI could not do. The first real run surfaced a question should a forked repository from an upstream open source project be held to the same standard as one we authored, requiring a security policy on a on a fork of someone else's system doesn't seem to make us safer. It just creates compliance, theater, and noise. So I had to adapt the policy. So AI was elevating these points of judgment and decision to me to make the decisions. So we adjusted the policy. Forks need an identified maintainer. They need vulnerability alerts on, but they have a different set of policy constraints and rules. More edge cases came. Some teams use code owners instead of maintainers. Both are valid. So I had to accept both. A critical vulnerability and.

**[5:02](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=302s)** A test fixture isn't the same as one in production middleware, so those get reclassified from must fix to should fix. Every one of those was a judgment call about fairness and about risk. None of these were technical details, and the AI implemented each one in minutes. Once I decided what it should be. Now, a governance system that can accidentally break hundreds of repositories might be worse than no system at all. So trust was a design requirement, not merely a feature. When a violation is found, the system opens a GitHub issue with a timeline and step by step fixes. At day 21, the maintainers receive a warning. They can grant themselves a 14 day extension automatically with a label. No administrative work needed.

**[5:52](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=352s)** Only at day 30. After two explicit warnings does anything change at all, and even then nothing is deleted. Public repositories are demoted to internal and internal repositories are demoted to private. Once the maintainer gets compliant again, the repository is automatically restored to its prior visibility level and the most dangerous settings default to off. So when the execution runs, I have to hit the button, the big red button that says yes, go ahead and enforce compliance. And everything's reversible. Everything's repeatable. None of this came from a checklist. It came from asking over and over again, what could go wrong and how do I make the cost of a mistake bounded and reversible? That's judgment, experience, insight and expertise. That's the job now.

**[6:42](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=402s)** This is what actually lands in the repositories, an issue with the specific violations, the deadline and the exact steps to clear each one. Nothing is ambiguous and there's nothing you have to go ask someone about. Prior to building this system, everyone came to me. I briefly had an intern at one point who spent three months clearing our policy violations, and we moved the needle. He left and then we ended up in the situation I just described to you, where everything was out of compliance again. But with this there's the assigned to Copilot button. So we lowered the barrier to compliance so that literally all the maintainer of these 400 plus repositories has to do is push the easy button and Copilot goes to work. And that's what I realized.

**[7:30](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=450s)** That was the insight is knowing you're not compliant isn't enough. We have to show you how to fix it. Because if the path is hard, people will just keep deferring it like they had already been doing. So that system includes that reusable Copilot prompt, so any engineer can drop it in and they get a guided conversational audit. It knows the difference between the public repository rules versus the internal rules. It checks the files, it explains them. It generates the content. It helps them with walk their git history. It walks them through their security settings, everything they need to do to be compliant. And it does not make decisions that aren't. It's to make, for example, it won't choose your license for you. That's up to you. But it will validate that the license you choose fits with company policy. What I've realized in my career is good abstractions put the hard work on the implementer, not the integrator.

**[8:20](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=500s)** But in this case, the hard work took me four days. The maintainer keeps control and the friction disappears. If you want people to adopt a new approach, build the tool and hand it to them. Make adoption easier than the alternative. So what happened day one? We had three compliant repositories, and by day four we had 33. 30 of them cleared every violation in a single week through the self-service prompt. Engineers got the report, ran the prompt, made the changes done. I made the right path, the easy path, and people just started to take it. Now, any number can spike in a week, but I'm still telling this story months later. And here's why. At this point,

**[9:11](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=551s)** our public open source repository stands at 100% compliance. Now there's the window. There's always new dependabot vulnerabilities. Anybody watching the news the past week knows exactly what I'm talking about. Okay, so they might fall out of compliance, but they have that window of time. They go in, they fix it, and they're cleared. Okay. So it stands at 100%. There are so many new internal repositories every day that the number stands at about 75, because at any given time, there's a smattering of new repositories that are coming in. If they don't follow the inner source rules, they get demoted to private. Some of them don't care. Now, by the way, do I care about security vulnerabilities in private repos also? I do, but we leave that up to the maintainers to decide. But once you once the visibility grows, you got to follow the rules. So I don't have to babysit this anymore.

**[9:59](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=599s)** I don't have to chase people down anymore. Are you going to fix your compliance violations? I'm dating myself. What is this? Telephone. Occasionally, I still reach out to maintainers just to continue to build connection and to build community. And this is one of the great things that AI can provide for us is AI can give us more time for the human side of things. I actually get to collaborate in and build community with the maintainers, instead of being the person who's always knocking on their door. Can you please fix your compliance violations? Speaking of human interactions, here's the part I did not see coming and it's my favorite part. Before the automation, the work was tedious, thankless, ambiguous, and never ending. I couldn't have paid people to help me out. I tried to get volunteers, but telling them go audit 400 repositories by hand isn't really

**[10:48](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=648s)** a pitch that anyone is going to say yes to again, except my intern, who was only with me for three months. So once it was clear and it was automated, something shifted. Something changed. The work became visible. People could see exactly what needed doing and why it mattered, and they could see that it was easy now. And so out of nowhere, a team of 12 volunteers, one of whom is sitting in the back, joined the team to begin to maintain this project going forward. So I didn't have to assign anybody anymore. they just raise their hands because suddenly it was easy to get involved and to help. See, that's the thing about a good constraint. It's a fence around a playground. It doesn't trap people, but it gives them the confidence to play in the entire space instead of just in the middle. So the automation didn't replace the humans. It finally made room for more humans to get involved in open source

**[11:37](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=697s)** and innersource at Trimble. One person's judgment 12 people now involved. That's a force multiplier. So the judgment is not automated and the implementation is accelerated. The quality of the systems that we build reflect the quality of the thinking behind the ways we build with agents. AI didn't design the governance model. It executed the sustained reasoning of human judgment. Someone who knew what good governance looked like. So what do you do? You architect the intent and you accelerate the implementation. First, define the intent. Define the intent. Then let the AI implement it. Spend your energy on design the policy, the edge cases. What happens when things break? That thinking is what you're for.

**[12:26](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=746s)** Then encode your expertise into the system. Whatever your team knows that others don't. Deployment steps. Security review API conventions. Package it so your colleagues can run it. Make the implicit explicit. This removes you from the critical path without removing your expertise. Finally, lower friction for the people downstream. Don't build AI tools for people who are already fluent. Build the ones that make the right path the easy path for everyone. So here's your Monday move. This is for internal tools. A complex customer facing system needs a different approach. That's a different talk. Pick something your team has deferred. Not because it's unimportant, but because it's too slow or too expensive to do it by hand. This is exactly where this approach can give you the most leverage the audit,

**[13:16](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=796s)** the policy, the onboarding, the tech debt, whatever it might be. Don't try to build the whole system all at once. Write the specs and the constraints for version one. Run it against your first example and refine. That's what I've been doing with this open source overseer for months now. But the refinements are getting smaller and smaller, and the workload is getting tinier and tinier. So start small. Let the problem teach you what it needs. I'll leave you with this. It's easy to hear zero lines of code and think the human got smaller. But the opposite is actually true because the job was never to write code. The job is to solve problems with as little code as possible. The job is to design systems that solve problems, to find systemic gaps, to make the approach to closing those gaps trustworthy and reversible,

**[14:06](https://www.youtube.com/watch?v=ldhFlABY9Rs&t=846s)** to reduce the friction for everyone downstream. 436 repositories were waiting. And now there's a path. And months later it's still holding. Go find yours.
