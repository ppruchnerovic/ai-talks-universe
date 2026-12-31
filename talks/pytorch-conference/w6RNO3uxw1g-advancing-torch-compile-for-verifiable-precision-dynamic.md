---
id: w6RNO3uxw1g
title: "Advancing torch.compile for Verifiable Precision & Dynamic Shapes - Xiyuan Wang"
slug: advancing-torch-compile-for-verifiable-precision-dynamic
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Xiyuan Wang"]
channel: "PyTorch Foundation"
duration_min: 27
published_at: 2026-11-12T15:43:26Z
video_id: w6RNO3uxw1g
url: https://www.youtube.com/watch?v=w6RNO3uxw1g
youtube_url: https://www.youtube.com/watch?v=w6RNO3uxw1g
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Advancing torch.compile for Verifiable Precision & Dynamic Shapes - Xiyuan Wang

**Xiyuan Wang**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=w6RNO3uxw1g) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Advancing torch.compile for Verifiable Precision & Dynamic Shapes - Xiyuan Wang

This talk presents our work on two challenges for torch.compile with LLMs and multimodal models: precision verification — ensuring numerical consistency with eager execution over long training — and dynamic shape compilation — multimodal models use variable-length text, image, and audio inputs. We share our Ascend NPU benchmarks.
When torch.compile fuses and lowers operators, numerical differences can degrade model quality. Our three-level toolchain catches them: at the kernel level, we reconstruct fused kernels' FX graphs for bitwise comparison; at the module level, we instrument nn.Module hierarchies; at the full-model level, we support online training comparison. The toolchain auto-generates minimal reproducing test cases, cutting debugging from days to under a person-day. Dynamic shapes pervade multimodal models. On GPU, Inductor uses a single compilation pass with runtime dispatch. We integrate a Dynamic Virtual Machine (DVM) into Inductor: it compiles operators into compact bytecode at runtime in microseconds while preserving operator fusion. This allows multimodal models and LLMs with varying input lengths to enjoy full torch.compile optimization.

## Transcript

*2,360 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=0s)** This topic is advancing torch compile for verifiable precision and dynamic shapes. [snorts] Uh in this topic, I'll talk about two problem problems we run into when moving a workaround from eager execution into a compiler. First, uh compiled program may produce numerically different results and the final output does not tell us where the difference began. Second, a kernel configuration that works for one shape may be a poor choice for the next. I'll show how we are approaching both problems in torch compile, making precision precision behavior

**[0:49](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=49s)** easier to inspect and making task selection responsive to changing shapes. So, please take a look at the slide. You might imagine a model that passes eager validation, but starts to drift after compilation. The loss curve tells us something changed, but not what. Did Did the first mismatch become from reduction? Um arithmetic rewrite, a fused kernel, or a graph pass? Checking every layer manually is slow and it is especially painful when the

**[1:38](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=98s)** failure only appears after a long training run. Now, let's take a look at the second scenario. The same compiled function, but now it receives different batch size or sequence length. Tile size affects kernel performance. Ordinary auto-tuning measures configuration in one context and reduces the winner. Reduce avoids repeated searches, but the first shape can be biased the choice for all later shape. You can return, but that adds compilation and startup cost. These two questions shares a particular

**[2:27](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=147s)** learn same. How can we make compiler decision visible and responsive while keeping their cost under control? I'll start with numerical behavior, then come back to shape-dependent turning. Okay, uh this Let's Let's begin the first half. The first half is about uh precision verification. Comparing results at useful compiler boundaries, then identifying the earliest transformation at change zone change zone. To see why those boundaries matter, let's look at how compilation changes floating point execution.

**[3:19](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=199s)** Floating points mm arithmetic is not associate. If a reduction changes the appli- assimilation order, its sequence of rounding operation changes, too. Adding uh three values as A + B, then + C, or B + C, and then + A, may give different answers in finite precision. Fusion can change that order when a reduction is combined with surrounding operations. The compositions and lowering

**[4:07](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=247s)** change arithmetic in other way. A fused multiply and the multiply and performs a multiple cat multiple location and the and addition with one final rounding. If the compiler [clears throat] separates it into a multiply followed by an add, there are now two rounding points. A division can also become a reciprocal followed by a multiplication. D type promotion explicate casts or an FX transformation

**[4:58](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=298s)** can change which precision is used at an intermediate step. And for some operations, the eight and three ton or cube implementations following different as losses. Sorry. None of this automatically means training will diverge, but when a strict eager match it is required, we need to identify and explain the first change. A final tensor or a model level system is too coarse for that. That's why the design starts from observability at multiple compiler

