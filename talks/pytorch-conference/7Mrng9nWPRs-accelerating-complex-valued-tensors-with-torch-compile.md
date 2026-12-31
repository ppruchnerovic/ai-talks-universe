---
id: 7Mrng9nWPRs
title: "Accelerating Complex-Valued Tensors With Torch.compile - Hameer Abbasi, OpenTeams Inc."
slug: accelerating-complex-valued-tensors-with-torch-compile
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Hameer Abbasi"]
channel: "PyTorch Foundation"
duration_min: 13
published_at: 2026-04-20T20:21:00Z
video_id: 7Mrng9nWPRs
url: https://www.youtube.com/watch?v=7Mrng9nWPRs
youtube_url: https://www.youtube.com/watch?v=7Mrng9nWPRs
tags: []
topics: ["Science, healthcare & applied ML"]
transcript: true
---

# Accelerating Complex-Valued Tensors With Torch.compile - Hameer Abbasi, OpenTeams Inc.

**Hameer Abbasi**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=7Mrng9nWPRs) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Accelerating Complex-Valued Tensors With Torch.compile - Hameer Abbasi, OpenTeams Inc.

torch.compile has been invaluable in accelerating many machine learning and scientific computing workflows. It has become a one-shot way to get free performance for many kinds of programs and models.

However, it comes with its own set of limitations. One of these limitations is that, for a long time, torch.compile didn't accept complex-valued tensors. These tensors have many uses, from quantum mechanics to simplifying the physics for world models. Support for such tensors would accelerate many of these workflows.

In this talk, we will take a journey into the current progress for supporting such tensors in torch.compile; some of the encountered challenges and what we hope to achieve, including some side-benefits for reducing binary size by JIT-ing kernels on demand.

## Transcript

*1,773 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=0s)** Hi, good morning everyone. Nice to see you all. Um, right. So, I have some good news and some bad news. A, um, you will notice that I don't match my profile picture because of the head. Um, positively hairless. Enjoy it while you can. I'm all for a good joke. Yeah, um, good news is it's not cancer. So, uh, bleep cancer anyway, but it's not cancer. It'll grow back. Okay, so, um, my talk is about um, about me. I I love my boo. You know all don't know who that is, my partner. Um, I love my two cats that I have at home.

**[0:46](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=46s)** I love cooking. I love hiking and I love like many of us here wasting a lot of my free time coding. Um, so, uh, I'd like for this presentation to be interactive. So, if you have any question, anything to say, just stick your hand up. I'll point it to you and you can you can say what you want to. Okay? Um, right. Oh, wait. Sorry about that. What the heck did it go? It's not on this. Ah, there. Right. So, um, the problem uh, statement that we're or I'm trying to solve with uh, with PyTorch. Uh, complex tensors cannot be compiled.

**[1:34](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=94s)** So uh I mean like a tensor with a complex data type. Right? Uh, those cannot be compiled at the moment. If you throw those into a torch.compile block, it will graph break at the moment because uh, uh, because while Dynamo knows how to trace them, Inductor doesn't know how to compile them, treat deal with them. And this is one of the places where JAX and TensorFlow are better in performance simply because they do know how to compile uh, tensors with a complex data type. We're trying to solve that and some application examples are, you know, rotary embeddings that you can find in many common LLMs or or, you know, world models or anything

**[2:25](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=145s)** physics-y that you might want to do with your PyTorch installation, right? So, you obviously don't want to have to either, A, have your code be slow or really really write your code in a way that that you have to, you know, really use real tensors all the way. That That would be a nightmare, I think, in terms of code quality. Right. So um the solution that the first step of the solution that we have is a subclass for complex If you've had some experience with torch.compile, you know that you can write subclasses. Alban Desmaison from the meta team has a subclass zoo, uh, a repository that details examples of how to write different subclasses. I think there's

**[3:12](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=192s)** even a complex subclass in there. But that one is for So, good news, there's one in-tree now inside PyTorch and you can use it actually today. Um, assuming you're on PyTorch nightly to to compile your complex code. Um, please try it out. If you run into any like limitations or anything, uh, any rough edges, feel free to reach out. Um, my GitHub handle's at the end of talk. You'll have it soon. Right. Um, so, the the way we do this is we store the real and the imaginary part of the tensor and we just use decomposition to produce another subclass tensor. Or, if it's a real tensor, then we produce

**[4:01](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=241s)** like a regular PyTorch tensor and not a subclass. Right. That's part A. Then, the second part is, uh, there is this open PR to the PyTorch repo uh, where I try to >> [clears throat] >> work with Inductor. Sorry, my throat is a bit bad because I have a cough and a flu. Uh, where I try to, uh, teach Inductor to kind of like recognize where a complex data type is getting passed in and try to, you know, thing, uh, to the subclass. And the same on the way out, right? Um, that's pretty simple to do. It's a pretty small PR. Right. Then, there's a number of, I

