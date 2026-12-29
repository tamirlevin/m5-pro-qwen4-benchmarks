# Would Turbo finish the whole job sooner?

[Vary the repair time](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/review-loop.html#turbo) · [How the review works](../../research/review-loop.md)

**Decision:** leave Turbo off on the reported workstation for a queue requiring every answer in usable form. Verify the results either way. If the work is interchangeable, Turbo produced more correct maths answers per hour. The report gives no reason to change the settings on the Lab’s Mac.

## What the source measured

[LocalMaxxer issue 56](https://github.com/LocalMaxxer/LocalMaxxer/issues/56) reports a Windows machine with a 32 GB AMD R9700 and 64 GB system RAM, DeepSeek V4.1 Flash UD-IQ1_S, High, [LocalMaxxer 0.3.0](https://github.com/LocalMaxxer/LocalMaxxer/releases/tag/v0.3.0). One external report, read 29 December 2026. The number of repeats and seed controls are unclear.

| Turbo | Correct final answers | Unfinished | Elapsed | Correct per hour |
|---|---:|---:|---:|---:|
| Off | 28/30 | 2 | 116.7 min | 14.40 |
| On | 22/30 | 8 | 80.7 min | 16.36 |

Every final number submitted was correct. The difference was how many arrived. On a separate coding and formatting suite, automatic checks fell from 10/12 to 3/12. Both settings scored 3/3 on open tasks. Total coding time and human checking time were unavailable.

## What we calculated

Suppose each unfinished problem costs an average of `c` minutes to complete, one at a time, with the same cost in both modes. The totals are `116.7 + 2c` minutes with Turbo off and `80.7 + 8c` with Turbo on. Six extra unfinished problems use up the 36 minutes saved when **c = 6 minutes**. The report did not measure `c`. Parallel repairs, different failure costs or extra checking can change the result.

## What the local check established

The M1 needed a manual continuation to deliver the briefing. After delivery the M5’s independent review and one scheduled offline reading completed automatically. The reading matched the reviewed briefing revision. This verifies the handoff after delivery. Recovery without human intervention remains unproven.

The coordinator had seen the independent review and recorded a recommendation before Qwen answered. Qwen received selected public excerpts without tools or web access, then saw the competing view. It agreed with the recommendation and suggested a slower second pass if an automatic check could reliably flag unusable drafts. It also questioned whether the author had made a broad claim about looping. The full issue contained that claim in a closing sentence omitted from the excerpts. No verified correction changed the decision. The repair calculation came from a subsequent check by the reviewer.

Two fictional controls changed only the status of an official notice. Qwen made both decisions correctly and cited the register both times, naming it first once. We did not measure human minutes saved.

**Reading conditions:** 24 GiB M5 Pro, ISTA Qwen4 IQ3_XXS, Splash 1.8.0, text only, 128K context, INT8 KV, High, temperature zero, 8,192 output limit per request. Inputs: 1,006 / 2,086 / 215 / 215 tokens. Outputs: 3,352 / 1,555 / 190 / 400. Four normal stops, 121.34 seconds including startup. The [current operating profile](../../BENCHMARK.md#operate-the-model) was installed separately after this reading.
