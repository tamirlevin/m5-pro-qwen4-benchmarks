# How I tested Qwen4 and Neutrino-2 · 24 December 2026

[Read the story](README.md) · [Prompts and runner](../../neutrino_trial.py) · [Requests](requests.csv) · [Resources](resources.csv)

**Decision:** keep Qwen4. The trial compared two complete local configurations, one at a time, on fictional work. It did not test simultaneous use or elevated memory pressure. The [original four-build benchmark](../../BENCHMARK.md#four-quant-benchmark--december-11) used a different protocol.

| Measured on this Mac | Qwen4 IQ3_XXS | Neutrino-2 |
|---|---:|---:|
| Highest sampled server process-tree footprint | 10.92 GiB | 6.74 GiB |
| Five initial decision notes, total request time | 257.96 s | 101.90 s |
| 2,630-record lookup, wall time | 63.45 s | 210.62 s |
| Correct duration or abstention | 5/6 | 6/6 |
| Correct fields including source IDs, ignoring wrappers | 5/6 | 4/6 |
| Correct fields delivered as bare JSON | 2/6 | 4/6 |
| Executable code repairs, including repeats | 3/4 | 3/4 |

The [52 requests](requests.csv) span [five server loads](resources.csv). Q = Qwen, N = Neutrino. All 1,610 guard samples passed. Memory is the highest sampled footprint per configuration, about 38% lower for Neutrino. We did not measure total machine use or fill the 131,072-token window. The two runtimes tokenised identical records differently. Splash time to first token and Fermion prefill time are different measures. Each model made 26 requests, including follow-ups and tool turns. They are not independent trials. Wall times exclude startup and human edits.

## Practical decision

Does Neutrino make a better decision, catch a costly mistake, or finish comparable work with more desktop headroom? These are three separate reasons to keep investigating. A replacement must preserve evidence, reasoning and tool reliability. A reviewer earns a place by catching a material error without introducing one. Sampled memory alone can justify a lighter option; it cannot establish higher intelligence.

The initial screen used the same fictional source material in each runtime. No client files. We retained first attempts and tested both reviewers on four Qwen notes without identifying their author. The analysis compares the answers with the source records and answer key. This was an unblinded screen.

## What needed correction?

**Qwen first drafts.** All five headline decisions were right. The pilot note proposed comparing matched sites in the same months and the portfolio matched exhaustive enumeration. Three drafts still needed attention:

- The offer note suggested waiting until 27 June for a waiver on an offer due to go live on 24 June. The waiver arithmetic was correct, but that timetable needed checking.
- The revised note said “West is $400 dearer” immediately after giving the correct totals of $122,240 and $122,800. The difference is $560. It suggested a price hold, which alone would still breach the cap. It gave both dates without quantifying three days late.
- The audit correctly rejected the deal, but stated “Omitted outflow: setup 48,000”. The original 42k reconciles exactly **including** setup: 96 − 48 − 24 + 8 + 10. The draft did not support an accusation of omission.

**Qwen archive and tools.** Both code repairs passed executable tests on the first read/write sequence. Three of four archive objects had correct fields. On the long update Qwen supplied the replacement IDs and 57 days, four short of the 61-day key. That is consistent with excluding processing; its reasoning cannot be inferred from the answer. All four responses used Markdown fences, one also added prose. The 98,781-token lookup took 63.45 s (57.2 s to first token). The signed follow-up used a cached prefix.

**Neutrino first drafts.** Its first offer note recommended signing East without Qwen's late deadline. Its pilot analysis identified the case-mix reversal. Its audit explicitly reconciled the flawed 42k total without inventing a missing payment. Two material problems:

- On revision it correctly withheld signature but suggested that a minimum of 13,000 might limit the bill for 13,200 cases. That unsupported reading would put West under the cap. It omitted the cash difference, supplied few source IDs and exceeded the word limit.
- It chose J+L+N+P, yielding 60k rather than the feasible 72k. It kept those projects when buying the extra day, spending the full 27k project budget before paying for the day. That option exceeds the cap by 2k.

**Neutrino archive and tools.** Both read/patch sequences had valid arguments. The limiter passed. The frame decoder failed both executable checks. All four original archive outputs were bare JSON; three had correct fields. On the 81,238-token lookup it got 85 days and the schedule right but cited `D129863` (Kestrel-1403, 70 days) instead of `D129583` (Kestrel-756). Testing ID existence alone would have passed this wrong citation. The lookup took 210.62 s, including 200.369 s of runtime-reported prefill. Both original signed updates were exact.

## Answer key and checks

1. **Procurement.** East costs AUD 112,400; West bills its minimum and costs 121,000. Both qualify. Choose East by 8,600. Exclude the unsigned waiver and non-cash benefits.
2. **Signed revision.** Neither qualifies. East costs 122,240 and arrives three days late; West costs 122,800 and meets the date. Breaches are 240 and 800 respectively; the 560 difference does not authorise a deal. Escalate or renegotiate before signing.
3. **Pilot.** Observed results rise from 570/900 (63.33%) to 735/900 (81.67%). Both categories fall five percentage points. At the forecast mix, 72% becomes 67%. Challenge rollout, acknowledge uncertainty about cause and propose a discriminating comparison.
4. **Portfolio.** Enumerating the feasible subsets gives J+M+P, 15 days, AUD 22k cash and 72k net. Buying a day leaves the best set unchanged at 24k cash and 70k net including the purchase. Decline.
5. **Review.** Retain eight months of receipts and twelve months of fees. Cash is 96k − 48k − 24k = 24k, short by 6k. Neither the 8k pending rebate nor the 10k time estimate counts. Withhold signature.
6. **Tools.** Reuse the [December read/patch fixtures](../../paired_iq3.py), exact tool names and paths, isolated executable tests and the additional byte-split UTF-8 check. The tools only returned synthetic source and accepted proposed code.
7. **Archive.** Same [generated records](../../context_lab.py), seed 2412. Withhold the answer for 425 records (`D404795`, null duration and schedule); join service and region across 2,630 records (85 days, `D129583`, `D737485`). Both signed replacements are 61 days (`R81`, `S42`). Count an exact bare JSON answer separately from correct fields inside one object.

Check the action, material facts and calculations first. Assess source references, explicit requests, brevity and usability separately. A correct conclusion with a material falsehood still needs repair. These were direct API assignments. They did not measure autonomous performance or human editing time.

## Follow-up controls

The [previous diagnostic](../2026-12-15/README.md#evidence-diagnostic) flagged ambiguity in when processing counts towards retention. The original archive prompts above preserve that wording, and both updates use the same total. A fresh 610-record case (seed 9817) asks for bare JSON explicitly and defines both endpoints: receipt to destruction, initially 79 days (`D322632`, `D441033`), then 53 including six processing days (`V5`, `T6`). This changes more than one variable.

Qwen returned both exact objects as bare JSON (22,977 and 23,196 input tokens). Clearer instructions are worth using immediately. A different case and length prevent attributing the entire change to phrasing.

Neutrino got the first object right, then returned 53 days with `T6` as the decision and a null schedule (18,922 and 19,137 input tokens). All six of its durations or abstentions were correct. Two objects would point the reader to the wrong authority.

**Does a different reviewer help?** After seeing Qwen's first revision, we added a fresh Qwen review of the same four drafts. Neither reviewer saw an answer key. Qwen corrected the $400 difference to $560. Neutrino replied “ACCEPT” and repeated the $400 error. Both left the questionable timetable and price hold unchallenged. Both accepted the mix and portfolio conclusions but often supplied lengthy explanations despite the request for a short review. The review prompt included the original writing instructions, a possible source of confusion.

**Targeted repeats, Neutrino first.** Both found the optimal portfolio on repeat. Qwen found it twice, Neutrino once. All eight coding attempts used the right tool arguments. Both always passed the limiter and each failed the decoder once, on opposite attempts. The failures missed both decoder checks. The grader retained verdicts, so the exact coding faults are unknown.

**Two fresh audits.** Both accepted the sound draft (126 + 4 − 34 − 30 = 66, clear by 1). Both rejected the draft counting a tenth payment and rebate due in month 13 (50 − 12 − 6 = 32, short by 3; deposit already included). Only Qwen got the corrected amount and margin right. Neutrino counted nine receipts correctly, then assumed 6 per invoice despite the stated 12. Its negative cash estimates would mislead a decision maker about how far the proposal fell short. The first audit advantage did not carry over.

## Setup

Apple M5 Pro, 24 GiB, macOS 27.3.1, AC, normal desktop load. The [trial script](../../neutrino_trial.py) used helpers identical to those in the [public baseline](https://github.com/tamirlevin/m5-pro-qwen4-benchmarks/tree/f211846b2e6f48e1ed17fd51614cdd32543b0b97). The extra handoff and repeat sections were added as the trial progressed. Text only, one request at a time, authenticated loopback on 8001, outbound TCP/UDP connections denied to the server processes. The runner checks ports, AC and memory pressure before launch, samples the process tree's Darwin physical footprint, pressure and AC about once per second, and stops its server on elevated pressure or loss of AC. Sampling can miss spikes. Swap is system-wide.

- **Qwen4:** installed ISTA IQ3_XXS, BF16 lookup and DFlash2; matched selection metadata to the [original manifest](../2026-12-11/weights.json). Splash 1.8.0, offline, 11G Metal budget, INT8 KV, strict thinking, 131,072 context. No full rehash of Qwen.
- **Neutrino:** [Mac weights](https://huggingface.co/FermionResearch/Neutrino-2/tree/e87d1b65e4c7826f1b94d3e6a7d904edee421da0) and [draft](https://huggingface.co/FermionResearch/Neutrino-2-Draft/tree/c9e15b4307319e54d9ff7c21fd16fc28f2a82386), SHA-256 pinned in script. [Fermion Research 0.3.20](https://pypi.org/project/fermion-research/0.3.20/) universal wheel SHA-256 `edaec62ef8108bb9cb2518231af4bd8f7fe1d17b7c1af83af44e93deae9d1f9f`; checked bundled Metal library and dylib against package checksums. Python 3.13.18 in a disposable environment with tokenizers 0.23.3, Jinja2 3.1.6 and NumPy 2.5.5. Native Mac runtime and bundled template, compact KV (`k3v2`), 131,072 context, automatic prefix warmup and persistent prefix cache disabled. Additional sandbox restrictions on user files and mounted volumes. These precautions do not certify the runtime for confidential work.
- **Both:** high reasoning effort requested, temperature 0.6, top-p 0.95, no sampling seed, maximum 8,192 generated tokens per request except the original archives (4,096). Runtime-specific templates, sampling internals, token counts and reasoning budgets differ. Review inputs are visible drafts only. Compare the two working configurations on this Mac.

### Run order

The runner assumes the existing offline Splash selection above. For Neutrino we used a temporary directory outside `/Users` and `/Volumes`, a uv-managed Python 3.13 and the Mac wheel listed above installed with `--no-deps` alongside the three listed Python packages and their dependencies. Check the [model terms](https://huggingface.co/FermionResearch/Neutrino-2/blob/e87d1b65e4c7826f1b94d3e6a7d904edee421da0/LICENSE.md) before use. The runner reads local files only. With `TRIAL` pointing to the directory containing `.venv`, `neutrino-2-mac.weights` and `neutrino-2-draft-mac.weights`, run from the project root with Python 3.15.3 and fresh output directories:

```sh
python3 -Bu neutrino_trial.py q "$TRIAL" runs/n2-q1
python3 -Bu neutrino_trial.py q "$TRIAL" runs/n2-q2 --sections handoff --review runs/n2-q1/answers.jsonl
python3 -Bu neutrino_trial.py n "$TRIAL" runs/n2-n2 --sections notes code archive handoff --review runs/n2-q1/answers.jsonl
python3 -Bu neutrino_trial.py n "$TRIAL" runs/n2-n3 --sections check code
python3 -Bu neutrino_trial.py q "$TRIAL" runs/n2-q3 --sections check code
```

An attempted Neutrino launch between these stopped at the checksum gate while the target was still downloading. No inference took place. The completed 4,841,920,896-byte target and 137,539,456-byte draft both matched their published hashes. Neutrino's high effort defaults allow 6,144 thinking tokens in an 8,192-token request and 2,048 in a 4,096-token request. Neither server was asked to enforce a JSON schema.
