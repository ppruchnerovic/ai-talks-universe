---
id: Po8vbtuQYO8
title: "AI Writes the Code. Who Reviews the Reviewer?"
slug: ai-writes-the-code-who-reviews-the-reviewer
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 14
published_at: 2026-12-14T10:39:18Z
video_id: Po8vbtuQYO8
url: https://www.youtube.com/watch?v=Po8vbtuQYO8
youtube_url: https://www.youtube.com/watch?v=Po8vbtuQYO8
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "agentic ai", "artificial intelligence", "com331", "developer / engineer", "developer tools", "devops", "devsecops", "kiro", "re:invent 2026", "rossana suarez", "solution / systems architect"]
topics: ["AI in the SDLC & engineering orgs"]
transcript: true
---

# AI Writes the Code. Who Reviews the Reviewer?

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `14 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#agentic ai` `#artificial intelligence` `#com331` `#developer / engineer` `#developer tools` `#devops` `#devsecops` `#kiro` `#re:invent 2026` `#rossana suarez` `#solution / systems architect`

[Watch the recording](https://www.youtube.com/watch?v=Po8vbtuQYO8) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

AI coding assistants now write, refactor, and even review code at scale but who's actually accountable when something breaks in production? This session explores how AI has reshaped the code review process: faster first-pass reviews, AI-generated suggestions, and agentic tools running directly in CI/CD pipelines. We'll examine where AI genuinely improves review quality, where it creates false confidence, and why human judgment remains the deciding factor. You'll leave with a practical framework for combining AI speed with human accountability in your own review process.

## Transcript

*1,371 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=0s)** Hello everyone, my name is Rosana Suarez, Rox, I am tech lead at Naranja X and also at AWS Container Hero. Today I want to talk about AI and code reviews. AI write code. AI also review. Amazing, right? Maybe too amazing. Let's see why. Here is the plan. First, the problem. Later, the demo. Amazing demo. A simple question for your teams. And three actions for your team. Ready? Let's start. Last year, I reinvented where the ****** said, the words are yours, not the tools. Remember

**[0:52](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=52s)** this sentence. I really like this message. AI is great, but we are still responsible. So let me show you something. This is my meme. Okay, welcome to the ROX Multiverse. Here is ROX, the developer. Here is Rox Jusen Kiro, or another co-pilot. And here is Rox Human Reviewer. Three Rox, one problem. Everyone is pointing at someone else, but wait, who checks the AI? Think about it. Today, AI writes code. AI also reviews code, but wait. Who reviews the reviewer? I

**[1:41](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=101s)** have a simple way to answer. Let me show you. Okay, let's start with the problem. It's simple, but it's important. AI is everywhere. Look at this number. This number comes from the Stack Overflow developer service. 90% of developers using AI are planning to use it. But 46% do not trust AI accuracy. And 66% are frustrated when AI is almost right. Almost right is dangerous. It's a fast review. And that is the problem. We need to check the code. Now imagine this.

**[2:30](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=150s)** One AI agent writes the code. Another agent reviews it. The test pass, the beautiful, the pilot is green. Every look is good. But wait, a human approved the pull request in 40 seconds. But did anyone check the risk? Two AI agents can meet the same problem. Better than Google call this verification death. AI write code faster than we can understand it. Now, don't get me wrong. AI is very useful. AI is fast. And it can find mistakes, follow rules, and help with bid and requests.

**[3:19](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=199s)** But AI can also be wrong. Too many comments create noise. And a green pine line does not mean the code is safe. We need evidence. Let's talk about Kiro and how we can use it for code reviews. Here is the idea. Code review is not just a problem anymore. It is a system. We need clear rules. We need clear limits. We need evidence. And most importantly, because a problem alone is not enough. We need a process we can trust. We need human decision. Now, look at this design.

**[4:08](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=248s)** Kira make a plan requiring me design and task. Two independent reviewers using different models. For example, growth and GPT. They review the same. they change separately. Why two? Think about second medical opinion. One model can miss a problem. The other model may find it. We compare the results and check the code again. But remember, two models are no proof. A human still decides. Now let me show you how this work. Look at this float from left to right. First, we open a pull request. A person or AI can open it.

