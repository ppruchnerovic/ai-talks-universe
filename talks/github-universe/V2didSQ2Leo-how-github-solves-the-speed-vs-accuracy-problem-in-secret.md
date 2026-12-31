---
id: V2didSQ2Leo
title: "How GitHub solves the speed vs. accuracy problem in secret detection"
slug: how-github-solves-the-speed-vs-accuracy-problem-in-secret
conference: github-universe
conference_name: "GitHub Universe"
category: "General software conferences"
edition: "Universe 2026"
year: 2026
speakers: ["Erin Havens"]
channel: "GitHub"
duration_min: 11
published_at: 2026-12-21T15:00:32Z
video_id: V2didSQ2Leo
url: https://www.youtube.com/watch?v=V2didSQ2Leo
youtube_url: https://www.youtube.com/watch?v=V2didSQ2Leo
tags: ["github", "git", "git and github", "github tutorial", "how to use github", "github for beginners", "code", "coding", "programming", "developer", "software", "software development", "GitHub Universe", "GitHub Universe 2026", "secret scanning", "github secret scanning", "ai secret detection", "github push protection", "github enterprise", "ghes", "github enterprise server", "erin havens", "erin havens github", "github secret protection", "prevent leaked credentials", "git push"]
topics: ["Security, safety & red teaming"]
transcript: true
---

# How GitHub solves the speed vs. accuracy problem in secret detection

**Erin Havens**

`GitHub Universe` · `Universe 2026` · `2026` · `11 min`

`#github` `#git` `#git and github` `#github tutorial` `#how to use github` `#github for beginners` `#code` `#coding` `#programming` `#developer` `#software` `#software development` `#GitHub Universe` `#GitHub Universe 2026` `#secret scanning` `#github secret scanning` `#ai secret detection` `#github push protection` `#github enterprise` `#ghes` `#github enterprise server` `#erin havens` `#erin havens github` `#github secret protection` `#prevent leaked credentials` `#git push`

[Watch the recording](https://www.youtube.com/watch?v=V2didSQ2Leo) · [Conference site](https://githubuniverse.com/)

## Description

Secret detection has a four-body problem: confidence, speed, performance under load, and cost. Pattern matching is fast and cheap, but it misses credentials without recognizable formats, while hosted LLMs aren’t built for sub-second push latency or air-gapped environments. In this GitHub Universe 2026 demo, Erin Havens shows GitHub Secret Protection’s AI-powered secret scanning bring detection to two new surfaces: push protection, where unstructured credentials are blocked before landing in a repository, and GitHub Enterprise Server (GHES), where detection runs fully on-premises with no hosted LLM required.

Speaker:
Erin Havens, Senior Product Manager, GitHub

Watch more videos from GitHub Universe 2026: https://www.youtube.com/watch?v=AArI948SDz8&list=PLENrlACZ7mnU

— CHAPTERS —

00:00 Introduction to AI-detected secrets
00:13 Historical context of password leaks
03:01 The reality of credential exposure
04:26 Scaling challenges in software development
05:27 Intervening at push time
06:49 Performance of AI-powered detection
08:01 Launching AI detection features
08:59 How the model makes decisions
09:25 Demo of push protection
10:07 Future of secure software development

Stay up-to-date on all things GitHub by connecting with us:

YouTube: https://gh.io/subgithub
Blog: https://github.blog
X: https://twitter.com/github
Insider newsletter: https://resources.github.com/newsletter/

About GitHub
It’s where over 180 million developers create, share, and ship the best code possible. It’s a place for anyone, from anywhere, to build anything—it’s where the world builds software. https://github.com

## Transcript

*1,546 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=V2didSQ2Leo&t=0s)** Hello. Hi, everyone. I'm Erin, I'm the product manager for our secret scanning capabilities here at GitHub. And I'm here to talk to you about AI detected secrets. So in 1979, Maurice and Thompson published a foundational paper on password security. And in that paper, they covered several historical anecdotes. And one of those anecdotes was a story from MIT in the 1960s where there were two administrators. One of those administrators was working on a file that contained all of the user's passwords, and the other administrator was working on a file that contained the login message that was printed after logging into the system. And this went about as well as you think it would.

