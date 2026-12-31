---
id: UsxvN6dVePM
title: "HiFloat: Democratizing Ultra-Low Precision Training and Inference in... - Yun Zhao & Haonan Zhang"
slug: hifloat-democratizing-ultra-low-precision-training-and
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Yun Zhao", "Haonan Zhang"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:43:26Z
video_id: UsxvN6dVePM
url: https://www.youtube.com/watch?v=UsxvN6dVePM
youtube_url: https://www.youtube.com/watch?v=UsxvN6dVePM
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# HiFloat: Democratizing Ultra-Low Precision Training and Inference in... - Yun Zhao & Haonan Zhang

**Yun Zhao, Haonan Zhang**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=UsxvN6dVePM) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

HiFloat: Democratizing Ultra-Low Precision Training and Inference in PyTorch Ecosystems - Yun Zhao & Haonan Zhang

Standard FP8 formats suffer from frequent gradient overflows and a heavy reliance on complex Delayed Scaling, leading to training instabilities in large-scale PyTorch workflows. This session introduces HiFloat8 and HiFloat4 — an innovative family of tapered precision formats natively designed to match the distribution of neural network weights and gradients. By eliminating aggressive scaling factors, HiFloat enables stable model training and aggressive quantization.
We will demonstrate how we deeply integrated HiFloat into the PyTorch ecosystem, leveraging PyTorch custom ops, Triton-based kernels, and torch.compile for seamless acceleration. Attendees will see live demonstrations of HiFloat-accelerated LLM workflows within DeepSpeed and vLLM on current-gen GPUs. We analyze real-world benchmarks showing that HiF8 achieves final loss parity with FP16 while delivering a 1.5x–1.7x GEMM speedup. Finally, we will outline the open-source PyTorch API roadmap for HiFloat, encouraging community collaboration for next-generation hardware alignment.

## Transcript

*1,381 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=UsxvN6dVePM&t=0s)** Uh, hello, what? Um, um, I'm Draw You, I'm from from Huawei and GCC. And I used to have a co-speaker, but his visa uh he didn't didn't make it his visa, so I'm going to uh make my uh So, I will take the speech here. And I'm going to um introduce about our new data type, the half load. Half load it it it includes half load eight and half load four. So, I'm going to introduce uh in these four aspects. Here we can know the background is the the cool button light of the compute power is the large models, the large algorithm models, and all the models the scale of the models keeps expanding and

