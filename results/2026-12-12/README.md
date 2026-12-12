# First offline coding session · December 12, 2026

**Qwen4 IQ3_XXS extended an existing application in 14 minutes 58 seconds.** The operator reported working without internet access. A check of the private OpenCode records attributed all 41 assistant responses and both context compactions to the local `splash` provider. No new child session, advisor call, web search or web fetch was recorded in this interval. All 17 literal HTTP URLs in the four shell calls containing curl pointed to loopback. [session.json](session.json) preserves aggregate checks, not commands or network traffic. This supports local inference but cannot independently establish network isolation.

The morning build used a GPT-6.2 advisor. The afternoon task continued in the **same session**, with that code and prior context available. This record covers only the afternoon extension, before the follow-up code-review challenge. It is one observation, not a from-scratch solo build or a controlled comparison with the morning run.

## Workload and outcome

One instruction asked the agent to extend a Python/SQLite expense ledger with budgets, interactive charts, filtered CSV export, edit/delete/undo, persistent history, migrations, exact monetary display and interface improvements. It could read and edit files and run local commands. It was asked to work independently.

After the run, an independent check on temporary data passed **42 Python tests and 8 JavaScript checks**. Browser checks confirmed a filtered CSV round trip, an overspend calculation, and exact display of `9007199254740993` cents. Four additional defects were reproduced; their details are withheld for the blind review. These checks are observations on the original worktree, not a task pass rate. The app and tests are outside this measurement archive.

## Session measurements

Apple M5 Pro, 16 GPU cores, 24 GiB unified memory, macOS 27.2.1. Splash 1.8.0 served `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF:IQ3_XXS` to OpenCode with INT8 KV, 131,072-token context, one request lane and strict thinking. OpenCode's session version field was `2.4.3`. Sampling parameters and exact weight revisions were not independently captured for this run; the [previous benchmark manifest](../2026-12-11/weights.json) is a reference only.

| Measure | Afternoon extension only |
|---|---:|
| User message to idle, local time (UTC+11) | 15:29:13.311–15:44:11.654 |
| Elapsed | 898.343 s |
| Assistant finish reasons | 40 `tool-calls`, 1 `stop` |
| Tool invocations | 61 completed, 1 edit error |
| Output + reasoning | 50,594 + 32,656 = 83,250 tokens |
| Summed streaming time | 613.842 s |
| Estimated generation rate during streams | 135.6 tokens/s |
| Generated tokens per elapsed second | 92.7 |
| Client time to first token, median / p95 | 0.974 / 11.304 s |
| Input across requests, including repeated prefixes | 2,405,199 tokens |
| Cache reads / total input | 2,247,232 / 2,405,199 (93.43%) |
| Largest single input including cache | 82,042 tokens |

**How to audit:** [responses.csv](responses.csv) contains one row per assistant response in order. [session.json](session.json) records the interval, model, tool counts, compactions and totals. These are selected numeric and categorical fields from OpenCode's `session_message` and `session_part` records. The start is the afternoon user message; the end is its next idle event. The two compactions are listed separately: their elapsed time is inside the wall clock, but their tokens are excluded from all response totals and rates. A completed tool invocation does not imply that the command or code was correct.

- `start_ms` is relative to the user message. `ttft_ms` is `firstToken − created`; `stream_ms` is `streamed − firstToken`. The p95 is the 39th sorted observation (nearest rank).
- Sum `output_tokens + reasoning_tokens` across rows, then divide by summed stream seconds or by elapsed seconds. These are client estimates, not a server decode counter. The elapsed rate includes time spent on tools and context management.
- Add `input_tokens + cache_read_tokens` per row for input size. Cache reuse is the sum of cache reads divided by summed input, not the average of percentages. Repeated prefixes count each time.

## Server context, not attributable to this task

[server.json](server.json) is a filtered snapshot of Splash's `/status` taken after the run. There was no matching pre-run snapshot or saved request-by-request server log. **The counters include earlier activity.** They show 107 submissions, 106 completions, one cancellation, no failures, no timeouts and no restarts. Cumulative decode was **136.9 tokens/s**, prefill **1,911.7 tokens/s**, draft acceptance **64.29%**, and decode expert-cache hits **97.35%**. Peak engine allocation was **14.93 GiB**, not a measurement of this task's peak process footprint or system swap.

At the initial post-run inspection around 15:51 the server reported 7,406 of 10,240 experts resident, nominal thermal state and a memory-pressure warning. By the archived 16:12 snapshot it reported zero resident experts and normal pressure. The submission and decode-token counters were unchanged. These are point-in-time readings; neither establishes conditions throughout the build.

For the next comparison, record `/status` immediately before and after a dedicated run, preserve per-request timings and sample memory pressure while active. Use a fresh starting snapshot and session if the goal is to exclude earlier advisor context.
