# Who watches the watchers?

*The 24 GB Lab · 25 December 2026*

I started the Lab to find out [how much useful work I could do with AI on a 24 GB Mac](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/). As the models improved, the limit shifted. I could produce more work than I had time to check.

So there’s a second experiment running inside the first. **How much of the research can I hand over and still catch the mistakes that matter?**

I’ve split the work between two Macs. The M1 at home has time to follow a question wherever it leads. The M5 Pro is where I work, argue with the findings and decide what to try.

![The M1 searches every four hours and prepares one daily briefing. The M5 Pro checks the evidence and looks for omissions. I choose what to test and send revised questions back.](../docs/two-macs.svg)

[Explore what the M1 reads, layer by layer](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/research-layers.html#sources) · Independent searches, human questions, [AI Signal editions](https://testsignal.tamirlevin.dev/api/editions), standing sources, the Lab’s own evidence and the private handoff.

## The M1: find what I wouldn’t think to ask

If I choose every source and supply every search term, the researcher inherits my blind spots. So every four hours it starts a search of its own, before reading my tips. It can cross disciplines and languages, follow people across projects, form a hypothesis and look for evidence that would overturn it. Part of its job is to question how I’ve framed the problem.

The mission is to improve the judgement, reliability and quality of work I can finish with local AI. That gives the search a direction while leaving room for surprise. What can we learn from people working with even less memory? How do other fields catch errors that survive review? Which capabilities might change what’s practical on this machine over the next year?

At 09:30 Melbourne time the M1 starts preparing one private briefing. It has room for at most three developments in fewer than 180 words. Since 26 December the M1 also archives each validated pass privately. A shorter record carries open questions forward, and I can still recover findings left out of the briefing. A quiet morning is fine.

## The M5: give me a reason to disagree

At 10:00, or later if the laptop is asleep, the M5 is scheduled to look for evidence independently before it reads the M1’s conclusions. Then it works backwards from a claim that could change a decision. Who measured it? Under what conditions? What’s the strongest evidence against it? It also takes a second look at an idea the M1 set aside.

The two searches use the same hosted model and public sources. They can share blind spots. The models I’m testing run locally, and confidential work stays outside the research process.

This is what *human in the loop* means here. I can challenge either conclusion, change the priorities or leave a question open. A disagreement can go back into the research brief with the evidence that would settle it. I decide which experiments to run and what to publish.

## 26 December · A local second opinion

I asked Qwen to read the public evidence before showing it the case for keeping it. [Follow the morning review](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/review-loop.html) or [check the measurements](../results/2026-12-26/). The same page follows a separate question from a sales report to a coding study. I want to find out whether that kind of reuse makes the next review better.

## How far can I take it?

The private mailbox lets the M1 keep working while the M5 is closed. Tailscale gives me a separate, direct connection from the M5 to manage the M1. That opens up the next question: which routine parts of my work could I hand over with a clear way to check the result?

I’ll judge that experiment by the quality of the finished work, the important errors that get through and the time I spend checking and repairing it. If I have to repeat the work to trust it, I’ve gained very little.

## Try it on one computer

[Research Wire](https://github.com/tamirlevin/research-wire) is the Lab’s second open-source project. Its offline example takes you from a first lead to a correction and a second opinion. Then [see how a misleading headline passed validation](https://github.com/tamirlevin/research-wire/blob/main/EVALUATION.md). The portable edition uses a private file for the handoff. You can supply your own mission and researcher when you’re ready to use it with real sources.
