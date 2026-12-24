# Would a second model catch my mistakes?

*The 24 GB Lab · 24 December 2026 · Qwen4 and Neutrino-2 on one M5 Pro*

I almost spent the morning answering the wrong question.

An agent scheduled on my M1 puts together a [daily research brief](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/mission.html). I was checking whether it had looked at the sources I’d asked it to cover. Then I stepped back. Even if it had followed every instruction, **what had happened in the last 24 hours that might change how I work?**

I asked for a separate search. It turned up [Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2/tree/e87d1b65e4c7826f1b94d3e6a7d904edee421da0), a reasoning model with a 4.84 GB Mac download. It hadn’t appeared in the brief. I can’t tell whether the agent had seen it and passed it over. I could decide whether it deserved a test.

## Could I use Neutrino as a second reader?

I already had a reason to want one. Qwen had once answered a question about harbour surveys using a [rule for ferry licences](../2026-12-15/#evidence-diagnostic). I’d spotted the mismatch. What would catch the next one if I didn’t?

Neutrino looked practical. Running the models separately, I measured a peak server footprint of **6.74 GiB for Neutrino and 10.92 GiB for Qwen**. Neutrino also finished five short decision notes in about 102 seconds to Qwen’s 258. I put some of that time back into review.

I gave both models the same four Qwen drafts without naming the author. One concerned two offers for a fictional service. After a change in volume, Qwen correctly calculated both prices:

| Offer | First-year cost |
|---|---:|
| East | $122,240 |
| West | $122,800 |

Qwen’s next sentence was “West is $400 dearer.”

Neutrino’s review began **“ACCEPT — with one wording correction.”** It repeated the $400 figure. A fresh Qwen conversation caught the error: **$560**.

Both offers still exceeded the $122,000 cap. The recommendation to sign neither survived. If I’d checked only the recommendation, I’d have let the wrong number through.

## What if I’d only checked the number?

In a separate test I asked how long to keep records for Kestrel-756, one project in a fictional archive of 2,630 records. Neutrino answered **85 days**. Correct. It even supplied the right schedule.

Then I followed its reference to the decision that made that schedule apply.

| Record | What it actually covered |
|---|---|
| `D129863` · Neutrino’s citation | Kestrel-1403, a different project with a 70-day rule |
| `D129583` · governing decision | Kestrel-756, directing me to the Cedar Bay schedule for harbour surveys (`D737485`, 85 days) |

Both IDs existed. A check that simply opened the link would have passed. I needed to read the project name and follow the decision to the schedule.

## What I kept

I kept Qwen4. Neutrino was easier on memory and sometimes the better reader. In one audit it explained exactly how a draft inflated a cash return. Qwen incorrectly accused the author of leaving out a setup cost. On a fresh audit, Neutrino invented an invoice amount. I wouldn’t rely on either model to clear financial advice on its own.

The most useful change was deciding **where to spend my judgement**. When a brief seems complete, I can ask what would change my decision and search again. When two reviewers agree on a figure, I can redo the calculation. When a citation looks convincing, I can check who the rule actually covers.

The next time a model promises to save me time, I want to know how much of that saving survives those checks.

[Inspect the tests, mistakes and measurements](method.md) · [Trace the ideas in Interlinks](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/interlinks.html#brief/review?graph=kind) · [Back to the Lab](../../README.md)
