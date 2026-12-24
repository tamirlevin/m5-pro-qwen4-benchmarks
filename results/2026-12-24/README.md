# Two AIs told me how to negotiate a contract. Both overlooked the same problem.

*The 24 GB Lab · 24 December 2026*

Suppose you’re about to recommend a supplier to your boss. You’ve compared the offers, checked the budget and picked the cheaper one. Then the supplier calls. They can’t start on time. And Finance has just told you to expect more work than you budgeted for.

You need to rewrite the recommendation. Who would you ask to check it before you sent it?

I made up that problem for Qwen, the AI I use on my Mac. I wanted to know whether a second AI would spot mistakes that Qwen might overlook in its own work.

I’d found a candidate almost by accident. I was checking whether the AI that prepares my [morning research brief](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/mission.html) had covered every source on my list. It occurred to me that I could tick off every item and still have no idea what I’d missed.

I asked for a fresh search. It turned up [Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2/tree/e87d1b65e4c7826f1b94d3e6a7d904edee421da0), a model I could run on the same laptop. It hadn’t appeared in the briefing. I still don’t know whether the agent had considered it.

## Why the cheaper offer fell through

In the original brief, a service had **$122,000** to handle 12,000 cases in its first year. It had to start by 30 June. The two suppliers, East and West, could both do the job on time and within budget. On the signed offers, Qwen recommended East. It would save $8,600.

Then I gave Qwen the bad news. East could only start on 3 July. The service now had to handle 13,200 cases. The budget hadn’t changed.

Qwen advised signing neither offer. It showed its working. East would cost **$122,240** and West **$122,800**. Both totals were right.

The next sentence read: “West is $400 dearer.”

I asked Neutrino to review four of Qwen’s drafts, including this one. I opened a fresh conversation with Qwen and asked it to review the same drafts. I didn’t tell either model who had written them.

Neutrino opened its review with “ACCEPT — with one wording correction.” It repeated the $400 figure. Qwen spotted the error. The difference was **$560**.

Even with the arithmetic corrected, I still couldn’t sign either contract. So I looked at the advice at the bottom of the note.

## What if the supplier said yes?

West could still start on time. Qwen suggested asking for permission to exceed the budget **or** getting West to hold its price. Both reviewers repeated those alternatives.

Imagine I rang West, got a promise to hold the price and went straight back to my boss with the good news.

We’d still be **$800 over budget**.

Qwen had worked out that shortfall correctly. So had both reviewers. Yet none of them pointed out that without a bigger budget I’d need to ask West for a price **cut**.

## What I’d ask a reviewer to do now

I’d give the reviewer the original offers and ask it to work out what terms would make a deal possible **before** showing it the draft. Then I’d compare the two accounts. Whether that helps is a question for a future test.

For now I’ve kept Qwen. [Neutrino used less memory and did better on one financial review](method.md), but I couldn’t count on it to catch a mistake. Before passing on either model’s advice I’d still want to imagine the person on the other end of the phone saying yes.

Would that solve the problem?

[How I checked the figures, the drafts and the code](method.md) · [What happened when I asked both models to research a filing deadline](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/) · [Back to the Lab](../../README.md)