**[4:51](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=291s)** don't know, caveats or decision points that are still open. Uh, the the main one is that well, you want this thing to be performant, right? I mean, torch.compile is all about performance. But >> [clears throat] >> if you want to do matmuls to interleave format, the default way that complex numbers are stored, you cannot do that in a performant on GPUs because the matmul units on a GPU do not need know how to deal with complex numbers or complex matrix multiplications. So, uh, while we do deal with it in the subclass in a way that that you actually, you know, can uh, uh, real matmuls, the bad thing about that is is you still get a stride of two on

**[5:41](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=341s)** every on every single element because, you know, you're still using the interleave format. So uh so, you know, you either have to make it contiguous and then make it interleave again or it's a whole mess. So, the way we're considering dealing with that right now is is to make it like non non-contiguous all the way through. So, we just have two separate tensors for the real and the imaginary part. And then, when we're when it actually comes time to, you know, go into the compile block, come out of the compile block, then we reflect to the interleave format so that, you know, you don't have to deal with the subclass. But there's a small problem with that, right? If you want view semantics to work, uh, if there's any view

**[6:30](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=390s)** relationship between the incoming uh just outgoing tensors that or any incoming and any outgoing torch tensors, then you know that so, for example, you're you imagine the following code, right? You pass in a simple complex torch tensor. You mutate it and then you return it, right? This and an input have a view relationship. And if we're we're going to an interleave a non-interleave format storing the uh, the real and imaginary parts separately and then coming back to uh, an interleave format, you know that that view relation So, this is a correctness issue. It

**[7:18](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=438s)** needs to be fixed. Uh, there are a couple of options being discussed. The first one is just disallow views on input tensors, right? Or at least disallow mutations on input tensors. The second thing you can do is detect when there mutations that need to be preserved and actually stick with the with an interleave format for those. Have a separate subclass that actually works with the interleave format in a way that, you know, you have this uh, extra two dimension that that can actually work at the same memory layout. Um, and when that view semantics is not needed, then fall back to the separate real and imaginary parts so that you

**[8:07](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=487s)** have the nice matmul performance that we all know and love from our GPUs. Um, right. Um, there are number of other caveats so that there are a number of ops which are like very hard to decompose for complex numbers. Examples are FFT. Well, you can decompose it in terms of the discrete discrete cosine transform, cosine transform, but even those, you know, they're they're present in in many like CUBLAS or CUFFT libraries or something like that. So, so you have end up having to do the entire thing anyway. Um for for preserving performance on, you know, operations like these, there is no way out. So the

**[8:56](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=536s)** we're doing before with the subclass approach was that Inductor backends like like anything that Inductor emits that takes in an Inductor graph and uh, you know, emits code for it, that doesn't need to know anything about complex numbers. It can just quote unquote work. But we do that for this particular problem, it is very hard to uh, to actually have that work because, you know, discrete sine and cosine transforms, the vanilla forms anyway, are not available in many libraries. So, unfortunately for this one for those of you that Inductor backend code, um, I'm sorry. For this one op, we cannot make it so that you don't have to modify your backend to

**[9:43](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=583s)** work with complex numbers. What that means is that you will need to support the FFT ops in your Inductor backends or those that write Inductor code anyway. Um, right. We can actually get a number of small bonuses out of this. So, right now uh the the torch team is like balking on in introducing support for a lot of different complex number formats or a lot of different d-types in general. So, they blow up the binary size, and that's a valid concern because uh you know, if you talk about torch CUDA, it's just like uh I think about 2 gigs right now on on most CUDA platforms. And if you talk about ROCm, it's close to

**[10:30](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=630s)** like 4 gigs. Um if you're compiling for every single uh GPU But, they don't want to blow up the binary size even more for for good reason. So, So, you know, we have to get around that somehow. And uh I do have this PR up that adds torch.complex32 support, which is like of imaginary parts of complex 16s. The complex Sorry, bfloat 16s. Pardon me. Um Now comes time for the bonus. The bonus is that we're thinking about of uh we're thinking about a scheme in which, you know, each time the first time you call just-in-time compiled instead of, you

**[11:18](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=678s)** know, being baked [snorts] into the binary. This makes it so that, you know, the binary size doesn't blow up when you download it, but you also get, you know, a nice uh you also get a not do not get a not implemented error when, you know, you try to, for example, add tensors. Um this is uh so, currently, this is just talks. It's It's not something that's being implemented uh inside this PR, but it is something that we're planning on doing. Right. Uh I know this talk has been short. I expected the reviewer bandwidth. There has been limited progress. Uh but I hope to have some soon. Um thanks for your ear. If you have any

**[12:07](https://www.youtube.com/watch?v=7Mrng9nWPRs&t=727s)** any questions, you know, I'm happy to take them. Otherwise, I'll take your ear your with me like Hannibal or something. Home. Okay? >> [applause] >> Right. Any questions? Otherwise, I'll just yield to the next presenter. Going once. Going twice. And Thanks for your time, everybody.
