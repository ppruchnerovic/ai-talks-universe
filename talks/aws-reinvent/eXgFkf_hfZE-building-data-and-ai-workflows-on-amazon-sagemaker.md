---
id: eXgFkf_hfZE
title: "Building data and AI workflows on Amazon SageMaker"
slug: building-data-and-ai-workflows-on-amazon-sagemaker
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 13
published_at: 2026-12-14T10:27:08Z
video_id: eXgFkf_hfZE
url: https://www.youtube.com/watch?v=eXgFkf_hfZE
youtube_url: https://www.youtube.com/watch?v=eXgFkf_hfZE
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "analytics", "ant348", "data engineer", "developer / engineer", "ganesh sedhai", "ryan harper"]
topics: ["Data engineering & MLOps"]
transcript: true
---

# Building data and AI workflows on Amazon SageMaker

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `13 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#analytics` `#ant348` `#data engineer` `#developer / engineer` `#ganesh sedhai` `#ryan harper`

[Watch the recording](https://www.youtube.com/watch?v=eXgFkf_hfZE) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

See how teams bring their data and AI work onto Amazon SageMaker and operate it end to end. This talk walks through querying across open data in Amazon S3 and Apache Iceberg, developing and operationalizing models, and applying governance from ingestion through production. You'll see how to give both teams and agents fast, governed access to data.

## Transcript

*2,033 words · source: supa (en, exact timings)*

**[0:02](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=2s)** All right. Okay. Hey everyone, thanks for coming in today. I'm Ganeshai, senior solution architect at AWS and this is Ryan Harper. He's a senior data scientist at comcore and this session is on analytics 348 which is a building data and AI workflows on Amazon SageMaker and outside the stage uh on like a SageMaker Unifi studio and the the AI built into it and then Ryan going to take you through the real one right how comore took the process that took almost like nine months and then they optimized the process and made it repeatable. uh per for their data science team. All right. Um this is a quick map of

**[0:51](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=51s)** next 20 minutes. the first what SageMaker looks like today and where UniFi studio fits and then the capabilities that shows up right inside the you know your workflow and after that it's a Ryan show right uh it's bit about com score and then you talk about the data story and the results all right again quick introduction I'm gi I work with enterprise customer to build out you know the scalable AI and cloudnative solution Right. And I also focus on uh AI security and governance. So I do a lot of um you know the security session for multicustomer events and I have a one workshop coming up tomorrow as well. And Ryan you want to >> uh yeah I'm Ryan Harper. I work at

**[1:39](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=99s)** comscore as a senior data scientist. Uh I'll go into that a bit more after Ganesha. >> Okay. Awesome. >> All right. Um so the most teams that I have talked to have same problem right uh data lives in one place and then you have analytics in another then you know machine learning platform sit somewhere else and then when it comes to governance you're doing that you know bened out after right so that's what the sales maker is built to fix so it's a converse data and AI platform and uh it all lives in one place so let me start from the bottom up here for you. Um so when it comes to infrastructure right uh this is the compute that runs everything. Uh we use purposebuilt

**[2:27](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=147s)** silicon like a trainium the infraia plus the GPUs like and AI factories. So that gets you the real good like you know the price performance ratio as well. Then the S3 actually sits at the center of the lakehouse architecture right. So uh it handles the tables the vectors and then the the objects right and you pick the engine that you want like whether you have EMR red save the open source or even you know you using a third party tools that's all there for you then um in the middle layer there's a governance right so we have the metadata driven the catalog and semantic layer that covers uh the whole platform the people and your agents see the same govern data and

**[3:16](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=196s)** with the access control quality, the lineage, everything in one place, right? And then tools uh the the the tools that you need is all in there for you, right? Uh you get the tools of your choice like analytics, data engineering, machine learning and AI. And there's a AI assistant built in all of them as well. Then finally on the very top so uh you know you can bring your own IDE for development right our connectors are agent agnostic which means uh you can plug in whatever agent framework you you like or use or build your own agent framework leveraging the bedrock agent core or you know just just it's your choice I will give you that choice as

**[4:03](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=243s)** well So from you know so what does a sage maker look like dayto-day right so you get one place to work and you can see all of your metadata there as well the goal is simple the support data and AI workflow across the your whole organization right so you keep the govern you know in a way that scales so you get serverless notebooks with a AI built into it uh work with the SQL or Python or even a natural language or the visualiz ations like whatever fits you and it's all connected to the sales maker catalog. So your analytics and AI apps runs on the data that you can trust. So here is why this matters right because if your team is building agents

**[4:53](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=293s)** and they should not have to set up the governance the security the quality checks on their own. So with SageMaker it's already built into this platform for you and when the agent queries data the access control kicks in automatically the data quality issues gets flagged and then uh every agent action is audited with full lineage as well and the best part is the entire this security governance those all comes free of charge. It's all comes within the platform for you. So Ryan actually going to talk about how comcore use a cloud code on bedrock. So on this slide so this you look at from the big picture perspective right the cloud on bedrock plugs right into the AWS services that you already trust and

**[5:41](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=341s)** run and then you start in the middle with the model and then you have a you know the AWS pieces around it and it's all AWS native for you. So it runs under your own AM and then logging and billing everything is already built chain for you and then the comcore data science team I have is a heavy user of the cloud code user cloud code and then uh Ryan actually will cover that shortly so Ryan tell them how actually this played out for you >> sounds good thank you Ganesh appreciate >> okay [clears throat] so again I'm Ryan Harper I'm a senior data scientist at comcore comscore is trusted media measurement company. We provide cross-platform TV and digital metrics. On top of that,

**[6:30](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=390s)** we add advanced audiences to help the breakout to make the metrics more meaningful. And all this to help media sellers, media buyers build a better data story for their business decisions. So, more specifically, I'm on the advanced audiences team on the TV side. Our big project every year is this annual demographic refresh. We have to keep demographic alignment. Obviously, things change throughout the year. People get married, people get older, uh people change addresses. All of this requires a complex data restructuring and we always have hundreds of data sources, thousands of features we got to work with and again millions and millions of rows of viewership data. So, what was the problem? Well, we had a

**[7:19](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=439s)** nine-month project for this and it takes a while to do it. So, we initiated a modern modernization approach using SageMaker Unified and Claude just to see what we could do with it. And the result was instead of nine months, we were able to reduce this project to about two months about 700 hours of manpower to just 250 hours of manpower in compute. So the original problem basically we had really good EC2 instances but we were siloed. Each person had their own domain expertise worked in their instance and then they would copy the file shared with someone through their W drive or whatever and then they would like work on in their own computer. So we had copy sprawl issues. We had complex peer reviews where people were trying to

**[8:08](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=488s)** figure out what what file were they were actually looking at that kind of thing. Um so yeah so here it is the legacy flow again EC2 ines just using Jupyter notebooks Python code we would share the local copies which was just problematic now we have SageMaker unified studio we were able to implement direct access to S3 we read directly from S3 save to S3 we also do parquet partition so everything is truno ready and it's actually really quick and easy to read um the other thing that was beneficial is we could go straight into the production airflow environment. So all of our code in Sage Maker is now easily accessible in Airflow. So again a deeper dive flow a SageMaker unified we had six complex steps now we

**[8:58](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=538s)** can have them but run execute one everything sequentially works or we can go in execute the third one and every step after dynamically detects that change and reruns it. Uh again it goes to S3. Trino works immediately from it. Uh and then with flow B this is again our production workflow. We have Jenkins which syncs our git repo puts it on S3. Our EC our airflow copies the S3 repo directly to its EC2 instance and again we execute the code however we want. Uh again directly X3 and again through TRO. So what are the wins? So basically we could do surgical reprocessing AB testing immediately. We could go in, we could change something in step two, have it saved to a different S3 output and then immediately check the results and

**[9:47](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=587s)** know which was the better option. Again we have automated reports. Claude helped us generate for every step and substep just the summary stats of each table or identify if data types were problematic. Pretty much anything that would interrupt the data pipeline. And then the most important part was incremental compute. Instead of having a big compute for the entire task, we could change the compute size, go from a large to a small if it's a smaller task or for experimenting, go back. So again, that was a big win. So more specifically again with cloud and bedrock, if you've used this, you'll know these are pretty easy wins. But for us, deterministic runs, we could basically execute anything with predefined input parameters. We could run it now. We could run it three months in the future and we know that 40 million rows of data with 3,000 features would have exact

**[10:36](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=636s)** cell-toell values which is great. Uh schema control again we can enforce data type alignment. Three and four random sampling and algorithm representation for us SQL our trino cluster was the big compute. So we want to convert a lot of our data science logic into SQL which was actually really fun and really effective. And then finally parallel processing. we can now use just this the local instance instead of spark and we can run a lot more efficiently some of the smaller tasks. Uh and finally again automated summaries we can do any input uh every step has a report. So the results the biggest win for us is that like we were using a giant 16x large uh instance size and that was pretty expensive to

**[11:23](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=683s)** run 24/7. What we realized is we could just do each step with its own specific instance, quantify the amount of time it takes, and then basically everything was measurable and easy to like fix or adjust or work with. With that, we were able to reduce the cost to 88%. Uh, which felt like a pretty big win. And overall, again, 700 hours to 250 hours is just a giant win. A lot easier for everyone to have other things to focus on. Uh and finally just investigation hours 640 hours to 220 hours. Everyone was able to execute the code quicker. Claude was able to find errors quicker. We could do our AB testing to investigate other options and all of that saved us a lot of time. >> So that's it. Thank you guys. >> Yeah. >> Yeah. I think that's pretty much for

**[12:11](https://www.youtube.com/watch?v=eXgFkf_hfZE&t=731s)** today. So if that's something the the key takeaway that we want you to take from this is if your team spends more time actually investigating with than the executing it start with the traceability if you're leveraging cloud code or any AI tools on a bedrock right so that speed will just follow for you so so we're happy to take questions if you have any um yep we
