# What did a local second reader add?

26 December 2026 · [Research loop](../../research/review-loop.md) · [Explore the five stages](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/review-loop.html#morning)

**One useful question, one unsafe shortcut, no change of model.** We asked the installed Qwen4 whether a coding leaderboard justified switching from Qwen to Magnitude Glimmer IQ3_XXS for everyday work. Glimmer did not run. This was a test of a second reader.

## What the reader saw

The morning review finished at 10:04 Melbourne time. The reviewer had seen parts of the briefing during an earlier delivery check. That limited the independence of the two assessments. The 10:30 pilot was a separate one-off.

We froze the assessment, limitations and evidence that could reverse it. Qwen received a neutral question and 11 public source excerpts available at 22:31:37 UTC on 25 December. It answered offline without tools. Only then did it see a paraphrase of the other reader’s view. Two fictional controls used fresh histories. Source selection could bias all three readings.

## What changed

Qwen agreed with keeping the current configuration. It asked how much of the 128K window real work occupied. The public [repair and browser record](../2026-12-13/ai-signal.csv) gives a useful counterexample to its choice between under 32K and nearly 131,072. The largest reported cached inputs alone were 67,808 and 77,760 tokens in the two phases of **one session**. That establishes a middle case. Typical occupancy remains unknown.

Qwen proposed switching after a short memory check and 15 tool-name repeats. We rejected that rule. It could pass while arguments were wrong or a changed requirement was missing from the deliverable. The [supplier example](../2026-12-24/README.md) shows how a reviewer can correct a sum and leave the advice infeasible.

The [OpenEvals snapshot](https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard/blob/69ff9edc357c3b8e414b03abcf4709f719112cbe/index.json) gave Glimmer 69.45 and Qwen 60.30. The initial reading treated 201 graded tasks as common to both. The totals were 201 and 200. When challenged, Qwen recognised the unequal coverage and attempts. Terminal-Bench accounted for 5.65 of the 9.15 points, with one Glimmer attempt and two Qwen attempts. [The serving setup](https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard/blob/69ff9edc357c3b8e414b03abcf4709f719112cbe/methodology.html) differs from this Mac. Qwen also went too far in disputing the [documented tool-name repair](https://github.com/incoai/splash/blob/1.9.2/docs/api.md). Its effectiveness on the proposed file remains unmeasured.

## Controls and cost

The text of a $45 fee and a blog quoting it stayed fixed. Only the issuer's register changed. Qwen held the claim when withdrawn (X, cited B) and allowed it when active (Y, cited A for the fee and B for authority). Both verdicts, register citations and reasons passed. These are two simple controls on a single distinction.

| Request | Seconds | Prompt tokens | Generated tokens |
|---|---:|---:|---:|
| Sources first | 98.40 | 2,413 | 5,153 |
| Challenge | 40.63 | 3,794 | 2,021 |
| X | 3.89 | 215 | 177 |
| Y | 6.59 | 215 | 335 |
| Total requests | 149.51 | 6,637 | 7,686 |

The command took **160.09 seconds** including 10.15 seconds of startup. All four requests ended normally. Splash reported 14,323 tokens, including 2,528 cached input tokens. The highest sampled server process-tree footprint was 9.74 GiB across 154 samples. Swap read 7.81 MB before and after. The server shut down. Human checking time and hosted coordination costs remain unknown.

**Method record.** Apple M5 Pro, 24 GiB, AC power, normal pressure. ISTA Qwen4 IQ3_XXS, BF16 lookup, DFlash2, Splash 1.8.0, text only, INT8 KV, 11G Metal cap, 131,072 context, one request at a time, high effort, temperature zero, 8,192 output ceiling. One server load. The first request asked for a decision, evidence, strongest objection, smallest useful check and one question. The second asked what the other view got right or wrong and what evidence changed the answer. The two controls varied only the register’s status.

This is a field report. The source selection and scoring were manual. The raw sessions, working files and local runner remain private. The counts describe this run; the public record cannot reproduce the exact answers.
