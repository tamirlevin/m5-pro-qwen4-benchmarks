# When can less reasoning take longer?

14 December 2026 · Reading note on Ben Dickson, *Inside Qwen4-35B: Four Tricks Powering Local AI Agents*, AlphaSignal briefing, pp. 2–5. The newsletter prompted these questions. The [pinned Qwen model card](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/README.md) is the primary source for the architecture and recommendations.

## What maps to our machine?

| Mechanism | Upstream description | Practical interpretation |
|---|---|---|
| N-gram lookup | 35B language backbone, about 3B active, plus ~20B n-gram parameters. Layer 2 uses bigrams and trigrams. | The [local BF16 table](../README.md#why-these-candidates) occupies 40.96 GB on disk with a 595 MiB row cache. Sparse access makes offload useful; it does not make caching free. |
| Hybrid attention | Ten repetitions of three Gated DeltaNet layers and one sparse attention layer. The sparse indexer budgets 512 blocks or 2,048 positions. Native context: 1,048,576. | Native capacity, served window and useful input differ. Everyday: 131,072 configured. A separate [11G trial](../EXPERIMENTS.md#first-multitasking-run--december-13) advertised 908,241 and tested 134,349 on one linked task. The newsletter's vLLM memory estimate is not a Splash measurement. |
| Sparse experts and residuals | Eight of 256 routed experts plus a shared expert; four gated residual branches. | Active parameters are not the resident footprint. Four branches do not establish four times the useful recall. Measure task outcomes and expert residency separately. |
| Multi-token prediction | An additional ~2B, one-layer MTP head. | Our [baseline](../README.md#four-quant-benchmark--december-11) uses a separate Inco DFlash2 draft. Do not attribute its speed to native MTP. |

The briefing's 12-hour Pi example (3,191 calls, 5.07 million output tokens), reported 205,000 output tokens per task at high effort, 300-question community accuracy figures and other hardware tiers are **external leads**, not replicated here. Cumulative generated tokens are not simultaneous context. A 32 GB Mac entry recommendation for different builds is not a minimum for our streamed IQ3_XXS. Local generation still costs time and energy.

## A change to our proposed experiment

**Follow-up, 14 December:** [First matched trials](../results/2026-12-14/README.md) verified reasoning transport and rendering and tested a forced checkpoint. These short controls do not resolve effort choice for long assignments.

In [AI Signal repair](../results/2026-12-13/README.md#session-measurements), reasoning accounted for 26,367 of 33,813 generated assistant tokens (78%). Our initial idea was to reduce effort. Qwen's authors explicitly warn that shallow turns can cause enough failures and retries to increase total time and token use. Keep **high** as the multi-turn control. Successful low-effort single-request lookups are not a counterexample.

1. Freeze a public coding task and an editable-slide correction task with independent tests, clean controls and an equal time limit. Start each run in a fresh session. Alternate low/high, then high/low; repeat across tasks. Keep server, draft, client, tools, sampling, cache policy and output ceilings fixed. Reserve xhigh for a separate difficult subset.
2. The model card describes `preserve_thinking` enabled by default. [Splash 1.8.0](https://github.com/incoai/splash/blob/1.8.0/docs/api.md) accepts it, but the client must also return relevant history. Verify field presence and token counts on synthetic tool turns without storing reasoning text. Record unknowns; `--strict-thinking` is not evidence of history preservation. Vary preservation separately only if controllable.
3. Report the fraction passing by the deadline **and** time to first independently verified pass. Count failed attempts, retries, compactions, tool errors, all generated tokens, cache reads, memory pressure and human fixes. Keep timeouts visible. Prefer low only where it preserves correctness and reduces end-to-end work.

For endurance, start with a bounded session crossing a compaction boundary. Check whether earlier constraints and citations survive. Extend only if useful work continues without pressure or repeated loops. The newsletter is motivation, not a reason to begin with a 12-hour run.
