---
id: g4CZcRAtgpo
title: "Write Once, Run Anywhere: PyTorch’s Generalization Journey - Yu Guangye & Eikan Wang, Intel"
slug: write-once-run-anywhere-pytorchs-generalization-journey-yu
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Write Once", "Yu Guangye", "Eikan Wang"]
channel: "PyTorch Foundation"
duration_min: 31
published_at: 2026-09-24T20:34:20Z
video_id: g4CZcRAtgpo
url: https://www.youtube.com/watch?v=g4CZcRAtgpo
youtube_url: https://www.youtube.com/watch?v=g4CZcRAtgpo
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Write Once, Run Anywhere: PyTorch’s Generalization Journey - Yu Guangye & Eikan Wang, Intel

**Write Once, Yu Guangye, Eikan Wang**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=g4CZcRAtgpo) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

As AI hardware continues to diversify, PyTorch faces a growing challenge: many of its APIs, runtime interface, and test infrastructures remain fragmented and backend-specific, making it difficult for users to write portable code and for developers to support new hardware consistently.
This talk presents our ongoing generalization effort to make PyTorch truly “write once, run anywhere.” We cover three key areas: unifying module-level APIs such as Autocast, Inductor, and Graph to lower the cost of supporting new hardware; introducing torch.accelerator, a unified runtime API for device, stream, and memory management; and restructuring test infrastructure to validate correctness across multiple backends.
Together, these efforts reduce per-backend maintenance burden, improve test coverage uniformity, and establish a scalable foundation for integrating new hardware into PyTorch with significantly less effort and greater confidence.

## Transcript

*244 words · source: supa (de, exact timings)*

**[0:00](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=0s)** Vor Generalisierung Einmal schreiben, überall ausführen. dort. Vor Vergleich Modul. Äh, Verteilter

**[1:14](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=74s)** Optimierer aus Allocator-Generator. Vor Dispatch Operator. Runtime-Schnittstelle

**[2:09](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=129s)** Generalisierungsmodul zurück Ökosystem. Generalis API-Gerät spezifische API. Okay. Beschleuniger zurück mit API zurück Compiler-Stack.

**[4:10](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=250s)** Gerätespezifisch Geräte-Ops überschreiben ihre Geräteschnittstelle. API Rucksack. Doktor Geräteschnittstelle Laufzeit.

**[5:26](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=326s)** Geräteverwaltungs-Stream. Geräteeigenschaftsfähigkeit. Geräteschnittstellen-Induktor verteilt Geräteschnittstelle API. Laufzeit-API Beschleuniger gerätespezifische API.

**[6:43](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=403s)** If-else-Zweig gerätespezifische API US-spezifischer Zweig Backend-Zweig. Code. Beschleuniger Bibliothek

**[7:54](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=474s)** Ökosystem. Einmal schreiben, überall ausführen einmal schreiben, überall ausführen. API und Beschleuniger ausführen gerätespezifisch X. Beschleuniger API. Beschleuniger.

**[9:18](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=558s)** Beschleuniger. CPU. Beschleuniger. Beschleuniger. Vor XP, MPS, HP, privat Backend Programmiermodell. CPU

**[10:29](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=629s)** Beschleuniger. Beschleuniger-API CPU-Beschleuniger-geräteunabhängige API. Touch Menü Operator einheitliche Beschleuniger-API Beschleuniger Gerät.

**[11:45](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=705s)** gerätespezifisch. API Namensraum. Beschleuniger API zurück. Beschleuniger Gegenstück Beschleuniger

**[13:00](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=780s)** . Beschleuniger-Geräte-Gegenstück. Beschleuniger Beschleuniger, die Geräte-API Beschleuniger Beschleuniger API Stream. Stream Programmiermodell.

**[14:36](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=876s)** Beschleuniger Speicher. Speicher. Vor Programmiermodell. Generator Touch

**[16:00](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=960s)** Hauptzweig API. Äh, Ihr Geräte-Stream-Event-Allocator-Generator . OP gerätespezifisch If-else-Zweig XP-Touch-XP-Stream Beschleuniger äh

**[17:41](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=1061s)** einheitliche API Kontext-Manager. Nativer Handle Basisklasse Beschleuniger gerätespezifisch Touch Auto-Trader-zurück wird erfasst,

**[18:57](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=1137s)** zeitloser Stream. Programmiermodell. Warten Aufnahme synchronisiert verstrichene Zeit ID. Basisklassifizierung. erfinden.

**[20:30](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=1230s)** Ausführen Beschleuniger Backend spezifisch. Wiederholung kontemporär. der Code. Beschleuniger-API

**[21:57](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=1317s)** gerätespezifisch gerätespezifisch Gerät Beschleuniger aktueller Geräteindex Beschleuniger. Beschleuniger. gerätespezifische API.

**[23:25](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=1405s)** Geräte-Streaming-Event. Geräteimplementierungsschnittstelle. Schnittstelle. Graph-Implementierungsschnittstelle. If-else-Zweig Framework Beschleuniger. Geräte-Stream-Event-Allocator. Äh

**[24:53](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=1493s)** Generator-Graph Der Test Beschleuniger Modul verteilter Dynamo-Optimierer-Benchmark. Beschleuniger. Es schlägt fehl. API

**[26:24](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=1584s)** und Beschleuniger Jason Das Beschleuniger-Programmiermodell Einmal schreiben, überall ausführen, eine API, jeder Beschleuniger. Beschleuniger . Torch-Beschleuniger-API.

**[28:17](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=1697s)** Migrations-Agent. Agent beschleunigte API. Agent in der API. Hey, wie auch immer Einmal schreiben,

**[29:30](https://www.youtube.com/watch?v=g4CZcRAtgpo&t=1770s)** NX-Beschleuniger ausführen API. spezifische API. Also Beschleuniger TFC
