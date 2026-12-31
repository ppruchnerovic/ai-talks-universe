---
id: dcLy_Tq8LO4
title: "Sketching with code in the age of AI"
slug: sketching-with-code-in-the-age-of-ai
conference: github-universe
conference_name: "GitHub Universe"
category: "General software conferences"
edition: "Universe 2026"
year: 2026
speakers: ["John Maeda"]
channel: "GitHub"
duration_min: 26
published_at: 2026-11-06T15:04:28Z
video_id: dcLy_Tq8LO4
url: https://www.youtube.com/watch?v=dcLy_Tq8LO4
youtube_url: https://www.youtube.com/watch?v=dcLy_Tq8LO4
tags: ["github", "git", "git and github", "github tutorial", "how to use github", "github for beginners", "code", "coding", "programming", "developer", "software", "software development", "GitHub Universe", "GitHub Universe 2026", "GitHub Copilot", "sketching with code", "John Maeda", "QianQian Ye", "p5.js creative coding", "creative coding", "creative coding AI", "prompt engineering", "GitHub Copilot design", "AI assisted creative coding", "computational design thinking", "VS code codespaces", "codespaces creative coding"]
topics: ["Prompting & context engineering"]
transcript: true
---

# Sketching with code in the age of AI

**John Maeda**

`GitHub Universe` · `Universe 2026` · `2026` · `26 min`

`#github` `#git` `#git and github` `#github tutorial` `#how to use github` `#github for beginners` `#code` `#coding` `#programming` `#developer` `#software` `#software development` `#GitHub Universe` `#GitHub Universe 2026` `#GitHub Copilot` `#sketching with code` `#John Maeda` `#QianQian Ye` `#p5.js creative coding` `#creative coding` `#creative coding AI` `#prompt engineering` `#GitHub Copilot design` `#AI assisted creative coding` `#computational design thinking` `#VS code codespaces` `#codespaces creative coding`