**[5:47](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=347s)** boundaries. Okay, the response has two cooperating parts. First, numerical control. We preserve eager reduction order when required. We test decompositions with up info case cases before and after the right. And if a rewrite cannot meet the required standard, we disable we disable it for that case. The reinfusion we we model eager D-type pro propagating and rounding. Including the intermediate cast that affects the

**[6:36](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=396s)** result. Second, make the precision policy explicit explicit. In the strict model we are designing the we are designing the target is bitwise alignment with select eager reference transformations that has not passed the strict strict test are disabled. Precision sensitive cube operations may use fallback pass under the eight-ton and the three-ton as assurance needs alignment where bitwise equality is required.

**[7:24](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=444s)** Alongside strict model mode a high performance mode can follow the operators accuracy standards will retain the validation validate optimization. Uh please note here that uh this controls has different implementation implementation states and the several remain design targets. Layered comparisons, online detections, and uh automatic single operations reproduction uh what help us evaluate evaluate each mode mode. The pre-precision policy tell us what to

**[8:14](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=494s)** test. The dagger diagnostic tools helps explain failure at the point where behavior first changes. Changes. Okay. This article map for map shows where those checks belong. Let me talk the main pass first. Torch Dynamo observes passion passing execution and uh captures FX graph under guards. AOT auto guards then functionalities the decomposed the graph and separates the forward and backward backward program. Those graph enter the torch inductor

**[9:04](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=544s)** compile region where FX lowering, scheduling, and fusion, and the code generating generation produce the executable pass. From there, the generated work goes through Triton, DVM, or Aten, and some lower libraries, for example, CUDA or cuDNN, uh depending on the operation operation and the backed root. The launcher and the auto turn catch connect compilation to actual execution. This is the main pass from passing to a running kernel. The set column shows the places where precision can be observed.

**[9:59](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=599s)** In the installed checker, comparisons are available for reconstruct of FX reference and the folder regular Triton and DVM kernel pass. The valid check around the individual FX passes LT eager V as a versus after decomposition decomposition graphs. ACR graph capture and some specialized launcher remain actual extension and a misleading reference mapping means uh

**[10:47](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=647s)** comparison is skipped. The solid and dashes outlines communicate that a state are states uh distinction. The engineering value is that each comparison answer one question. Did the this pass pass change the graph? Did the Did the composition change the result or did the generative generated kernel differ from the its reference? When some something fails, we can inspect the earliest boundary that fails instead of treating the entry compiler as one

**[11:41](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=701s)** opaque whole step. Okay. After the kernel boundary, our design occurs executable reference graph to the schedulers view view of program. During lowering the original ATen level operations are record as FX nodes as a associated with scheduler nodes. When the scheduler feels nodes, their traced graph are merged as well. That a merged graph give us a semantic

**[12:30](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=750s)** reference for the fused computation, the parts that will become one kernel. At runtime, the compilation [clears throat] use the same inputs for two paths. Replay the reference graph and run the generated Triton kernel. The outputs are the compared at boundary where fusion occurs. If they differ, we save the associated FX graph and the generative code, which helps reproduce the case. There is also a pre-section simulation step where the policy calls for it.

**[13:23](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=803s)** It uh aligns selected reference operations with the precision behavior expect ex-expected from the generated kernel. Two things to be clear to be clear here. The replayed graph is an executable Triton reference. It answers whether the compiled path matches the chosen eager semantics. It is not an independent [clears throat] aber- arbitrary precision oracle, and a compilation also needs a valid graph and input mapping.

**[14:11](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=851s)** So, coverage and failure behavior will still need a verification for each launcher family. Okay. Okay, here is an example. This example computes variance and mean. Then reduce both results. The code keeps our attention on compilation itself. For this example, the verifier reference graph was more reliable for compilation than native provenance tracing. That's our observation from this case. Border operator and the layout layout uh

**[15:03](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=903s)** coverage still needs evacuation when a reference mapping service to the generative kernel, a mismatch leads back to a compact graph and code. That give us a much stronger starting point for reproducing a model level failure as a standalone case. Now, let's turn to the performance. I'll I'll first describe how we use uh formula to pronounce the auto turn candidate candidates, then show how our host side selector use the current shape to choose

**[15:53](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=953s)** among precompiled tail variants. So uh on a NPU, tail size can make a large difference. A small tail creates many programs and the extra scheduling work. A large tail waste work on tails or puts pressure on one chip resources. The best choice depends on the operation, data type, memory traffic, shape, cores, and even buffer limits. Testing more config-conf-config-configurations improves coverage, but each candidate brings uh

**[16:43](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1003s)** compilation and uh turning cost. A small hand-built uh heuristic set is uh cheaper, but it can leave gas gaps in the search space. The idea is to use measurements to build a better priority. Then, search fewer candidates while staying close to best measured result. The objective is to research uh roughly 1/3 or 1/4 of the turning cost without uh materially hunting kernel performance on the

