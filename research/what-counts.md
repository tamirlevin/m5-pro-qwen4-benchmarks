# When does the faster writer finish first?

25 December 2026 · [The 24 GB Lab](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/) · [Research index](README.md)

One engine wrote at 99.68 tokens a second. The other managed 55.45. Then I added the time each spent reading the question.

On that task the slower writer finished first.

## Put the reading time back

These are **someone else’s measurements** of Muse Glimmer on a 256 GiB M3 Ultra. I recalculated the times from [nanoattention’s v0.3.91 results](https://raw.githubusercontent.com/justrach/nanoattention/v0.3.91/benchmarks/muse-glimmer-1.5-30b-vs-splash-mlx.json). The two engines are nano-glimmer and Splash 1.9.1. Each cell gives the median of three runs, in seconds.

| Input tokens | Output tokens | nano-glimmer | Splash |
|---:|---:|---:|---:|
| 29 | 128 | 1.065 | 1.057 |
| 109 | 256 | 2.907 | 3.363 |
| 16,384 | 128 | 35.31 | 34.07 |
| 24,576 | 128 | 53.02 | 51.63 |
| 32,768 | 128 | 83.71 | 74.20 |

The 99.68 and 55.45 figures belong to the 24,576-token row. For a short coding prompt the result went the other way. If I keep asking questions about the same document, [how much of it the engine can reuse](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/interlinks.html#cache) could change the answer again.

**To check the arithmetic**, open `climb12_vs_splash_1_9_1` in the linked JSON. In `interleaved_short_decode_int4` use `math_128t` and `code_gen`, comparing `nano_int4` with `splash_int4`. For the three long inputs use `interleaved_longctx_decode`, `nano_int4` and `splash_int8_kv`. Add `prefill_ms + decode_ms` within each nano `repeat_runs` entry and `ttft_ms + predicted_ms` within each Splash `repeats` entry. Take the median of each set of sums and divide by 1,000.

That estimates engine time. It excludes loading, client overhead and checking the answer. The configurations differ, and [nano subtracts Neural Engine initialisation](https://github.com/justrach/nanoattention/blob/v0.3.91/fire/glimmer/main.fire#L516-L562). These data cannot tell me which engine produces a correct revision sooner on my Mac.

## Which Glimmer deserves a closer look?

I followed the results for two particular files rather than treating every version of a model as interchangeable. These are OpenEvals index scores from two snapshots of the same leaderboard.

| Build, llama.cpp | [First snapshot](https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard/raw/a9546c0e6fab82186dc4e9998a562ad3e292d22b/index.json) | [After further attempts](https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard/raw/ed719e5c3508c8fc8d3fb2d5d4d5258000693d28/index.json) |
|---|---:|---:|
| Magnitude Muse Glimmer 1.5 QAD IQ3_XXS | 69.00 | 69.30 |
| ISTA Qwen4 GSQ-RCO IQ3_XXS | 60.10 | 60.95 |

The first snapshot counted 70 versus 64 DeepSWE successes out of 113. In the later snapshot the two Glimmer attempts each scored 112 tasks. The Qwen attempts scored 111 and 110. Terminal-Bench 2.1 had one attempt for Glimmer and two for Qwen. A changed score can reflect which attempts and tasks counted.

The [DeepSWE records](https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard/raw/a9546c0e6fab82186dc4e9998a562ad3e292d22b/results.json) show Pi with four slots on an RTX PRO 6000 for Glimmer and an H200 for Qwen. I can use that lead to choose what to investigate. I can’t infer the size of any advantage on a 24 GB M5 Pro running OpenCode.

## Where did the memory go?

Moving weights from a graphics card to system RAM can make a model fit a smaller card. On a Mac both processors draw from the same pool. In the [OpenEvals estimate](https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard/blob/a9546c0e6fab82186dc4e9998a562ad3e292d22b/index.html#L117-L144) for Qwen4 UD-Q4_K_XL at 262,144 tokens, the 9.66 GB left on the card still needs 21.94 GB of host RAM. That’s 31.60 decimal GB before bringing the input tables back from storage. [Keeping only part of the model resident](../results/2026-12-15/README.md#full-trial) changes the calculation.

The same caution applies to accelerators. In all four [December 11 scorecards](../results/2026-12-11/), `ane_ffn_bytes` was zero. Those Qwen runs give me no measurement of the benefit of Neural Engine feed-forward work. [Other runtime paths](https://github.com/incoai/splash/blob/4250b8664936b2cfb21d556bea517c9dfe1961a8/docs/internals.md#neural-engine-prefill) need their own checks for engagement and numerical correctness.

## What I’d measure next

I’m keeping Qwen. Magnitude Glimmer IQ3_XXS is the challenger I’d start with if it can operate safely alongside my ordinary applications. Give both the same fresh assignment, one request at a time. Change a governing source midway. Check citations, tool arguments, corrections and what should have stayed unchanged. Count retries, memory pressure and the time I spend repairing the answer.

The clock stops when I can use the work. If I can’t use it, record the failure.
