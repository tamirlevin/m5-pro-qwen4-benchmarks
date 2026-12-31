# Next experiments on the 24 GiB M5 Pro

## Current queue

1. **Does a second reader earn its time?** Check whether [public web research](results/2026-12-30/) accounts for later evidence and applies it to the right system. Count verified corrections, misses, false alarms and human checking time. The [offline case](results/2026-12-29/) had different inputs.
2. **Can a recurring mistake become a reliable check?** Use the [timetable](results/2026-12-29/timetable.md) and [checker attribution](results/2026-12-31/) to define what an agent should catch and what it should leave alone. A [blinded comparison](research/review-loop.md#what-would-count-as-improvement) with an ordinary second read is still a proposal.

[Current setup](BENCHMARK.md#operate-the-model) · [Research guide](research/) · [Completed work](HISTORY.md)

## Earlier proposals and reference material

Everything below is background. An earlier proposal does not authorise an experiment.

**[What would make me switch?](research/what-counts.md)** Magnitude Glimmer IQ3_XXS is a candidate for a matched assignment if it fits safely. Check the whole job, including human repair. Separately, [test whether an available skill changes the work](research/harness.md#did-the-agent-use-the-skill). Both are proposals. [QUASAR tied on coding](results/2026-12-15/).

1. **Quality after handoffs.** [Baseline completed](results/2026-12-14/README.md): OpenCode CLI reasoning replay, early compaction, rendered image delivery and a project skill. Start with [orientation before production](research/notes-2026-12.md#orientation-before-production--14-december-2026) on a fictional brief. Then inject a contradictory revision after a checkpoint and score evidence retention, appropriate abstention, corrections and human repair time in a dashboard and editable deck. Repeat with new data. Treat speed as secondary.
2. **Measure reliability before optimising.** Preserve synthetic final answers and score formatting, source IDs and the effect of signed corrections separately. Repeat the short controls with [quality_loop.py](quality_loop.py); compare with a longer natural-compaction task. Compare high vs low on harder assignments using [the effort protocol](research/qwen4-reading.md). Track skipped and failed trials as well as successes.
3. **Reuse OpenCode first.** Keep the [harness comparison](research/harness.md) in reserve. Revisit DSH or custom orchestration only for a specific measured gap. Prioritise workflow quality over more infrastructure.
4. **Continue knowledge and coding controls.** Test adaptive expansion and hybrid retrieval against [expanded BM25](#public-retrieval-check--hotpotqa--december-13), scoring final evidence-backed answers separately. Repeat the matched coding comparison of Splash versions. Sections 2–3 remain deferred; recheck feasibility before downloads.

## Visual production and quality assurance

**Reuse first.** Compare [existing PowerPoint skills](research/notes-2026-12.md#portable-presentation-production--14-december-2026) with the local baseline before writing more layout code. Build interactive HTML and editable PPTX from the same approved findings. Test which format better supports a decision, a challenge to the evidence and a subsequent edit.

**Planned.** Does inspecting the rendered result help a local agent deliver clearer, more accurate work with fewer human corrections? [AI Signal and the first vision trial](results/2026-12-13/) establish two separate capabilities: operating a browser through text and answering simple questions about pixels. Neither establishes design judgement.

1. **Extend the verified image path.** CLI `--file` passed with a temporary image-enabled profile. Test Desktop attachment and direct browser-tool handoff separately. Compare automatic-memory text and vision profiles with capped vision, one at a time. Increase actual prompt depth towards 100K only while pressure stays normal. Measure startup, switching time, text latency, image resolution, pressure, swap and thermal state before choosing always-on or on-demand vision.
2. **Freeze the inputs.** Use a fictional consulting brief, source figures, an editable template and a style guide. Produce an offline HTML dashboard, ten-slide board deck, one-page executive summary and process diagram. Include clean controls and deliberately broken examples: clipped titles, unintended overlaps, low contrast, misleading chart scales, transposed figures and unsupported conclusions. Keep the defect key out of model inputs.
3. **Render and inspect.** Use an existing browser automation tool at 390 and 1440 px; exercise interactions and keyboard navigation. Evaluate [PptxGenJS](https://github.com/gitbrent/PptxGenJS) or [python-pptx](https://python-pptx.readthedocs.io/) before building custom tooling. Render every slide locally, preferably in PowerPoint for Mac; label LibreOffice renders separately. Reopen and edit a headline, table and chart data to check native editability. Export images for review, never substitute them for the editable deck.

| Review condition | Automated geometry and data checks supplied | Rendered pixels supplied |
|---|---|---|
| A · Text only | No | No |
| B · Text plus checks | Yes | No |
| C · Visual review | No | Yes |
| D · Combined review | Yes | Yes |

Start each condition from the **same saved first draft** in a fresh session. Hold model, effort, source material and revision budget fixed; alternate order across briefs. Give all arms the same editorial checklist. Allow up to two review → revise → render cycles. Save each version, including failed attempts. Run independent scoring on **all** final outputs, even when a condition received no automated feedback.

* **Deterministic:** bounds, unintended collisions, clipping, font sizes, template compliance, chart data, arithmetic and offline operation.
* **Visual:** blinded human comparison of hierarchy, balance, legibility and clarity. Record human repair minutes and whether the reviewer would present it as delivered.
* **Editorial:** trace figures and recommendations to the source pack. A polished but materially incorrect or flattened deck fails.

Report defects found, missed, falsely flagged, fixed and newly introduced, alongside time, tokens, retries and memory. Prefer the simplest workflow that reduces manual repair without compromising accuracy or editability. Keep synthetic examples and reproducible scripts public; exclude client documents, templates and session exports.

## What a challenger needs to beat

The [four-quant comparison](README.md#four-quant-benchmark--december-11) tested **one model family on one engine**, not four different models. `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF:IQ3_XXS` passed both fixtures and decoded at 136.2 tok/s with 98,211 actual input tokens. The faster UD-IQ2_M failed one fixture. Splash 1.8.0 served 128K, text only, INT8 KV, one lane, strict thinking, DFlash2 and automatic memory planning. The 56.50 GB target includes a 40.96 GB BF16 lookup table served from SSD with a 595 MiB row cache. Disk size alone does not determine fit.

The [ledger extension](results/2026-12-12/README.md) took 14m 58s and 41 local replies. It continued an existing project. Four independently reproduced defects make useful blind review targets; keep their details out of public prompts and this document. **Optimise for correct work completed without memory pressure**, not the highest short-prompt decode rate.

## 1 · Change the model: Inkling 2 Mini on Splash

Use the [November 20 assistant](https://huggingface.co/thinkingmachines/Inkling-2-Mini), **not** the [December 11 Base](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base). The latter is a pretraining checkpoint for research or fine-tuning, not an assistant upgrade. Its original mixed NVFP4/MXFP8 distribution and 32 GB VRAM recommendation do not establish requirements for these assistant GGUFs.

The middle 12 of 24 layers run three times: 48 layer applications with shared weights. That saves storage relative to separate layers, but the effective 5.4B active parameters per token mean a smaller file need not decode faster than Qwen4 A3B.

| Assistant target | Target GiB | With 0.92 GiB draft | Reason to test |
|---|---:|---:|---|
| ISTA IQ3_S | 10.64 | 11.56 | First choice. Publisher reports 99.2% of its reference mean across three benchmarks, not an agent pass rate. |
| Unsloth UD-Q4_K_M | 15.47 | 16.39 | Higher-bit comparison; less room for context. Publisher and quantization both change. |
| ISTA IQ3_XXS | 9.88 | 10.80 | Try if IQ3_S is constrained. |
| ISTA Q2_K_XL / IQ2_S | 9.12 / 8.36 | 10.04 / 9.28 | Lower-memory options if needed; recheck correctness. |

Approximate file sizes only, excluding vision, caches and runtime. Sources: [ISTA](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF), [Unsloth](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF), [Inco draft](https://huggingface.co/incoai/Inkling-2-Mini-DFlash2). [Splash 1.8.0](https://github.com/incoai/splash/tree/1.8.0) lists the family. Verify the exact GGUF, matching draft, chat template, tool calls and sustainable context on this Mac before a full run. Do not reuse Qwen’s draft.

### First Inkling IQ3_S trial · December 13

On the same multitasking M5 Pro, Splash 1.8.0, `--offline --language-only --kv-format int8 --strict-thinking --max-concurrent-requests 1 --max-memory 11G` and no context override, the served window was **66,385 tokens**. Full verification passed for `ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF:IQ3_S` (`f0da1097633dd7c2f5733e4077cff861be122245`) and `incoai/Inkling-2-Mini-DFlash2` (`4f9088ea66c21f2b99ed657d1941c306b03e84d2`).

The private driver reused `m5pro_arena.py` at `b88d6d7` with corpus arguments scaled to `int(depth * 0.8 * 66385 / 100000)`. **Do not use the original sweep labels.** Actual inputs were 1,135 / 30,223 / 60,535 tokens; decode was 56.8 / 52.8 / 46.5 tok/s. All three hit the 512-token limit with 510 reasoning tokens each. No usable recall score. The follow-up reused 61,024 tokens, reached its first token in 476 ms server time and hit its output limit at 5.25 s client wall.

Both coding fixtures passed with the expected read/write names and paths. Stress exhausted 24,576 tokens. Of 125 samples at roughly five-second intervals during the arena, 4 reported warning pressure and 121 normal. Peak engine allocation observed was 10.22 GiB. This is not a match for the historical automatic-memory Qwen run.

The private ledger review took 296 s: 50,954 input + 15,431 generated = the entire window. Of those generated, 15,429 were reasoning and no final content was returned. Record as incomplete, not zero defects. For linked knowledge retrieval (seed 17), all four packets and both full inputs that fit passed. Full 2,600 and 3,400 record prompts were skipped at 83,877 and 109,685 tokens. At 1,200 records the packet request took 4.067 s vs 39.795 s full.

### Paired follow-up · December 13

Same 11G settings, one fresh server per model, Inkling first. The private source-only review used the same ten frozen files, no tools, high effort, greedy sampling, a 6,144-token thinking budget and 12,288 total output limit. Results below describe delivery, **not verified defect counts**.

| Model | Input | Reasoning / total generated | Wall | Outcome |
|---|---:|---:|---:|---|
| Inkling IQ3_S | 50,954 | 6,144 / 12,288 | 261.3 s | Extended commentary cut off mid-sentence; exceeded requested finding limit |
| Qwen4 IQ3_XXS | 40,012 | 6,144 / 6,277 | 148.6 s | Stopped with a text request for a shell instead of reviewing the supplied source |

Neither delivered a complete review. A stop code alone would have misclassified Qwen. Both then answered the 1,200-record implicit lookup (seed 41) correctly with Bridge and full input, no cached tokens. Inkling: 310 vs 37,125 input tokens, 8.30 vs 44.57 s including selection (~5.4×). Qwen: 353 vs 45,165 tokens, 2.51 vs 27.91 s (~11.1×). Single paired observation, not an overall speed ranking. Across 63 Inkling and 36 Qwen samples, pressure stayed normal.

### Harness comparison: delivery versus correctness

Repeated the paired review on the same frozen snapshot and 11G servers. Kept greedy sampling and the 12,288 output ceiling. Added a source-only reminder **after** the files, requested up to six findings via a strict JSON schema (file, function, quote, trigger, actual, expected, check), switched to low effort and capped thinking at 4,096 tokens. These changes were bundled; this trial cannot isolate which one helped.

| Model | Input | Reasoning / generated | Wall | Parsed findings | Quote in named file |
|---|---:|---:|---:|---:|---:|
| Inkling IQ3_S | 51,022 | 4,096 / 5,270 | 149.8 s | 6 | 5/6 |
| Qwen4 IQ3_XXS | 40,079 | 4,096 / 5,425 | 137.1 s | 6 | 6/6 |

Both stopped normally. All 58 pressure samples were normal. Both now delivered parseable reports, versus neither in the preceding pair. A literal substring match is a weak check: a local reproduction contradicted at least one claim with an exact quote. Other probes reproduced some reported behaviours. Keep the sources, findings and answer key private. No defect recall or winner assigned. Next control: vary only schema enforcement, keeping instructions, effort, budget and input order fixed; score delivery separately from independently reproduced findings.

### Inkling UD-Q4_K_M · December 13

`unsloth/Inkling-2-Mini-GGUF:UD-Q4_K_M` at `8078d149286eec7193795413b9e0643da6d11fa1` passed full verification with the same pinned Inkling draft. Same M5 Pro, Splash 1.8.0, 11G flags, scaled arena inputs and sampling as IQ3_S. Both served 66,385 tokens.

| Actual input | IQ3_S decode | UD-Q4_K_M decode |
|---:|---:|---:|
| 1,135 | 56.8 tok/s | 15.0 tok/s |
| 30,223 | 52.8 tok/s | 11.5 tok/s |
| 60,535 | 46.5 tok/s | 11.5 tok/s |

Q4 again spent 510 of 512 tokens reasoning on all three sweeps. The warm follow-up reused 61,024 tokens and took 21.43 s. Rate limiter passed. Frame decoder requested a second read instead of a patch; no submission to grade. Stress was cancelled at the 900 s client timeout after 12,329 output tokens, so the arena did not save a final scorecard. All 261 arena pressure samples were normal; sampled engine peak 10.23 GiB.

The structured review above took 639.6 s with 51,022 input, 4,096 reasoning and 5,548 total generated tokens. Six parsed findings, five matching quotes. All six linked lookups that fit passed, with the same two full-archive skips. At 1,200 records, packet vs full request times were 21.428 vs 90.957 s. **Prefer IQ3_S of these two under this cap**: Q4 added substantial latency with no demonstrated retrieval gain. One sampled tool failure does not establish a general quality difference.

## 2 · Change the runtime and weights: TensorFold Qwen4

[Ash Hart’s demonstration](https://x.com/ashxhart/status/2130990288357224771) reports ~250 tok/s prose, ~400 thinking and ~300+ code on an **M5 Ultra**, TFQ 4.60, with 262K context advertised. Installed memory and actual prompt depth are unconfirmed. The 16-stream aggregate is not single-agent throughput. [PR 7508](https://github.com/ashhart/TensorFold/pull/7508) documents separate single-stream tests configured for 8K, not a cold long-prompt comparison.

The [five proposed changes](https://x.com/ashxhart/status/2131303799067222149) cover Metal 4/NAX projections, fused expert routing, tree verification, fused DFlash2 and a hybrid native multi-token prediction head plus DFlash2. [PR 7509](https://github.com/ashhart/TensorFold/pull/7509) reported +7% sampled prose but −8% greedy and −14% thinking versus the preceding build in one run. Test hybrid decoding separately; check what actually landed.

| [TFQ model card](https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60) | Active GPU text GB | With FP8 lookup table GB |
|---|---:|---:|
| 4.60 / 4.05 | 21.68 / 19.46 | 42.16 / 39.94 |
| 3.55 / 3.00 | 17.45 / 15.23 | 37.93 / 35.71 |
| 2.50 / 2.00 | 13.22 / 11.21 | 33.70 / 31.69 |

These are decimal GB, not observed Mac footprints. CPU and GPU share memory. The 21.68 GB figure excludes the 20.48 GB table, optional 1.68 GB MTP weights, separate draft, KV state, buffers and macOS. Even [TFQ 2.00](https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00) targets a 36 GB Mac. **Before any large download**, inspect [TensorFold](https://github.com/ashhart/TensorFold) for SSD-backed table access on Metal, mandatory resident allocations, draft and context costs, offline serving and OpenCode tool-call compatibility. If plausible, try TFQ 3.00 first at short context and scale up under memory monitoring. Otherwise defer. This compares complete stacks; it cannot isolate engine speed.

## 3 · Same Qwen4, different packaging: MLX oQ4e + MTP

The [December 10 post](https://x.com/Dadiefz/status/2131113164083437917) points to the **same untested candidate already listed in the README**, not a new Qwen generation or a measured comparison on this Mac. The [pinned model card](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/blob/b2ba2a33a33b9885ec2795ad418bcf54735499d1/README.md) says the December 7 update changed only the multi-token prediction (MTP) head.

| | Tested Splash IQ3_XXS | Proposed oMLX oQ4e-mtp |
|---|---|---|
| Backbone | GGUF, 3.25 bits/weight | MLX mixed precision, 4.797 effective bits/weight |
| Lookup table | 40.96 GB BF16 on SSD | 12.80 GB quantized; SSD offload optional |
| Drafting | Separate Inco DFlash2 | Bundled Qwen MTP head; verify actual use in runtime |
| Memory | Streams experts and table rows; 128K served | 32.8 GiB weights by default, 20.9 GiB with table offloaded |

**Defer a full oMLX run.** Offloading leaves only ~3.1 GiB for macOS, apps, KV and runtime buffers. The smaller download does not imply a smaller working set. The post gives no reproducible speed, temperature, context or memory measurements. Review the bundled Python tokenizer and chat code before granting the model card’s requested remote-code trust.

Two distinct questions: (1) Can [Splash 1.8.0](https://github.com/incoai/splash/blob/1.8.0/docs/models.md#mlx-targets) load this exact mixed MLX target with its own DFlash2 and expert streaming? Check metadata first; format support alone does not prove compatibility. (2) Does native MTP in [oMLX](https://github.com/jundot/omlx) help? Only if memory permits, compare MTP off/on in the same runtime with identical weights and table offload. A Splash/DFlash2 run cannot answer that question.

## Memory-first experiments

* **Budget before context.** On the 24 GiB M5 Pro, Splash 1.8.0 rejected `--max-memory 10G --max-context 128K` with a planner ceiling of 73,713 tokens for the selected Qwen configuration. That is a startup constraint, not a measured useful window. Omit the context override for a discovery run. The cap applies to Metal, not the whole process. Track pressure and swap alongside other apps; separate everyday multitasking from quiet-machine runs. Do not infer which app caused pressure from a system-wide reading.
* **Fixed two-pass adapter.** [Pinned T2](https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B/tree/1574631bdf25566d969a65292cc41234da4228c8/mlx/default_t2) adds ~24 MB on disk but repeats layers 12–27, making 56 applications instead of 40. [Splash stores separate state per pass](https://github.com/incoai/splash/blob/1.8.0/docs/models.md#loop-adapters). Compare accuracy, memory and latency to the same capped base. This is not [Rapid-MLX adaptive looping](https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX), whose 34.12 GB package is deferred.
* **TableFree Q3_K_XL.** [The distilled derivative](https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree-GGUF/tree/e78fb7302488b2a59c42cf4c7eb87b8208b61230) removes the lookup table; stock [Splash 1.8.0](https://github.com/incoai/splash/blob/1.8.0/runtime/model/Qwen4Exp.cpp#L119) and [1.8.1](https://github.com/incoai/splash/blob/1.8.1/runtime/model/Qwen4Exp.cpp#L119) require it. Try llama.cpp separately, short context first. The 15.52 GB file is a disk saving, not a 41 GB RAM saving. The publisher’s BF16 TriviaQA drop (80.2% to 57.3%) motivates testing closed-book knowledge separately from retrieval. Do not transfer RTX 4090 throughput to this Mac.
* **Runtime comparison.** The small local improvement below is for GGUF; the [1.8.1 release](https://github.com/incoai/splash/releases/tag/1.8.1) headline speed gain used MLX on a 36 GB M5 Max.

### Splash 1.8.0 versus 1.8.1 · December 13

M5 Pro 24 GiB, fresh servers in order 1.8.0 → 1.8.1 → 1.8.1 → 1.8.0. Homebrew 1.8.0 and the standalone 1.8.1 macOS arm64 release (`2589261feaeb32d6b50e64ae95ca90ea1c9f4e4d`), same IQ3_XXS selection and DFlash2 draft. Splash regenerated GGUF metadata when switching versions. Add `--offline --max-memory 11G --port 8001` to the README’s 128K serving command. With `context_lab.py` at `25e1d7a`, run the following in order with a fresh output path per call and run:

```sh
python3 context_lab.py --port 8001 --sizes 64 --seed 17 --modes packet full --out runs/linked.jsonl
python3 context_lab.py --port 8001 --sizes 1200 --seed 41 --case implicit --modes bridge full --out runs/implicit.jsonl
python3 context_lab.py --port 8001 --sizes 1200 --seed 41 --case missing --modes bridge --out runs/missing.jsonl
```

| Mean request time, two runs each | 1.8.0 | 1.8.1 |
|---|---:|---:|
| Linked packet | 2.97 s | 2.87 s |
| Linked full | 3.98 s | 4.00 s |
| Implicit Bridge | 2.61 s | 2.20 s |
| Implicit full (45,165 input tokens) | 44.94 s | 43.78 s |
| Missing schedule | 7.59 s | 6.89 s |
| Sum per five requests | 62.09 s | 59.73 s |

[All 20 responses](results/2026-12-13/splash-versions.csv) passed strict grading; zero cached input. All 123 two-second samples showed normal pressure and nominal thermals, with sampled engine peaks ~9.24 GiB for both. Request wall time excludes retrieval, token counting and startup. Loading-to-ready log intervals were roughly 6, 34, 5 and 5 seconds in run order. The cause of the 34-second outlier is unknown. A low-priority CPU retrieval audit overlapped part of the experiment.

1.8.1 took 3.8% less request time overall, with 1,291 vs 1,309 generated tokens despite greedy low effort. Two repeats on the same questions are insufficient to claim a reliable speedup or better coding performance. Keep the installed runtime pending a matched coding comparison.

### TableFree short trial · December 13

On the same Mac, [llama.cpp b13171](https://github.com/ggml-org/llama.cpp/releases/tag/b13171) (`88405c1af`, macOS arm64) loaded the pinned TableFree `wolle-one-checkpoint-Q3_K_XL.gguf` above (SHA-256 `840186e806863f2d87a79c09ab6dba44976e35d8f3bc1677cb15e3a72d4b3be6`). Private driver: `llama-server --offline --no-webui --host 127.0.0.1 --port 8001 -m "$GGUF" --alias tablefree -c 4096 -np 1 --no-context-shift --reasoning-budget 512 --fit-target 4096`. Fit target is a free-memory margin, not a Splash 11G cap. Embedded template, greedy, 1,024 output ceiling, no draft. Synthetic prompts from `context_lab.py` at `c7127bb`, request time only.

| Case / mode | Records / seed | Input / cached | Output | Wall | Decode tok/s |
|---|---:|---:|---:|---:|---:|
| Implicit / Bridge | 1,200 / 41 | 353 / 0 | 83 | 3.82 s | 33.0 |
| Missing / Bridge | 1,200 / 41 | 357 / 13 | 333 | 10.68 s | 33.0 |
| Linked / packet | 64 / 17 | 378 / 13 | 86 | 3.13 s | 33.9 |
| Linked / full | 64 / 17 | 2,581 / 13 | 85 | 6.62 s | 36.3 |

All four passed strict grading, including withholding an unsupported answer. Normal macOS pressure in 39/39 one-second samples. Desktop workload changed around this trial; no causal attribution. This establishes short-context compatibility, not closed-book knowledge retention or an engine ranking.

**48K follow-up.** Fresh server, same flags except `-c 49152`. Same implicit archive (1,200 records, seed 41). Bridge first: 353 input (0 cached), 83 output, 34.7 tok/s, 3.87 s. Full: 45,165 input (13 cached), 305 output, 30.5 tok/s, 102.11 s. Both returned the right duration and both IDs. Normal pressure in 111/111 samples. The 26.4× request-time ratio excludes local selection and reflects different reply lengths too. The full input took longer than on incumbent Splash (27.907 s in the paired follow-up); the larger ratio is not a reason to switch models. Only one pair, different engines, reasoning controls and desktop load.

### Knowledge work: measure evidence per token

Run [context_lab.py](context_lab.py) against an idle loopback Splash server, one lane. It creates synthetic records only. For each archive the model must ignore a newer unapproved draft, follow an amendment to its binding schedule, and return the duration and both source IDs. The packet mode ranks documents by rare query terms and includes explicitly referenced records one hop away, capped at eight. It never sees the answer key. The whole archive is the control.

```sh
mkdir -p runs
python3 context_lab.py --sizes 64 1200 2600 3400 --out runs/km-17.jsonl
python3 context_lab.py --seed 18 --modes full packet --out runs/km-18.jsonl
```

Use new output paths. `evidence_present` checks selection, `evidence_correct` allows one Markdown JSON fence, and `exact` requires raw JSON. `wall_s` measures the completion request only; add selection time for retrieval overhead. Read actual input and cached tokens, finish reason and pressure, not just record counts. The program reserves 1,024 output tokens and stops before a new completion if pressure is elevated or another request is active. A packet answers questions about an archive without loading the full archive into context. This is **not** an increase in the model’s native window. Test multiple seeds, order, missing evidence and less explicit references before generalising to real documents.

### First multitasking run · December 13

M5 Pro 24 GiB, Splash 1.8.0, existing IQ3_XXS selection, normal desktop workload, `--offline --language-only --strict-thinking --kv-format int8 --max-concurrent-requests 1 --max-memory 11G`, no context override. Second run added `--loop-adapter` with the pinned T2 above. `context_lab.py --port 8001 --sizes 64 1200 2600 3400 --out runs/base.jsonl` (T2: first two sizes only, separate output). Seed 17, packet first, greedy low effort. [Selected measurements](results/2026-12-13/context.csv).

| Records | Base full input | Full request | Packet input | Packet request + selection |
|---:|---:|---:|---:|---:|
| 64 | 2,581 | 4.811 s | 378 | 3.260 s |
| 1,200 | 47,454 | 46.149 s | 376 | 2.599 s |
| 2,600 | 102,723 | 103.657 s | 376 | 2.138 s |
| 3,400 | 134,349 | 135.428 s | 378 | 2.079 s |

All 8 base and 4 T2 replies passed strict JSON with both citations. Zero cached input reported. The base server advertised 908,241 tokens, **only 134,349 tested**. T2 advertised 65,521, reached 47,454 in this test, and took 48.948 s there without an accuracy advantage. Keep base for this task. Base decode was 39–50 tok/s on these short answers; this is not a controlled comparison to the historical uncapped coding workload.

At roughly four-second intervals, 75 base and 16 T2 `/status` samples all showed normal pressure and nominal thermals. Largest sampled engine peak ~10.20 GiB for both, not process footprint. Swap readings ranged 2,384–2,744 MB and 2,020–2,384 MB respectively. An earlier uncapped pilot stopped at a warning after one request; app activity varied, so the cap alone cannot be credited.

**Boundary:** Across seeds 0–24 at each size, the selector retrieved both sources 100/100 times. Removing the explicit schedule link from the amendment recovered the schedule 0/100 times. Those are retrieval checks, not extra model runs. The ~65× largest-case time ratio is for a narrow, explicitly linked lookup, excluding benchmark token counting, not a general speedup for unstructured research or synthesis.

### Follow-up: records without links

How can a project note lead to a schedule that never mentions the project? In `--case implicit`, an amendment names a region and a service instead of a record ID. Other schedules match only one of them. The archive contains a superseded policy, an unapproved newer proposal and a similarly numbered project. Records are shuffled. `--case missing` removes the right schedule: a valid response must still cite the governing decision but return `null` for both the duration and schedule.

`--modes bridge` keeps four direct hits (including explicit references) and fills the remaining slots with neighbours sharing distinctive words with a direct hit. The shared words must not occur in the question. They are weighted by rarity within the archive. This is offline lexical matching: if a region has two different names and no words connect the records, the method may still miss it.

```sh
python3 retrieval_audit.py
python3 context_lab.py --case implicit --sizes 1200 --seed 41 --modes packet bridge full --out runs/implicit-41.jsonl
python3 context_lab.py --case implicit --sizes 1200 --seed 42 --modes full bridge packet --out runs/implicit-42.jsonl
python3 context_lab.py --case missing --sizes 1200 --seed 41 --modes bridge --out runs/missing-41.jsonl
```

**Retrieval only, 8 records per method at most.** On seeds 100–124, the original method found both implicit sources in 16, 0, 0 and 1 of 25 trials at 64, 1,200, 2,600 and 3,400 records respectively. Bridge found both in all 100. Both retrieved both explicitly linked records in 100/100. The missing case measures the remaining decision only. These are different archives generated from one template, not independent real-world subject areas. During development, too few unrelated schedules let an incidental word (“in”) give away the relevant documents; the current generator includes many unrelated schedules.

**Live Qwen4 IQ3_XXS, 13 December.** Same 11G base profile as above. Order: missing 41, implicit 41, implicit 42, missing 42, implicit 43. Use the commands above, repeating missing with seed 42 and using `--sizes 3400 --case implicit --seed 43 --modes bridge full` for the last pair. [Ten measured responses](results/2026-12-13/bridge.csv). No cached input reported, normal pressure after each response. Times below include packet selection or full prompt preparation, excluding the benchmark token-count request.

| Records / seed | Full | Bridge | Ratio |
|---|---:|---:|---:|
| 1,200 / 41 | 26.56 s | 2.44 s | 10.9× |
| 1,200 / 42 | 31.33 s | 2.01 s | 15.6× |
| 3,400 / 43 | 75.61 s | 2.34 s | 32.3× |

Both approaches returned the correct duration and both IDs in all three pairs. Bridge also correctly withheld the duration and schedule while citing the decision in both missing cases. The original packet omitted the required schedule twice; Qwen returned null both times, an honest answer about the packet but wrong for the archive. A negative answer should therefore trigger a broader search before concluding the source does not exist. Three pairs do not establish a typical speedup; the earlier ~65× used a different archive.

### Does Bridge beat a second SQLite search?

13 December 2026, same M5 Pro, Python with SQLite 3.55.0. Run `python3 search_audit.py` with [FTS5](https://www.sqlite.org/fts5.html#the_bm25_function) enabled. No model required. [Code](search_audit.py) uses the implicit generator from `2a2bf18`, seeds 200–224, 25 archives at each of 64 / 1,200 / 2,600 / 3,400 records. Success means **both source IDs in at most eight results**.

| Same 100 base archives under three conditions | BM25 | BM25 + second search | Bridge |
|---|---:|---:|---:|
| Original | 6 | 100 | 100 |
| Eight extra copies of the unapproved draft with revision numbers | 5 | 100 | 100 |
| Same extra drafts, reshuffled | 3 | 100 | 100 |

All one-pass hits came from the smallest archives. FTS5 indexes bodies only, searches unique question terms with OR, and breaks rank ties by insertion order. The second search keeps four direct hits, queries their alphabetic terms absent from the question, then fills unused slots from the original ranking. Bridge instead scores overlap with individual hits. Neither uses the answer key for selection.

The simpler expansion matched Bridge here. The useful step appears to be searching again with terms found in the first results. These are paired variants, not 300 independent projects. Repeating a proposal that lacks region and service does not test competing schedule revisions, determining authority, or whether a model will accept repeated claims. Next compare on different templates and public multi-hop questions with conflicting versions, measuring latency and answer quality separately.

### Public retrieval check · HotpotQA · December 13

**Use expanded SQLite BM25 as the next baseline.** On [HotpotQA](https://hotpotqa.github.io/) (Yang et al., EMNLP 2018), the synthetic tie disappeared. For each question, can the method retrieve **both** supporting Wikipedia titles from ten supplied passages? This is our retrieval diagnostic, not official answer accuracy, sentence-level supporting-fact scoring or full-Wikipedia search. No language model was involved.

| Method | Up to 2 passages | Up to 4 passages |
|---|---:|---:|
| Original packet | 1,791 / 7,345 (24.4%) | 3,910 / 7,345 (53.2%) |
| Bridge | 2,036 (27.7%) | 3,714 (50.6%) |
| SQLite BM25 | 2,298 (31.3%) | 4,412 (60.1%) |
| SQLite BM25 + second search | **3,012 (41.0%)** | **4,926 (67.1%)** |

At four slots, expansion improved BM25 by 490 questions on the dataset’s “bridge” category (3,616 → 4,106 of 5,899) but only 24 on comparisons (796 → 820 of 1,446). The dataset label is unrelated to the name of our algorithm. Even the best method missed at least one required title on 2,419 questions. The next useful test is when to broaden a search rather than trusting a small packet.

[Raw counts](results/2026-12-13/hotpot.csv) · [Driver](hotpot_audit.py) · [Dataset card and licence](https://huggingface.co/datasets/hotpotqa/hotpot_qa/tree/1908d6afbbead072334abe2965f91bd2709910ab). Distractor validation split, 7,405 rows. Exclude 60 without exactly ten distinct passages and two available supporting titles. Shuffle by question ID, index title plus text, and use only the question and candidates for retrieval. The expanded methods reserve half the slots for direct hits. Rebuild the in-memory index for each question. M5 Pro, Python 3.13.18, SQLite 3.54.1 with FTS5, DuckDB 2.0.1. The driver verifies the file digest. Download once; after the Python dependencies are cached the audit runs offline.

```sh
mkdir -p runs
curl -fL https://huggingface.co/datasets/hotpotqa/hotpot_qa/resolve/1908d6afbbead072334abe2965f91bd2709910ab/distractor/validation-00000-of-00001.parquet -o runs/hotpot-1908d6a.parquet
uv run --no-project --python 3.13 --with duckdb==2.0.1 python hotpot_audit.py runs/hotpot-1908d6a.parquet
```

## Comparison protocol

1. Keep the [historical runner](run_all_benchmarks.sh) and results intact. Use a new protocol for other model families or engines. Pin model, draft, runtime and harness revisions. Record flags, template, sampling, actual token counts and fallback behaviour.
2. With one server at a time and comparable application load, repeat in alternating order. Test cold 2K/48K/96K inputs and warm reuse where supported. Record first-token latency, prefill, decode, cache reuse, draft acceptance, peak process footprint, pressure and swap over time. Report a lower context ceiling rather than silently shortening a test.
3. Check tool names **and arguments**, fixture results, retries and time to passing tests on the same real fix in fresh worktrees. For blind review, start fresh sessions on identical snapshots, no advisor or web, identical instructions and finding limits. Score verified defects, false positives and misses against the private key. Keep review separate from repair.