[Watch the recording](https://www.youtube.com/watch?v=dcLy_Tq8LO4) · [Conference site](https://githubuniverse.com/)

## Description

AI tools can now generate clean, functional output from a short prompt, but the question is no longer how to write code; it is how to understand what has been made. In this GitHub Universe 2026 session, Qianqian Ye shows why sketching and thinking in code, beyond syntax, is essential when working with GitHub Copilot and open source tools like p5.js. Drawing from teaching creative coding at USC, Qianqian demonstrates how creative coding builds the intuition to shape systems, not just prompt them, and what is lost when that iterative process disappears. John Maeda connects the dots between design, computation, and the creative judgment that AI cannot replace

Speakers:

John Maeda, CVP Engineering, GitHub Design and Microsoft CoreAI Design, Microsoft
Qianqian Ye, Director of Creative Technology and Adjunct Associate Professor, Processing Foundation, University of Southern California

Watch more videos from GitHub Universe 2026: https://www.youtube.com/watch?v=AArI948SDz8&list=PLENrlACZ7mnU

— CHAPTERS —

00:00 Welcome: sketching with code in p5.js
02:56 Navigating AI as a new mother
04:08 The "becoming a mother" project
08:10 Why slowing down matters with AI
11:44 The legacy of Processing and p5.js
15:41 Play, noticing, and future tools
19:12 John Maeda joins: AI, open source, & creativity
19:48 Reinventing Design by numbers today
20:54 The secret to open source longevity
22:10 Open source's role in the age of AI
23:14 Addressing creativity and AI tension
24:46 Hopes for the next generation

Stay up-to-date on all things GitHub by connecting with us:

YouTube: https://gh.io/subgithub
Blog: https://github.blog
X: https://twitter.com/github
Insider newsletter: https://resources.github.com/newsletter/

About GitHub
It’s where over 180 million developers create, share, and ship the best code possible. It’s a place for anyone, from anywhere, to build anything—it’s where the world builds software. https://github.com

## Transcript

*3,421 words · source: supa (en, exact timings)*

**[0:03](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=3s)** Please welcome Chen Cheng Yi. We've all sketched. If you are a designer on paper, if you're an engineer on whiteboard. If you ever had to explain idea to a friend over dinner on napkin, we sketched to find out what do we think? I sketch with code mostly in P5, a free open source software for making videos with just few lines of code. Every visual you will see today is made with P5. Let me show you how I sketch. This is circle one. Line of code. What if it moves?

**[0:57](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=57s)** What if it becomes many. What if they wonder? What if they remember where they have been? What if circles become circle circles? Circles. I started with one circle. I didn't know it becomes something like this. Each version gave me something I can respond to. Each one handed me the next question. Change your number. See what happens. Notice. Change again. That's sketching. If you have ever changed the value to see if something breaks or make a quick prototype, you've done sketching.

**[1:48](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=108s)** Sketching is thinking. Sketching with code is thinking with code. Code is a creative medium like clay. You don't plan the whole path first. You push the clay and the clay pushes back. I'm Chen Chen. I make art with code, mostly in P5. I like P5 for four years. And today I work at Processing Foundation, the nonprofit behind P5. I'm processing. I also teach creative coding at USC. Sometimes my sketch to sketch. Sometimes it becomes installation, a performance, a magic machine. But every project starts the same way.

**[2:37](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=157s)** A simple sketch and a question. For most people, technology is like a black box. You can use it, but you can't see inside or change it. I often describe my work as opening the black box for other people. Two years ago, I became a mother. That's my son's hand. I took maternity leave, and for a few months I didn't touch a computer. When I came back, the way we wrote code had changed forever. I had spent years helping people open their black box, and at that moment I wasn't sure if I was still inside myself. How did I feel? Curious.

**[3:25](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=205s)** Excited about inside it. Afraid. Behind. Already behind. If you have felt any of that in the last couple of years, you are not alone. And I had questions. What's coding now? What's the point of teaching coding? And what am I now? I don't have answers for all the questions. So today I want to think through them with you. When building gets this fast, where does sketching go and what happens if we skip it? In the middle of all the feelings about AI, about motherhood? I started making a new piece becoming a Mother at the end of the world.

**[4:20](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=260s)** It's about my choices. It's a lifelong, mostly unspoken process of becoming a mother, a word most of us in this room might have never heard of. The texts come from a language model trained on my own postpartum writing. So the machine speaks. But in my own words, from my hardest month, some of you in this room might know these feelings too. The title is about bringing new life into a world shaped by climate crisis, war and AI. I studied the way I always do sketching in P5 with just one word. First mother. I started by sketching how newborns first see the world. Blurry, black, white and red.

**[5:14](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=314s)** The blur was also me in the fog of motherhood. I tried different ways to blur the text through legibility. Abstraction. Sketching with different techniques. Different form. It wasn't linear. Lots of back and forth as you can see. Some coded by hand. Some. I use the AI for variations. Lots of versions. Didn't work. Didn't speak to me. I was still searching for the language of the visual that could speak to me. I made the work mostly on my baby napped. Often I had to stop in the middle because the baby just woke up, and somewhere in the middle I was playing with a color run for algorithm from a completely different project. And I tried on the text because why not?

**[6:06](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=366s)** And then I saw something in a corner of one sketch. Something about it kept me pushing the direction, which eventually became the final piece. That was a moment, the work speaking back to me. It felt like the first time when I saw my son at the ultrasound appointment. It wasn't an accurate image of ultrasound, but it was an accurate feeling. I didn't find the algorithm. The algorithm. Find me. If you code, you probably know this to. A bug became a feature and you effects.

**[6:54](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=414s)** When you uncomment out code, you can prompt for surprise. You can only sketch until one find you. Making this piece with the struggle for me. For the productive kind. Sketching is how I found out what I want to make along the way. I realized becoming a mother and navigating I felt the same. To me, hope and uncertainty are the same feeling. These are the 144 sketches I made for this piece. Some coded by hand, some I use, I quit. Coding was never about typing the code. It's about searching, noticing, connecting tools. We keep change, but the process won't.

**[7:47](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=467s)** It's how I connect code to the world I live in. The meaning isn't in any of the single image. It's in the path between them. All the attempt. Squeezed into baby's nap time. And that path is a part that's mine. Whichever tool wrote the code. We talk a lot about building faster, but not much about how we find out what to build. Building is getting easier. Knowing what to build isn't. So today I want to hand you a sketch. I want to hand a pencil to sketch it out together. Software engineering usually goes this way.

**[8:37](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=517s)** You know what you want and you turn the intention into code. AI is making this error very, very short. coding usually goes the other way. You start by code, maybe a circle. As you sketch, you find your intention. Engineering does is to a map on whiteboard, a spike, a demo that sketching. Remember the nap times when I make the sketches I had one hour at most, so I used AI to make lots of versions fast that give me back time for the parts that can be rushed. Sketching, thinking, noticing, and finding the surprise that speak to me. That part shouldn't go fast.

**[9:26](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=566s)** Speed up so you can slow down. Let the AI speed up the building so we can slow down for thinking. But will we we things go faster? Will we slow down or just do more faster? I don't know, but I do know what happens if we don't slow down? Remember the black box? When AI writes code, the code is right there. You can read it any time, but most of the time we don't. For artists, it's a sketch that works, but not really yours. For engineer is diff that paths, but you don't read it. And for new builders, it's the code that works, but you can't change it. Different people. Same habit. Request. Accept. Move on. Code. Become black box again.

**[10:18](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=618s)** Nobody liked it. We just stopped looking inside. I don't believe the problem is a tool. I believe the problem is a habit. I see this most clearly in my classroom. My students do both. Coding by hand lets them play break things. Coding with AI. Let them try ideas they can't build yet. And I noticed something. The students who get something from AI that worked and looked fine, but they still got frustrated. One of the students prompted, can you make it feel like it's made by me? She was holding something finished. I didn't feel like hers. Me isn't something you can ask for. You find it one attempt at a time.

**[11:09](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=669s)** So halfway through my semester, when my students know more about programing and ask them to look inside AI's code, read it, change it, and ask, does it feel like yours yet? What I'm teaching isn't typing the code. It's a path like the 144 sketches are made for the piece. All the attempt it takes to make something yours. That's how you get to made by me. That's what sketching is for. And I'm not the first sketching with code. Some of you might not know. In 1999 at MIT Media Lab, then professor John Maeda created Design by Numbers. So artists and designers can learn to code by making pictures.

**[12:00](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=720s)** If God gives them a way into the black box of coding, it's an honor that John and Jaime on the stage in a few minutes in 2001. John's student, Casey Reyes and Ben Frye built on the idea of design by numbers and created processing, a free open source software made by artists for artists, then for students, educators, designers, engineers. Remember intention to code. In engineering, you usually plan everything before you write a single line of code. That was great when you know what you are building, But that doesn't leave room for exploration, invention play. So processing is built for another way. Code to intention. Software for sketching with processing.

**[12:54](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=774s)** Artists could use code as their brush and see where it took them. The process just become as important as the outcome. The code. Every program. Sketch. Write few lines. Code. Press play and see what happens. Processing. Open the black box a bit wider. In 2013, Lauren Lee McCarthy created a P5 to bring processing to the web. She believed that technology shouldn't be a black box. It should be something you can look inside, change, and make your own. And she made P5 to open that black box. And opening the black box was never only technical. It's also about who gets invited in. When Loren opened the P5 project to rotating leadership model,

**[13:44](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=824s)** I was invited in even though I wasn't a software engineer. P5 community explicitly welcomed women, people of color, LGBTQ plus community, and folks with disabilities who are historically excluded from computer science and engineering. Millions of people came in. Quick question. When you open the P5 coding editor, what do you think the default file name is? Raise your hand if you think it's script.js. Raise your hand if you think it's app.js. It's actually sketch.js. Oh. From the first second, P5 tells you it's time to explore.

**[14:37](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=877s)** It's a small detail, but tools shape what we think this year. P5 removes friction that keeps people out, but it keeps the friction that teaches you the productive kind of struggle. It's easy, but not too easy. This year, processing turns 25, and this piece celebrating it is made in P5 by Todd Macnutt. Over the years, the community has made art installations, performed, taught, and built tools for each other. What's interesting is not what processing and P5 can do. It's what people chose to do with them. Every example, tutorial, shirt, sketch,

**[15:26](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=926s)** a path worked by someone and left behind for the next person. It's still free and open source on GitHub maintained by the Processing Foundation and thousands of contributors around the world. Earlier this month, my son and I were playing magnetic tiles. I kept hoping he'd build something a rocket, a castle. He didn't. He just moved them around. And then a ray of sun came through the window and hit the tile. This appeared on the wall. He wasn't trying to make it. Neither would I. He was just playing. But the play found something. My goal was to never have found.

**[16:15](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=975s)** He played. I noticed. That's what a sketch is. Playing and paying attention. Lately I have been playing with my own kind of magnetic tiles. My partner and I sketched across screens like one big piece of paper. Every video you will see is generative in response to the shape of the screen and how the screens are arranged. We sketch the P5 and AI and we kept building on each other's sketches. Not too long ago, this would have been really hard to build. It's so much easier now when the hard part got easier. It gives us back more time for sketching, exploring, playing. When AI builds things so fast, sketching is a slow part.

**[17:07](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=1027s)** That was making time for. That's how we found out what we were making and how the work becomes ours. When building with AI, it can feel very lonely. Just you and your agents having a party. But your best collaborator might not be the agent. It might be the person sitting next to you right now. So here's the future of creative tools. I'm excited about tools that speed up the repetitive parts so we can slow down to sketch, to think, to explore tools that give us next questions, not only answers, tools that help people find themselves in the work as makers, not only users.

**[18:00](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=1080s)** AI can help me sketch, but I don't want it to do all the thinking for me. I want it to help people feel what I felt in the moment of the ultrasound text. The moment when I found out what we are making for artists, for engineers, for people building for the first time, and for my son. Someday I don't know what he'll build. Maybe his own tool. I hope he builds the way he played that morning, playing, paying attention and let the slow parts be slow. What we build ends up shaping us. I started today with a circle, and the history started with John Maeda,

**[18:49](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=1129s)** designed by numbers on processing 21st birthday. It feels like a full circle to share this stage with him. So let's get some answers together. Please welcome John Maeda. Well, I have seen that talk five times now, and each time I find something new, I notice the audience was smiling at different moments. So that was a beautiful thing. I come from the world of design and art, but I am now a someone who leads design and design engineering at GitHub and Microsoft IE. But art and design are near to me. The difference between design and art is.

**[19:38](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=1178s)** Design is about making the solutions and art is about making questions. And I think the questions you've asked with processing. Yeah. Moving. Yeah. So John, like I mentioned in the talk you meet, you may design by numbers so artists could learn programing by making pictures. If you reinvent design by numbers today, 27 years later, what would it look like? Well, it's important to remember that I almost killed processing. I had grad students who had a better project than thing I made designed by numbers, and luckily I left them alone. And from that moment I realized, never listen to your boss. They could be wrong. And processing really taught me the importance of the open source community. So we're excited. GitHub we have released something called GitHub replica.

**[20:33](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=1233s)** It does a lot of reinforcement learning. It's an open source design harness to enable you to do the kind of things you hope to do in prototyping playgrounds, but. Q I was just like, just like backstage, I saw the teams, whatever thing about Emacs is 50 years old, who knows what Emacs is? Emacs. Yes. Right. If there's old processing it, 25 years old. So how does an open source community keep something lasting for that long? What's the secret? I think the secret is one of the most obvious. One. Community effort and processing wouldn't last without community. The artists, educators, students. But the community alone wouldn't keep the lights on. Earlier I mentioned that processing is a nonprofit and we have thousands of contributors, and most of them are volunteers.

**[21:26](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=1286s)** So it's important to not realize that sustainable funding is crucial to keep the software going and maintain it. Open source tools like P5 and processing are digital public infrastructures. You don't notice them when you know it's kind of like a roads and bridges. You don't notice they are there until they are broken. So it's important to invest in the maintenance of those tools. And AI tools are really good at P5, partly because the community has written 25 years of code tutorials and materials online. So it's on all of us to keep investing in the infrastructure that everybody builds on. So, John, you've worked at the intersection of design technology for decades,

**[22:21](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=1341s)** and what do you think the role of open source community plays nowadays in the age of AI? Is the world changing? Is it more important than ever? Well, you know, like when I watched Ben Fry and Casey Riess make processing, I really underestimated the power of community. And later on, I worked in the WordPress open source community, where I learned that pH stands for people helping people. And so if anything, I'm just sort of optimistic that the open source world is the way of how we should do things in general, in society. And I'm really excited how at GitHub we care so deeply about open source. Now, if you I was just I really watched Q's talk five times, and each time it's like I find something new

**[23:10](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=1390s)** because it asks questions about creativity and the tension of creativity in the age of AI. So how do we address this tension? Q A tension of creativity and AI. Yeah. Like I said earlier, I think this is still about what human placed in that. I think that's the most important part. It's like what I showed on the sketch here. This is actually, I made this P5 sketch inspired by coffee rings that people left behind on coffee table after long conversations. And it shrinks are left after you had a great conversation. And the interesting thing is when those circles connect. And I think that's what collaborating with people, making tools for people meant to me.

**[24:00](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=1440s)** And this is how I felt about the processing community. I think when we talk about the tension, I also often feel like the answer is somewhere about the community, about the people. So in closing, any grandparents out there, I'm a grandparent. Grandparent. Yes. Right. I mean, when you see the sonogram like my. I'm A third one is coming. But when I saw Q's presentation and it had that super mother vibe, it's very moving. Like I, I moved to Seattle to work at Microsoft because my parents were in the late 80s. My mother died three months ago. And I think about that connection and how it's no longer there. So just for those of you who have parents that are still alive and you kind of like them, please call them tonight.

**[24:50](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=1490s)** But when you think about your own son, what do you hope for your son in this age of AI and creativity? Just to close it all off. Well, I was giving the talk. I wasn't thinking about what I need to talk. I was thinking about my son because I haven't left him this long for a long time. Like I mentioned in the talk, I hope one day he might build his own tool. And I hope he builds a tool that help him think, not think for him tools that he felt like that space for him to play, to explore, like the magnetic tiles. And I hope he builds tools for people with people. That's how I felt about the processing community. And like when you talk earlier about the tension of AI creativity, I think the answer is somewhere maybe, you know,

**[25:40](https://www.youtube.com/watch?v=dcLy_Tq8LO4&t=1540s)** with the people sitting next to you right now. That's what I mentioned in the talk. So I hope he finds a real connections with other people while AI tools is, you know, taking over in a lot of parts of his future life. And I started to talk today with just one circle. Look how many circles we have now. And I hope the future of tools will leave space for him to add his own circle. Yeah right. Thank you Carol. Thank you everyone.
