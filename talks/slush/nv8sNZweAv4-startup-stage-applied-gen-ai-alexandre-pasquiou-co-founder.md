---
id: nv8sNZweAv4
title: "Startup Stage: Applied Gen AI - Alexandre Pasquiou, Co-founder & CEO, NEURALK | Slush 2026"
slug: startup-stage-applied-gen-ai-alexandre-pasquiou-co-founder
conference: slush
conference_name: "Slush"
category: "Business & industry events"
edition: "Slush"
year: 2026
speakers: ["Alexandre Pasquiou"]
channel: "Slush"
duration_min: 11
published_at: 2026-11-27T08:06:45Z
video_id: nv8sNZweAv4
url: https://www.youtube.com/watch?v=nv8sNZweAv4
youtube_url: https://www.youtube.com/watch?v=nv8sNZweAv4
tags: ["Helsinki", "Finland", "Startup", "Pitching", "Scaleup", "Technology", "Entrepreneur", "VC", "Investor", "Tech", "Festival", "Event", "Conference", "Nordics", "Scandinavia", "Europe", "Venture Capital", "Innovation", "Growth", "Business", "Slush 2026"]
topics: ["Classic ML & data science", "Enterprise adoption & strategy"]
transcript: true
---

# Startup Stage: Applied Gen AI - Alexandre Pasquiou, Co-founder & CEO, NEURALK | Slush 2026

**Alexandre Pasquiou**

`Slush` · `Slush` · `2026` · `11 min`

`#Helsinki` `#Finland` `#Startup` `#Pitching` `#Scaleup` `#Technology` `#Entrepreneur` `#VC` `#Investor` `#Tech` `#Festival` `#Event` `#Conference` `#Nordics` `#Scandinavia` `#Europe` `#Venture Capital` `#Innovation` `#Growth` `#Business` `#Slush 2026`

[Watch the recording](https://www.youtube.com/watch?v=nv8sNZweAv4) · [Conference site](https://slush.org)

## Description

Alexandre Pasquiou, co-founder and CEO of NEURALK, explains why LLMs struggle with tabular data and why enterprises need a different kind of foundation model. NEURALK's tabular foundation model makes predictions straight from databases and spreadsheets, replacing slow, expensive custom data science projects.

Slush is the most founder-focused event on Earth, delivering actionable company-building advice while bringing together the who’s who in startups and tech.

Slush will be back on Dec 1–2, 2027 in Helsinki, Finland.

Stay in the loop:
slush.org
x.com/slushhq

## Transcript

*1,525 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=nv8sNZweAv4&t=6s)** [music] >> Hi everyone. I'm Alex, CEO and co-founder of Neuralink. And before building Neuralink, I was doing a PhD in computational neuroscience. Spent a few years pre-training language models to better understand your brain. In particular, understand what happens in your brain when I'm talking to you, which brain region activate to understand the semantics, the meaning of words, sentences, the syntax, meaning the structure of sentences. We even put people in brain scanner and let them play video game. And we showed that we were able to reconstruct video gameplay they had in front of their eyes just from their brain activity. But what struck me the most was not the

