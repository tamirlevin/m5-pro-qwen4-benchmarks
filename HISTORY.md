# How the workstation evolved

[Workstation overview](README.md) · [Interactive guide](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html) · [Current research priorities](EXPERIMENTS.md#current-queue)

I started by choosing a build that would run on the Mac. Once it could fix a bug, I wanted to know when to trust its advice. That led to a test of the reviewer itself: [would a second model spot a mistake in the first model’s work?](results/2026-12-24/)

The dated reports below use different workloads and memory settings. Compare candidates within a report.

| December 2026 | Question | What changed |
|---|---|---|
| 11 | [Which of four Qwen4 builds should I keep?](BENCHMARK.md#four-quant-benchmark--december-11) | ISTA IQ3_XXS passed both coding fixtures. The fastest build at 98K input failed one. [Original scorecards and logs](results/2026-12-11/) |
| 12 | [Could it extend an application offline?](results/2026-12-12/) | A ledger extension took 14m 58s across [41 local replies](results/2026-12-12/responses.csv). Independent checks passed 42 Python tests and 8 JavaScript checks, but also exposed four defects. The session inherited earlier work. |
| 13 | [Could a text-only agent use a browser?](results/2026-12-13/#ai-signal) | Page structure and network requests exposed a second bug. A real browser verified the repair against mocked APIs. |
| 13 | [Could this Mac handle images?](results/2026-12-13/#vision-on-24-gib) | Six short synthetic vision probes passed, including charts and an image-only PDF. That left long-document visual review open. |
| 13 | [How much context is useful?](#what-changed-on-december-13) | A synthetic lookup worked at 134,349 input tokens. A narrower question showed how much reading a second search could save. |
| 14 | [What reaches the model through OpenCode?](results/2026-12-14/) | The approved decision survived a forced checkpoint. Eight chart images arrived byte-for-byte. [Review skill](.opencode/skills/deliverable-qa/SKILL.md) |
| 15 | [Would switching to QUASAR improve coding?](results/2026-12-15/) | Under the same 11G Metal cap, both builds passed 7 of 8 attempts and missed different repairs. Keep ISTA. [Separate evidence failures](results/2026-12-15/#evidence-diagnostic) |
| 16 | [Did the setup survive relocation?](results/2026-12-16/) | Both servers ran under the 12G cap. One caption response added unsupported text, so the strict result remained 14/15. |
| 17 | [Could a reader inspect the whole system?](results/2026-12-17/guide-qa.md) | The [seven-layer guide](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html) connects hardware decisions to recorded replies and evidence failures. |
| 18 | [What connects these ideas?](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/interlinks.html#forecast?graph=domain) | Interlinks became a separate, portable way to explore possible connections. Graph paths represent interpretations, not experimental results. |
| 24 | [Would Neutrino-2 make a useful second reader?](results/2026-12-24/) | Questioning the morning brief led to an independent search. Neutrino used less memory but repeated a wrong figure that a fresh Qwen review caught. Keep Qwen and check the calculation directly. [Trial records](results/2026-12-24/method.md) |
| 26 | [Could local Qwen challenge a research decision?](results/2026-12-26/) | It asked how much context real work uses, then proposed switching models on too little evidence. Keep Qwen. [What would count as a better review?](research/review-loop.md) |
| 29 | [Would Turbo finish the whole job sooner?](results/2026-12-29/) | On the reported Windows workstation, six minutes per extra repair erases the speed gain. The offline reader questioned a claim the excerpts omitted. |
| 29 | [Can I trust a passing check?](results/2026-12-29/timetable.md) | In a local timetable repair, 13 checks bypassed a broken control. Changing stops in a browser exposed it. |
| 30 | [Can Qwen find a correction itself?](results/2026-12-30/) | Two public web readings of the same issue went wrong in different ways. Check what the reader actually saw and where the claim applies. |
| 31 | [Which checker earned the score?](results/2026-12-31/) | Qwen verified the figures but described a different extension. The external results reveal a gap between individual examples and complete documents. |

## What changed on December 13

**Capacity.** With an `11G` Metal budget and no context override, Qwen4 answered a [synthetic lookup](results/2026-12-13/context.csv) correctly at 134,349 input tokens. This was the largest input tested, not the everyday window. The two-pass adapter reduced the available window to 65,521 tokens without improving accuracy on shared cases.

**Retrieval.** In one [3,400-record case without document links](results/2026-12-13/bridge.csv), the model found the duration and both source IDs from either 127,672 tokens (75.61 s) or eight records chosen by Bridge (356 tokens, 2.34 s including selection). Bridge searches again using distinctive words from the first results. A [second SQLite BM25 search](EXPERIMENTS.md#does-bridge-beat-a-second-sqlite-search) matched it on the synthetic template.

On [7,345 public HotpotQA questions](EXPERIMENTS.md#public-retrieval-check--hotpotqa--december-13), two-pass SQLite found both supporting titles in four slots **67.1%** of the time versus **50.6%** for Bridge. That measures retrieval, not answer accuracy. Run `python3 retrieval_audit.py` and `python3 search_audit.py` offline without a model. The second requires SQLite FTS5.

**Alternatives.** [Inkling IQ3_S](EXPERIMENTS.md#first-inkling-iq3_s-trial--december-13) passed both coding fixtures. [Inkling Q4](EXPERIMENTS.md#inkling-ud-q4_k_m--december-13) was slower and requested another read instead of delivering one patch. [TableFree Qwen4](EXPERIMENTS.md#tablefree-short-trial--december-13) ran on llama.cpp with a 15.52 GB file but took longer on the paired archive lookup. In [structured reviews](EXPERIMENTS.md#harness-comparison-delivery-versus-correctness), an exact source quote did not guarantee a correct finding.

## Continue the investigation

[Research decisions and restart prompt](research/README.md) · [Experiment queue](EXPERIMENTS.md) · [OpenCode and DeepSeek Harness](research/harness.md) · [Qwen4 architecture and reasoning effort](research/qwen4-reading.md) · [Agent instructions](AGENTS.md)