**[17:31](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1051s)** uh evalu-evalua-uh evaluation set. And we need to measure both the quality of the selected tail and the cost of obtain it. A faster kernel alone does not tell us whether the search was worthwhile. The work around is the workflow starts from real fields the operations. We collect the uh represents tail uh cases from inductor test. Uh touch bench and uh manually added uh workloads. For each one, we keep enough information to explain the search later. Generated generated kernel codes size

**[18:22](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1102s)** hints D-type heuristic type load and reduction metadata metadata. And the turned configurations. Next, we explain the candidates coverage. Addons geometric progression expose the gaps between the configuration that ordinary uh heuristic happens to select. Hardware and operator concentrate concerns with uh still apply. The unified buffer budget rules out to the some tiles. And reductions has shape and a power of two

**[19:13](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1153s)** constraints that pointwise kernel and and lot of points points pointwise kernel do not share. In the data summarized on this slide, and the collection covers more than 400 fused operations and extending the candidates scanning increase the configuration set from about 7,000 to more than 15,000. Then we inject those config- configurations into AutoTVM and benchmark them on real device devices. The measured winner of an operation become

**[19:59](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1199s)** uh reference point in the database. Finally, we fit separate uh inter-repeatable formulas from pointwise and uh reduction workloads using features that has uh plausible hardware hardware [clears throat] meaning. The important part is is the order. Measures first, fit second. The formula is not a substitute for the Oracle. It's learned from a phonetic measured set and it is means to get to the next search. Let's

**[20:45](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1245s)** unpack the pointwise formula. It scales the minimum of three quantity quantities. The larger of bound and wave, the unified buffer capacity, and the total element count. The the resulting X block prediction is mapped to legal candidate configurations. The band term is [clears throat] 17, 000 and 500 divided by a load dependent factor and the bytes per element. It prompts make a lower bound associates

**[21:37](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1297s)** with moving enough work through the memory pipeline. The wave doesn't rise the total element count to the 0.9 5 power after dividing by the 40 vector cores. It It models how much work is needed to make a wave of cores useful. The UB cap is the buffer budget divided by the element size. The loads count plus one term and a staging factor. The total element count keeps the tail from exceeding the work available in a small program problem and the

**[22:27](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1347s)** 0.74 scale factor comes from fitting the observed configurations. So, the structure here is the max between bond and wave means either memory pipeline pressure or core occupancy can demand a large tail. The main operation keep it in sight of the buffer and the and the problem size problem size limits. This structure is interpretative. But, the constants remain um empirical. They describe the evaluated step and the UB term is a budget

**[23:16](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1396s)** estimate, not a measurement of compiler resource allocation. The curve is easy to read from small inputs towards uh to towards large ones. For small n here, uh the total elements count is that of the active upper bound. So, the predicted tail cannot exceed the problem. Once n exceeds the bound level, the prediction enters bound dominates uh pressure. When wave optics bound, the prediction grows again. Limits uh the unify the buffer cap take over. Okay.

**[24:07](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1447s)** Next. Here is a uh concrete example of turning the prediction into a search. Uh suppose we have 1 million elements FP um three three point-wise kernel with two loads. The familiar at X block at about uh 6,064. Reason from a small neighborhood around that uh estimate uh 3,032 6,064 and 8,192. This also give us

**[24:57](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1497s)** uh practical way to improve the policy. If misses cluster around [clears throat] a certain size range or operation family, we add responsive case for just the candidate's neighborhood there instead of expan- expanding the search some uh everywhere. [clears throat] Okay. So, uh We can just skip this This is another example. Okay, the host of familiar tails property addressed the limitation of the uh supported dynamic uh pointwise pass. Ordinary mm auto tune measures a winner in one

**[25:46](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1546s)** context. Later shape can update the grids and the masks, but X block is a compiled time constants in the binary and the runtime cannot re-rewrite that tail. So, a small first shape can leave a poor choice for large inputs. The first open topic is uh portability in mm In principle, the approach does not depends on one loss of uh a lot a lot reasoning or some model. In In practice, the selected tail is sensitive to the fusion strategy. The fusion rules and the hardware

**[26:34](https://www.youtube.com/watch?v=w6RNO3uxw1g&t=1594s)** configuration. So, of of formula, lots of works for one computation needs calibration before it's reused in another. So, both efforts are still evolving. We would especially value feedback from peoples who maintain compiler passes, uh back back end launchers. The contract detail is on the slide. Please reach out with question, use case, or cooperation idea. Okay. So, uh time is out. Thank you for your time.