**[0:48](https://www.youtube.com/watch?v=UsxvN6dVePM&t=48s)** the storing energy consumption it becomes the button lights. So, we need to do the quantization and we need to do the four base of the eight base the data formats. So, let's me so intro-reduce the half load eight. Uh everyone knows the FP8 is the it consists of sign, exponent, and mantissa fields. Um so, we can know the uh how it has a normal and a denormal different types. And we can we everyone knows that how it computes it to a FP8 uh number. But our half load eight uh we added uh new field, it is a dot field. So, we have the four fields uh four

**[1:37](https://www.youtube.com/watch?v=UsxvN6dVePM&t=97s)** fields and we also have normal and denormal sign. Uh so, I'm going to uh give you a detailed introduction of our half load eight. We uh At first, I'm going to introduce the normal size, normal. We can know the the first line the the when the dot field equals to zero, uh it is a 8-bit format, but you can count to it. There is the nine blocks. You can see the middle blocks of zero. The right number is the hidden state. So, if the dot field equals to 0001 and the hidden state equals to zero, so the exponent is the zero. So, we can uh we can uh calculate the X equals the two

**[2:29](https://www.youtube.com/watch?v=UsxvN6dVePM&t=149s)** to the zero and times 1.m mantissa. The three uh mantissa. So, when dot equals one, the dot field equals 001, so we added a one uh exponent field, which is the sign of exponent field. And also, uh another hidden exponent field equals to one. So, the X uh equals the two to the one and times 1.m. So, it's uh it comes to the same to when the dot equals two. We also have uh have three base of mantissa. But when the dot field comes to three or four, we can know that the mantissa dec-uh decreases. And uh the exponent field increases. Also, when we go comes to the half uh

**[3:22](https://www.youtube.com/watch?v=UsxvN6dVePM&t=202s)** half eight denormal, it it comes to the when the dot field equals to four zeros. And uh there is also uh some mantissa field, those three Ms, but we don't have any mantissa fields here. We can only count that to the two to the M minus 23. So, it represents to the uh exponent field to the uh -22 to -16. So, the half eight adopts the instant uh decode decodable the variable length code to encode the dot field. So, it realized a tapered precision. The next video you can have a uh brief intro the a picture of the tapered precision. We

**[4:12](https://www.youtube.com/watch?v=UsxvN6dVePM&t=252s)** can see we have a four kinds of three kind of like accuracy and one some normal. The high accuracy leads into the e equals to equals to -3 to the three and made accuracy is the four to the seven and the low accuracy is the eight to the 15 and also the subnormal like also called the mono is the man -22 and -16. You can see to the to the right the picture you can see the half eight has a higher exponent field which is -22 to the 15. It is bigger than FP8 and it has the relative the same as the

**[4:59](https://www.youtube.com/watch?v=UsxvN6dVePM&t=299s)** FP16. And also it has the uh the variable the accuracy. You can see the high accuracy and the low accuracy. So with this kind of data type has the has the advantage when in the RM training. But cuz we know that the most of the data in the in RM RM the base and activation less than the -3 to the three two to the -3 or two to three this kind of yes this kind of range. So we put this has here has the highest accuracy. And also if the

**[5:49](https://www.youtube.com/watch?v=UsxvN6dVePM&t=349s)** number is too big or too small we put it's low accuracy. Also apart from the half of eight we have half of four. Half of four has the different it's different but we have a a different from FP4 and FP4. We have a a wider block size and we have a three, uh, three three level, you know, the level one, level two, level three. When it's times two, so we can know that the half of the four has a wider dynamical range. It is um, uh, minus 50 to the 18 has 69 binaries. And the the you can have you can see the have also have a higher accuracy cuz that the the the data is the ice one P2. It's

**[6:40](https://www.youtube.com/watch?v=UsxvN6dVePM&t=400s)** also called E1P E1M2. Uh, so it has a higher accuracy. Here I'm going to introduce about information of the half of eight and four. The first that half of eight pre-training with the scale on the OAM 1B. Uh, uh, here is we use the another training strategy is a delayed scaling. We can see that compared to the BF16, the half of eight has relatively the same accuracy and we can have a uh, it has a higher train It it it it it it uh, saves the the storage. And also we can also train another on the deep stick with three on the 950 DT. We can see that it has end-to-end

**[7:28](https://www.youtube.com/watch?v=UsxvN6dVePM&t=448s)** training latency. It is higher than MSB eight and also uh, higher than BF16. The next I will also use the apart from the training, I will also have the infer results. Infer results on a long head flash. You can we can see the compared to BF16, the FSA achieves 2.6 speed up to the uh, 64 thousand containers. Here is another is another for the multi-model training apart from large language model training. Uh, this, uh, uh, a paper is the, uh, uh, published from, uh, Tsinghua University, and we can know that, in the model, model training, the result, the result

**[8:18](https://www.youtube.com/watch?v=UsxvN6dVePM&t=498s)** in the left, we can see the model is the tested by the Win bench, Win bench result, and it has the relative the same between, uh, from the BF16, and in the right, you can see the have load test has the good sign of stop sign and the panda there. Also there's the Seapreaner printing framework have a later also do this application on the on this framework. I part uh now I'm going to have a uh a have a little for the inference it especially for the inference. Uh we have trained the have a little for uh on number two uh Q and uh 2.5 we can know that uh have a better inference stability than we

**[9:08](https://www.youtube.com/watch?v=UsxvN6dVePM&t=548s)** have before. And last is another inference result we do the large large models on the deep stick with three a long height. So we can know that we have a have load test the native implementation of operator based on torch.npu we can use on the can and from the MS then and the Triton. And you can have mixed the precision solutions of the training and we also have a open source uh ecosystem here. And here is our open source project of the have load ecosystem and it is also open source repositories and you can

**[9:56](https://www.youtube.com/watch?v=UsxvN6dVePM&t=596s)** contact contact us contact us and in the left is the have load website and in the right is the WeChat group. Anyone can scan this QR code to achieve our website to get more information here. Okay, that's it. Thanks.