**[0:50](https://www.youtube.com/watch?v=V2didSQ2Leo&t=50s)** A bug swapped the two files, and when you went to log in to the system, it printed all of the other user's passwords for you to see. And this was one of the first recorded password leaks in history. And just like today, a system leaked the passwords. And then it was up to the people to deal with the cleanup. In their paper, Morris and Thompson went on to describe a system where instead of storing the passwords themselves in a file, you could store a fingerprint of the passwords in a file. So this is essentially placing a tax on the developers compute, so to speak, because you're making it just a little bit harder for the attacker to take advantage of the contents in this file if they happen to get their hands on it.

**[1:39](https://www.youtube.com/watch?v=V2didSQ2Leo&t=99s)** And in fact, Morris and Thompson calculated that even with this, even with this tax on the developers compute, if a attacker has enough compute time and resources, they could still theoretically calculate and guess all of the passwords within this file in the system, and they estimated that it would take one computer back in 1979, 174 years to guess every six character combination in this file. And fast forward to today using a similar password algorithm and a modern graphics card, you can try the same number of guesses with these six character passwords and essentially guess the guess the user's passwords.

**[2:31](https://www.youtube.com/watch?v=V2didSQ2Leo&t=151s)** Even though predictable password can be found much sooner. Of course, you can perform the same number of guesses in about 12 minutes. So essentially, we're in a constant dance between attackers and defenders, where the defenders are continually raising this tax on the compute of attackers, while compute gets much cheaper. But sometimes attackers don't have to use that compute on the guesses. Sometimes they can search for credentials in places where people have already exposed them, so they don't have to guess at all. In a 2023 honeypot study, we found that within two minutes, exposing a public secret, exposing a secret publicly on GitHub.

**[3:20](https://www.youtube.com/watch?v=V2didSQ2Leo&t=200s)** Attackers found that secret and had already started using it, and the attacker didn't have to spend any compute guessing the key. They just had to spend that compute on finding where these passwords would be leaking. And then once the secret is exposed, the attacks on guessing no longer protects it. And once the secret is exposed, regardless of if the attacker found this via guessing for the passwords or they found the password itself looking for it, the the work of dealing with this password now shifts to the people that actually own it. And that involves revoking the credential. Organizational coordination to make sure that the secret can be rolled appropriately, that your applications and services still function as expected. And according to our data,

**[4:10](https://www.youtube.com/watch?v=V2didSQ2Leo&t=250s)** our data suggests that for organizations with a genuine secret leak, it takes on average 40 days to manually revoke and rotate a credential, and roughly 1 in 5 take more than 90 days to do so. But now we add in the increase the increasing volume of software like we heard in the keynote from Jay today, where if we compare quarter two, 2024 to 2026, GitHub is now screening nearly three times as many public pushes as before and pushes. Carrying a credential is growing nearly as fast at 2.6 times. But interestingly, even though the volume is increasing, the one thing that has stayed relatively stable throughout this time is the likelihood of a push containing a secret.

**[5:02](https://www.youtube.com/watch?v=V2didSQ2Leo&t=302s)** So we found that even from Q2 2024, through these nine quarters to 2026, it's hovering around 1 in 212 pushes to contain a secret leaked. So the interesting thing is that that suggests developers aren't actually getting more careless. They're just getting outpaced. So as AI helps developers create more software protection needs to keep up. So where can we intervene? One place is before the push is accepted at push time. If we catch a secret here, the developer can fix it before it reaches the repository. But a check at the push has to earn that developer's attention. We have to earn that interruption, especially when the secret has no recognizable format. And that brings me to what we call the four body problem for secrets,

**[5:52](https://www.youtube.com/watch?v=V2didSQ2Leo&t=352s)** which is precision, cost, latency, and throughput. These are four constraints that in order to put a unstructured. A model that catches unstructured secrets or secrets without a secrets, without a recognizable format at push time, you have to hold all of those four constraints at once. So, for example, we take precision. Here are two files with the same value, but one of those files has a string that looks like a secret, and the other one has a string that is actually a secret. And we need to use that surrounding context now to determine if this is a secret or not. We're already using an LLM based pipeline to perform these judgments, and that was post push. But the question was whether we could bring it before the push at the scale

**[6:42](https://www.youtube.com/watch?v=V2didSQ2Leo&t=402s)** and speed that we would need to run it in the critical path. In this developer flow and our online evaluations, we found that the model is not only small and fast enough to put in the push, but it's also more precise and. It does better in terms of precision, quality and recall, as we put it. So in our online evals, we found that post push alert acceptance or a user defined value of precision increased 11.5%. And this is over the previous land based pipeline. And if we look at offline evals, not only did the pipeline improve precision as well, but it also perceived improved recall by 19%.

**[7:32](https://www.youtube.com/watch?v=V2didSQ2Leo&t=452s)** So it's much faster, cheaper, and the quality of the output is much better with a purpose built model in and production post post scanning, our median execution time was 86% lower, and the model cost over 98% less to serve than LM calls. So in a world where we have a limited amount of tokens, the cost to perform these applications matters. Today we're launching AI detection and push protection, like we mentioned in the keynote. And this is launching for public preview on github.com for customers with secret scanning, because the model can run on a local CPU. We're also bringing it to GitHub enterprise server in JS 3.23. Starting with post push scans. And.

**[8:25](https://www.youtube.com/watch?v=V2didSQ2Leo&t=505s)** This means that customers, even in air gapped environments, can run our AI detection model and find these unstructured secrets without recognizable formats. Next month, we're also bringing this same model to security review and Copilot CLI and the Copilot app. So this is now if you don't have Of secret scouting for enterprises. Developers can still use and leverage our model with the security review agent, and we're also bringing it to Copilot Code Review and the IDE, including VS Code. We've narrowed the model's job to one decision. Is this likely to be a real secret? So the model looks alongside surrounding code context to determine if this is truly a secret or just looks like a secret. And then we return a confidence score based on that.

**[9:17](https://www.youtube.com/watch?v=V2didSQ2Leo&t=557s)** And we were. We trained it on tricky examples like placeholders and test fixtures to help it learn the difference. The model makes that judgment in under two milliseconds per batch. So let me show you an example. Again, this is already something you saw at the GitHub Keynote. But here's an example of push protection running in the UI, where I am accidentally leaking a database password in a file without a special token prefix or a known recognizable pattern. And then our model is running in the order of milliseconds, determining that there is a secret and then blocking that push. And now we can fix it before it reaches the repository and becomes a problem. For decades, we've made attackers spend compute to guess a password.

**[10:11](https://www.youtube.com/watch?v=V2didSQ2Leo&t=611s)** But as compute gets cheaper, our protections need to keep up. Now we can use ours to stop more secrets from being exposed in the first place. And by making models like this smaller, faster, and less expensive to run, we can now bring that protection to more developers and more places. Because we shouldn't ask builders to slow down or build smaller. Our capacity to protect software should grow with our capacity to create it. Thank you.