**[5:03](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=303s)** This start kicker action or kicker. Then, you can review this change with the rules we provide. For example, selling files, agent.md, and architecture decisions. It's written finding and evidence. We publish a copy of the pull request, and finally, a human review the result. Now, the developer can see the problem, then can check the code. Kiro doesn't approve. Kiro review, a human decide. Look at these two examples. On the left, the default action has root tools access. This means the AI can use many tools. On the right, we add control, limited tools,

**[5:57](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=357s)** save permission, and separate for comments. Why is this important? Because, say, review only in a prompt is no security. A prompt is just a request. We must control what the agent can do. This is the difference. Now, one important question. Where does Kiro the rules? Our rules live in the repository. We are stealing files, contracts, and architectural decisions. Kiro can read this context with the Confure. This rule helps Kiro find problems in the code. But we must protect these rules from

**[6:47](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=407s)** changing signs, a pull request, and a trustee. Now, let's talk about security. There are three layers, Keto, CI Jobs, Repository. For code review, Keto only needs to read the code. It does no need to change file. We also need to protect our rules and secrets. For example, KIDO doesn't need access to production. And we must be careful with full access. Why? Because more access and risk. The idea is simple.

**[7:35](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=455s)** Give AI only what it needs. Human feedback is very important It's Keto automatic mode We can add comment to a pull request For example We know it's not Keto fix We can ask Keto to fix a problem But my CI review job is different It checks the code It's fine problem But it does not mean fix the code and it doesn't merge the pull request. This is the important difference. Now, the demo. Let's see, action. Let me show you the design. Here is my design. A pull request starts,

**[8:25](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=505s)** the Kiro. Kiro reads, trace the rules, and analyze the change. And validation gate, check the evidence, And finally, human decides. That's the idea. Evidence not approval. Now, here is something important. I separate the review from publishing. We have two jobs. Job one, review the code with limit permission. Job two, check the result and publish it a comment. No valid result means a red check. The gate can say block, but it never say approve. The human makes that decision. So, who reviews the reviewer?

**[9:17](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=557s)** I use four R's, rules. What rules did he use? Rate, what would he do? Receive, what evidence did he give us? And four, responsibility. We're responsible if something breaks for a simple question, anything can use. OK, let's see the demo. This is my demo project. Here is the normal test, key rules, and first code review .nd. It has rules, security rules protect our API, and infinite .nd. The PR, Jamel, let me check, InfraDoneD configure

**[10:06](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=606s)** PRReview, Jamel, two reviewers work together in run, maybe the test in the script, in the test, 77th, okay. Then I push and open a pull request, GigaAction run, they check and look. The test passed. But Keto check. Test okay. And Keto. Finally, Keto check the red. Why? Let's see what Keto found. Now, let's see what Keto found. the pull

**[10:56](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=656s)** requests say a small change but Kirot report let's look at the picture diagrams with hard -coded password and the permission is very big the difference in the code Kirot comments with a different return password, the different pass, and the result is blocked, the test passed, but the code

**[11:45](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=705s)** is not readied. The human decides. Now a framework for your teams is simple. Before you send AI reviewer everywhere, that's it. Step one, prepare all pull requests with no problems. Step two, run the reviewer. And then, step three, compare what did it find, what did it miss, what did it mean. Step four, improve the rules, and test again. Good rules come from real tests. A good AI reviewer needs testing tool. Let's finish. AI can review. Only a person is accountable. this is the message.

**[12:36](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=756s)** Three actions for your team. One, separate writing or reviewing using different models, context, and permission. Two, can you review rules in the repository? Use minimum permission. Three, name the human responsible for the decision. That's it. Start small and improve. Test your process and improve. It is the official docs, Keto, GitHub Action and my demo repository and try with your team. I want to finish with an idea from Simon Williamson, understand your code before you

**[13:29](https://www.youtube.com/watch?v=Po8vbtuQYO8&t=809s)** commit it. I love this idea so remember, if you cannot explain the code, don't approve it. And that's my message for today. Thank you so much. Please complete the service in the app. I am rocks and remember, AI is powerful, but we are responsible. Thank you.
