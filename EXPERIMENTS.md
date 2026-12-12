# Next experiments on the 24 GiB M5 Pro

Decision snapshot · 12 December 2026. **Keep Qwen4 IQ3_XXS on Splash. Test the Inkling assistant first; investigate TensorFold memory handling before downloading weights.** The alternatives below are untested here. Recheck upstream revisions and support before running.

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

## Comparison protocol

1. Keep the [historical runner](run_all_benchmarks.sh) and results intact. Use a new protocol for other model families or engines. Pin model, draft, runtime and harness revisions. Record flags, template, sampling, actual token counts and fallback behaviour.
2. With one server at a time and comparable application load, repeat in alternating order. Test cold 2K/48K/96K inputs and warm reuse where supported. Record first-token latency, prefill, decode, cache reuse, draft acceptance, peak process footprint, pressure and swap over time. Report a lower context ceiling rather than silently shortening a test.
3. Check tool names **and arguments**, fixture results, retries and time to passing tests on the same real fix in fresh worktrees. For blind review, start fresh sessions on identical snapshots, no advisor or web, identical instructions and finding limits. Score verified defects, false positives and misses against the private key. Keep review separate from repair.
