---
id: R1MkIlzcijU
title: "Sunghyeon Jo - Cryptography Under AI Pressure | [un]prompted 2, 2026"
slug: sunghyeon-jo-cryptography-under-ai-pressure-un-prompted-2
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Sunghyeon Jo"]
channel: "unprompted"
duration_min: 20
published_at: 2026-11-24T20:05:33Z
video_id: R1MkIlzcijU
url: https://www.youtube.com/watch?v=R1MkIlzcijU
youtube_url: https://www.youtube.com/watch?v=R1MkIlzcijU
tags: []
topics: ["Governance, ethics & regulation", "Security, safety & red teaming"]
transcript: true
---

# Sunghyeon Jo - Cryptography Under AI Pressure | [un]prompted 2, 2026

**Sunghyeon Jo**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=R1MkIlzcijU) · [Conference site](https://unpromptedcon.org/)

## Description

Sunghyeon Jo, Co-founder & Cybersecurity Researcher, QED Audit; Ph.D. student, Georgia Institute of Technology, speaks at [un]prompted 2, 2026 on: Cryptography Under AI Pressure.

LLMs are contesting cryptography, hard. I found a signing-key recovery attack on TALUS v4, a threshold ML-DSA proposal previewed for NIST's threshold call, using LLM harness. The authors fixed it in v5. I also broke a witness encryption scheme with a polynomial-time message recovery attack, using ChatGPT. On the Poseidon hash, four independent cryptanalysis papers landed within a month, and I got $10K ex gratia for my submission. Meanwhile, LLM autoresearch made proving other hashes like SHA faster, which decreases the need for Poseidon. And Ethereum is moving L1 off Poseidon toward SHA and BLAKE. I also proved which Reed-Solomon parameters are actually safe for SNARK soundness, and now AI autoresearch is driving all of this.
With LLMs, more efficient cryptography will emerge and will be contested super hard, and only the safe ones will survive.

## Transcript

*2,115 words · source: supa (en, exact timings)*

**[0:08](https://www.youtube.com/watch?v=R1MkIlzcijU&t=8s)** Thank you so much and it's an honor to be here. I'm going to talk about cryptography under AI pressure. So you know on October 7th there are two two leading cryptographers tweeted about the predictions of about future of the cryptography and those two are really different. So Matthew Green said that we might lose public key cryptography and Yehuda Lindell said that there is no evidence whatsoever pointing to a break of decade old hardness assumption like elliptic curve cryptography. And there are two very different predictions about the future of

**[0:55](https://www.youtube.com/watch?v=R1MkIlzcijU&t=55s)** cryptography and I've actually spent a few months using AI to testing cryptography and I found that there are three kinds of AI pressure in cryptography. So first one is the tech side. So the AI made finding weak designs and attacks in the cryptography really cheap. And I actually managed to find several attacks in cryptography scheme. I'm going to talk about it later. And the second pressure is about the efficiency. So with AI we can make slow cryptography that are impractical [clears throat]

**[1:43](https://www.youtube.com/watch?v=R1MkIlzcijU&t=103s)** to make it faster and practical cryptography scheme. And third one is mathematical foundation. So we all know that the AI is really good at solving hard mathematical questions and in the way you can proving the stronger security bound and we can know which parameter is safe to use and which parameter is unsafe to use in cryptography in more detailed way. So before I attack uh I test uh cryptography with AI uh I did some vulnerability research and bug bounties with LLM harness in my startup QED and

**[2:33](https://www.youtube.com/watch?v=R1MkIlzcijU&t=153s)** we managed to find complex consensus box on the blockchain. So one of the bugs I found is that the malleability uh malleability bug uh the signature malleability in BLS signature scheme and we can find the complex logic bug in cryptography codes. So this made me think that if we can find this complex logic bug in cryptography we might do the same thing like we can find real attack in the cryptography paper. And it turned out to be true and the first attack I found is on the Talus which is thresholds signing for ML DSA.

**[3:24](https://www.youtube.com/watch?v=R1MkIlzcijU&t=204s)** So ML DSA is uh NIST post-quantum signature standard and Talus is a threshold signature based on ML DSA which is presented in NIST threshold call which is for the candidates for threshold post-quantum threshold signature schemes. So in digital signature uh you can sign any message with private key. And for threshold signature if there are n parties you split the private key into n shares and this TV the threshold then you can only sign the message when the T shares are provided. You cannot

**[4:12](https://www.youtube.com/watch?v=R1MkIlzcijU&t=252s)** assign message with only T minus one shares. And Talos is a threshold signature scheme based on ML DSA. And I found the key recovery attack of Talos V4 with an LLM harness. So the attack is when the T minus one party are corrupted and all other parties are honest, it is possible to recover the key from two uh valid signatures uh by using same nonces. So I reported this um attack to authors in July 13 30 and authors confirmed it. And actually they fixed it

**[5:02](https://www.youtube.com/watch?v=R1MkIlzcijU&t=302s)** a few weeks later. Uh there was no trivial fixes so there was trade-off in design and Talos V5 is published it to few weeks later. So the interesting thing is the way to find this bug is actually the same harness that I found in the bug bounty that I used in the bug bounty in blockchain. So uh I used the LLM harness called Lemma which I used for blockchain bug bounties and it generates hypothesis for the weaknesses of the system. So when I find this bug in Talos I just put the text file of the

**[5:54](https://www.youtube.com/watch?v=R1MkIlzcijU&t=354s)** PDF of the paper PDF and it managed to generate lots of hypothesis and after that the triager the validator checked if it's the hypothesis is real attack or not and it results in only three results, uh, three findings and I found one of them is actual attack of the tallest before and I reported it. Uh, the second one, the second attack I found is about witness encryption. So there is a witness encryption scheme called called ADP based witness encryption that is proposed in ITCS 2020. So the witness encryption scheme is

**[6:46](https://www.youtube.com/watch?v=R1MkIlzcijU&t=406s)** when there is a message M and statement F you can encrypt the message into a ciphertext and the thing is you can decrypt the ciphertext only when you know the witness W such that FW is true. So when only you know the uh, witness of the statement you can decrypt it and if you don't have W then you cannot decrypt it. So the and the assumption is, uh, and [clears throat] it should guarantee that if there is no witness for statement F you should not recover should not be able to recover the message and uh, with LLM I managed to find the polynomial time bit recovery of the message M without W.

**[7:37](https://www.youtube.com/watch?v=R1MkIlzcijU&t=457s)** So and third one is about the Poseidon hash function. Uh, this one is kind of different because I this one is not actually the break the Poseidon hash function but I think it's quite interesting. So Poseidon hash function is designed to uh, make zero knowledge proof faster. Is a cryptography hash function that designed to be proven faster, and it is widely used in blockchain. So Ethereum Foundation made a program called Poseidon cryptanalysis initiative, there was a challenge about the finding Poseidon hash function collision.

**[8:26](https://www.youtube.com/watch?v=R1MkIlzcijU&t=506s)** And I found the collision under the setting of the challenge but challenge and the thing is I kind of cheated on the rule because the rule allows us to choose arbitrary MDS metrics and I managed to find the very special MDS metrics that results in the hash function is has trivial collision. And since it was not the intended solution, I got 10 10K from Ethereum Foundation instead of the awards. But including this cryptanalysis, there are like four more cryptanalysis

**[9:17](https://www.youtube.com/watch?v=R1MkIlzcijU&t=557s)** paper about the Poseidon hash function in August. So this means although there were not full break of Poseidon hash function, it means that Poseidon has serious risk of be broken. And the interesting thing is I actually made Poseidon using Poseidon is actually unnecessary. So Poseidon is made for fast proving, but actually new proving system called made traditional hash functions like SHA-256

**[10:04](https://www.youtube.com/watch?v=R1MkIlzcijU&t=604s)** or Blake3 really fast and cheaper. And the public auto research project called snark.test made it even faster. So like 3.5 times faster. So now you can prove Blake 3 hash function 1.85 million times per second on just one M3 Max which is really fast and enough for zero knowledge virtual machine. So this is actual the second type of pressure which called efficiency. And this efficiency pressure made it made the Poseidon hash unnecessary and it made the sunset of Poseidon hash

**[10:52](https://www.youtube.com/watch?v=R1MkIlzcijU&t=652s)** function in either realm and blockchains. And third pressure is mathematical foundation. And I think the proximity price is a good example of it. So [snorts] the proximity price is like 1 million price by Ethereum Foundation to know much more about Reed-Solomon code safety. So in zero knowledge proof or zero knowledge virtual machine we want to guarantee like 128 bit security. And we know some parameters are safe under like hash assumptions and we know some parameter are unsafe. But there are huge gap between that

**[11:41](https://www.youtube.com/watch?v=R1MkIlzcijU&t=701s)** unsafe and unsafe range that we don't know if it is actually safe or unsafe. And the proximity price is to fully understand this gap. [snorts] And I challenged to the this proximity challenge at the price and I found some result. And also there are also public auto research project called better.code and the and now we know much better bounds with which parameter are safe for general proof and which parameter is not safe with in general in read Solomon code. But you can see there are still a huge gap between it, so there are a long way to

**[12:29](https://www.youtube.com/watch?v=R1MkIlzcijU&t=749s)** go. So let's go back to the first question that predictions. So like will we lose public key cryptography or like will we lose every crypto system? So you know as you notice what the cryptography I broke is not very popular ones. It's pretty new and not used in productions. But of course I challenge for much more like strong cryptography system such as lattice cryptography and I actually set GPT Pro job daily GPT Pro job to find any attacks for LWE problem

**[13:20](https://www.youtube.com/watch?v=R1MkIlzcijU&t=800s)** learning with error problem that is for lattice cryptography and the temperature all failed. [snorts] So let's say simple question that is lattice cryptography safe? I think the answer is we don't know but of course that I'm not the one that challenge the lattice cryptography. There are lots of I think frontier labs and people and attackers challenge a lot for lattice cryptography and LWE problem with hundreds billions of tokens. And I think it could be a evidence that guarantee of some kinds of the safety of

**[14:09](https://www.youtube.com/watch?v=R1MkIlzcijU&t=849s)** the cryptography in like a crypto economic sense. So uh with AI pressure, I think cryptography will change that we cryptography that have attacks once survived with AI battle testing and strong crypto system only strong crypto system will survive with its robustness. And I think even if like popular crypto system is broken, other system that supports same functionality will emerge with uh use of AI and I think cryptography will be advanced in that way. Mm.

**[15:00](https://www.youtube.com/watch?v=R1MkIlzcijU&t=900s)** Yes. Thank you for listening the presentation. [applause] >> Fantastic. Thank you so much. Shungi, any questions? Oh. >> So you're you're presenting several different types of results, results against implementations when we're interested in cryptography, results against public key systems and then also symmetric systems. Where do you see AI doing the most damage? Is it in the theoretical math of public key or more in the incremental tricks of symmetric cryptanalysis? >> Um, yeah. I think AI can damage uh symmetric

**[15:49](https://www.youtube.com/watch?v=R1MkIlzcijU&t=949s)** key system because symmetric key system is considered more safer, and public key system is considered uh For example, like elliptic curve system, we know uh, uh we know uh quantum algorithm for break it. And [snorts] I think the in production symmetric key system is a widely used and AI can actually affected affect on the symmetric key system and yeah I think it could [clears throat] be a lot of damage in the actual production. [snorts]

**[16:37](https://www.youtube.com/watch?v=R1MkIlzcijU&t=997s)** >> Hello so you now have some experience with like breaking cryptography using AI. So in the other sense if you were to develop a cryptography system using AI what like strategies would you take from breaking it with AI to create a new stronger one that like might be more resistant to AI. >> Yeah, so I think there are functionality of the cryptography such as like so I actually tried to find, for example, new crypto system that for new cryptography for indistinguishability of location, which is very strong, but there are no practical construction of it and

**[17:26](https://www.youtube.com/watch?v=R1MkIlzcijU&t=1046s)** there is a functionality; and we can make AI to optimize it much harder and make it practical, and I think with AI assistance we can make like strong cryptographic tools like IO much practical, and we can design it with AI. >> Any other questions? >> I I know you already reached a superhuman level in your skill set. I know you got a gold medal in ICPC for example. Do you see what's the future of cyber cryptography research? For example we have to put our all the

**[18:14](https://www.youtube.com/watch?v=R1MkIlzcijU&t=1094s)** token together create the one new cryptography as a research or is there any area that human can influence their decision in developing new cryptography? >> Um, I think human can direct AI to uh to uh build uh achieved such a functionality and AI to make this problem. But I honestly uh think with this uh fast speed of the AI development, I think AI can find uh actual problems and solve it by itself and uh yeah, and it could be a very risk for cybersecurity

**[19:02](https://www.youtube.com/watch?v=R1MkIlzcijU&t=1142s)** area like if like Frontier Labs have attacks for existing cryptographies. So yeah, it is actual risk that since mathematics mathematics and cryptographies really uh Frontier models and LLMs, even open source model are really good at proving mathematical problems. >> Anything anyone else? All right. Well, let's give a warm round of applause. Thank you so much.
