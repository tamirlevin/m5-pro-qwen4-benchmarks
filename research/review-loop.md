# Can the Lab learn to ask better questions?

[Try the review and repair-time calculator](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/review-loop.html) · [Two Macs, one Lab](two-macs.md)

The laptop I use for work can also question the advice I get about it. That opens up two questions. Can a local reader spot something the researchers missed? Can a question learned on one assignment make the next review more useful?

## What the local reader can check

The M1 searches widely. The M5 makes an independent shortlist before opening the conclusions, checks a consequential claim and looks for omissions. For one suitable question the M5 records a recommendation and selects public evidence. Qwen reads the excerpts offline, gives its answer and only then sees a competing view. The M5 checks objections against the originals. I decide whether anything changes.

That gives Qwen a separate first judgement. The offline reader cannot search beyond the excerpts. If the review is incomplete, the laptop is busy or there is no useful case, there may be no local verdict.

**Public web experiment.** Give local Qwen a choice of public leads and let Pi retrieve the evidence it asks for. Keep the other verdict out of the assignment. Check the answer against primary sources afterwards. Two limits matter: [a correction can disappear between retrieval and reading](../results/2026-12-30/), and [the right figures can be attached to the wrong intervention](../results/2026-12-31/). The tasks differ from the offline reviews, so we cannot estimate a gain from web access.

| Question | What the extra reader contributed | Limit |
|---|---|---|
| [Should I replace Qwen?](../results/2026-12-26/) | It asked how much of the available context my work uses. | Its proposed short test would miss errors in extended revisions. The M5 had already seen some findings in this pilot. |
| [Would Turbo finish the job sooner?](../results/2026-12-29/) | It asked whether software could identify every draft needing repair. | Its objection to the wording of a claim failed against the full source. It added no verified correction that changed the decision. |

The second case tested the handoff after delivery. Whether the extra review saves human time remains open.

## Can a question travel between fields?

In a [Bonsai Mac sales task](https://github.com/tchekov/bonsai-mac/blob/0ba7b8216b5f5537e6b1bcdd468dd022487aa007/evals/runs/legacy/2026-12-21-0132-m1pro-16g-sales-report-single-pi-qwen-35b-fast/prompt.md), a 16 GB M1 Pro produced a [report](https://github.com/tchekov/bonsai-mac/blob/0ba7b8216b5f5537e6b1bcdd468dd022487aa007/evals/runs/legacy/2026-12-21-0132-m1pro-16g-sales-report-single-pi-qwen-35b-fast/changes.patch) saying a small loyalty or referral programme should pay for itself because 61.9% of customers placed more than one revenue-generating order. [All 25 checks passed](https://github.com/tchekov/bonsai-mac/blob/0ba7b8216b5f5537e6b1bcdd468dd022487aa007/evals/runs/legacy/2026-12-21-0132-m1pro-16g-sales-report-single-pi-qwen-35b-fast/checks/hidden-report-checks.txt). The [recommendation rule](https://github.com/tchekov/bonsai-mac/blob/0ba7b8216b5f5537e6b1bcdd468dd022487aa007/evals/problems/sales-report/check/check_report.py#L165-L167) required three list items of at least 25 characters. How much extra business would the rewards bring in, and would the margin cover the cost?

The M1 took a question from that discussion to a later review: **Which decision could still be wrong if every check passed?**

In [Atomic Chat’s four-way Hermes study](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA/blob/7652bd298a57ca30705e0e555486350e1b332364/README.md), a passing patch and a distinct issue solved answer different questions. Two attempts at the same issue can produce two passing patches. The M5 checked the table for the external v5 adapter at fixed gateway policy.

| Gateway cancellation | Passing patches, base → v5 | Distinct issues solved, base → v5 |
|---|---:|---:|
| Off | 12 → 13 of 24 | 9 → 8 of 12 |
| On | 11 → 14 of 24 | 7 → 9 of 12 |

This is one small external study on two H100 GPUs. One slowed under thermal load. The table belongs to the four-way comparison, separate from the one-GPU paired run and subsequent standalone model. Neither external study was run in the Lab.

## What would count as improvement?

We observed the reuse of a question. We don't know if an ordinary reviewer would have reached the same insight anyway. A fair test would preserve the old method, give both versions equal time and the same fresh evidence, and hide the method used when judging the results. Include advice that is already sound. Count consequential catches, false objections, missed changes and human checking time. A slower review that adds no useful correction is a reason to keep the simpler method.

That comparison remains open. The Lab's models stayed fixed. I decide which changes to adopt, which questions to return to the M1 and what to publish.