**[0:55](https://www.youtube.com/watch?v=nv8sNZweAv4&t=55s)** fact that we could reconstruct stimuli from brain activity, it was the fact that the brain wasn't just reacting to a stimuli, it was anticipating. It was predicting what was going to happen next. Just like your brain right now is trying to predict what will be my next words. And unfortunately, companies they don't predict like the brain. They mostly react to what happens. Every company will make thousands of decisions a day. And every one of these decision this decision is worth a lot of money. For example, how should I discount this product to drive a sale? Which customers are going to churn? I mean, the driver, should I staff on my

**[1:44](https://www.youtube.com/watch?v=nv8sNZweAv4&t=104s)** Friday? How should I deploy off fleet capacity across our different trading lanes or will this loan get reimbursed or not? So all these questions, they are not edge cases, they are the core of businesses, whatever the industry, whatever the company. So how do you decide? How do you make the decision the right decision at the right time? Most company they look backwards. They use reporting, dashboard, BI, visualization tools and there have been billions of dollars invested to build this software to answer a simple question. What happened? What happened in the past?

**[2:32](https://www.youtube.com/watch?v=nv8sNZweAv4&t=152s)** It's like driving your business. It's like driving looking in the rear rear view mirror and no one want that. What you want is to know what will happen next and what to do about it. But most company they don't back the decision with data driven prediction because it's super complex, costly and time consuming. Usually it will take a team of three, five people. You need a data analyst, a data engineer, data scientist, some DevOps IT, the business team. You will wait six to 12 months to go from inception to production. And if and even if you manage to reach to build a good enough model and put it in production

**[3:22](https://www.youtube.com/watch?v=nv8sNZweAv4&t=202s)** you will have to pay perpetually to maintain it because the data will drift and the performance of the model will drift also. So you end up paying like more than half a million for each decision that you want to back with data driven prediction. And there are thousands of these decision that we should benefit from this prediction but only a tenth of them are actually backed by this prediction. And the difference between this thousands and tenths of the decision that are backed is where money lies. So I know what you're thinking. We in 2026 we have generative AI that can generate codes, that can pass the bar exam, that can teach children to learn.

**[4:09](https://www.youtube.com/watch?v=nv8sNZweAv4&t=249s)** So let's ask a language model. The problem is that language model they were trained on the internet to predict the next word. They were trained on language. So they understand the meaning of words, the sentences, but they don't understand that they are not able to predict, not able to do statistical inferences. If you give a table to any language model, the best one you could find with 50 columns and ask it to predict will this loan will go bad, will it be reimbursed or not? It will lose compared to a simple model, a simple algorithm that all companies in the world are using for it have been using for a decade to solve predictive uh to solve prediction. It's usually a gradient boosting model

**[4:56](https://www.youtube.com/watch?v=nv8sNZweAv4&t=296s)** or a simple linear regression and they better predict than your language models when you have tables because in a table the information that is useful to predict it's not the content of the cell itself. It's the relationships, the causes and effects. For example the income versus um versus your spend when you're trying to predict uh default the behavior of one human human versus the behavior of the other million humans when you're trying to predict churn or segment your customer base. And if you if you took the if you look at the most hyped technology of our time, it's still being beaten by this simple algorithm that runs your company, that runs the economy. And this data is called tabular

**[5:46](https://www.youtube.com/watch?v=nv8sNZweAv4&t=346s)** data. And it needs a foundation model of its own. And this is what we've been building at Neuralc. Let me explain how you build this kind of model because there is no internet of tables like there is an internet of texts that you can use to pre-train language models. So you have to manufacture your data. You have to build your pre-training data from scratch. Because no company will give away their tables. No company will give their transaction, their customer base. It's too critical for them. Also what we did at Noalch was to build this millions of small universe, small words where they with their own rules, causes and effects, all level of noise, missing values.

**[6:34](https://www.youtube.com/watch?v=nv8sNZweAv4&t=394s)** And from this small universe, we are able to generate tables. We we mask a column in these tables and we ask the model to predict this column given all the other information. Then we go to the next universe, generate a table, train the model, and to the next and to the next and we repeat repeat it millions of time. And in the end, you get your foundation model. This foundation model doesn't know anything about churn, about credit, about staffing, doesn't even know what age or salary distribution are. It just learn to learn. It learn to adapt to a given context, to a given data set, and to make custom prediction without training. So that whenever you send it your data, the model can out of the box in a few

**[7:22](https://www.youtube.com/watch?v=nv8sNZweAv4&t=442s)** seconds give you a state of the art prediction in a matter of seconds. Imagine a doctor, doctor coming to your room, she just look at your result in 30 seconds, she tells you which drug you should take. The doctor doctor didn't spend like one year studying your biology, but she has she's she have seen millions of patients that just look like you. And so she transfer learning with your specific context to make a prediction that is custom for you. That is pre-training and transfer learning. This is why ChatGPT works so well on text and this is why a tabular foundation model works so well on tabular data. You You connect it to your databases, spreadsheets, data warehouse,

**[8:11](https://www.youtube.com/watch?v=nv8sNZweAv4&t=491s)** and you get one API endpoint, one model for all your use cases. You can predict churn on Monday, staffing on Tuesday, credit scoring on Wednesday. You go from months of iteration with end build project to few API API calls that you can solve in a matter of seconds and use case in production in a matter of days. This is what we call a tabular foundation models and this is what we are building at Neural Magic. Just to give you a few numbers, this is the speed at which our model predicts compared to classic machine learning model that you are using in your company or that or in any company in the world. We're predicting almost 200 more than 200 200 times faster than any classical machine

**[8:59](https://www.youtube.com/watch?v=nv8sNZweAv4&t=539s)** learning models and we're predicting better. On benchmarks, we win more than 94% of the time against these models. And even against the best ensembling of models meaning you grab all the model you know and you pool all the prediction together to have a better model. Even when doing that, we outperform them in speed and in accuracy by orders of magnitude. There are a few labs building it from Google to NVIDIA to LG and others. And our models with a team of 20 people which is the top on all benchmarks. And especially on finance and everything related to risk. So let's take the example of credit

**[9:47](https://www.youtube.com/watch?v=nv8sNZweAv4&t=587s)** scoring. You want to predict whether a loan will default or not. You have a few information about each person. What we show is that our models predict faster, better, and have a direct impact on your ROI unlike language models. I'll go faster on this one. So topping benchmarks. So we are defining the Pareto frontier of tabular data. And this is not just better model. This is a paradigm shift in how we interact with our tabular data. Tomorrow, agents will run operations and we will be the brain of these agents. Thank you.
