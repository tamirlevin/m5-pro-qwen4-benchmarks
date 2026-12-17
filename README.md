# Qwen4 coding-agent benchmarks on a 24 GB M5 Pro

**[Resume the research in a fresh chat →](research/README.md)** Questions we asked, what changed our minds, open ideas and a copyable restart prompt. [Current experiment queue](EXPERIMENTS.md#current-queue) · [OpenCode and DeepSeek Harness](research/harness.md) · [Qwen4 architecture and reasoning effort](research/qwen4-reading.md)

**[December 15 · ISTA vs QUASAR IQ3_XXS](results/2026-12-15/)** Both passed 7 of 8 coding attempts under the same 11G Metal cap. Each missed a different OpenCode repair. Keep ISTA; the lower published divergence did not lead to more passing tasks here.

**[December 14 · Does OpenCode retain context and deliver screenshots?](results/2026-12-14/)** In isolated local runs, the default Splash template retained reasoning across turns, Qwen kept the approved answer through one forced checkpoint, and eight rendered chart images arrived byte-for-byte. Includes a reusable [deliverable QA skill](.opencode/skills/deliverable-qa/SKILL.md) and an offline regression runner.

**[Explore the interactive guide: Inside my local AI workstation →](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html)**

Select any of seven layers, follow a request through OpenCode and Splash, or see how 56.50 GB of target weights run on 24 GiB of unified memory. **In practice** connects the architecture to recorded outcomes, including all 41 replies in a coding session and a well-formatted answer that cited the wrong schedule.

**[Start with the document search demo →](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html#evidence)** Compare four recorded answers to one question. Can you tell whether a source is missing or the search simply missed it? Uses fictional records and runs entirely in your browser.

**Offline:** Open the [HTML file](docs/how-it-works.html), select **Download raw file**, then open it in a browser. No Splash installation or model download required.

**Start with `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF:IQ3_XXS` in Splash.** On this Mac it passed both coding fixtures, decoded at **136.2 tokens/s with 98,211 input tokens**, and returned an answer on the high-effort stress prompt before the output limit. Unsloth `UD-IQ2_M` was faster at that depth (143.6 tokens/s) but failed the frame-decoder fixture. `UD-Q4_K_M` is a useful higher-precision reference: it passed both fixtures but decoded at 80.7 tokens/s at the same depth.

This is a selection for one laptop and one workload, based on a single pass per candidate. The repository captures the experiment before deployment. It does not install a background service. **[Operate the model →](#operate-the-model) · [Repeat the comparison →](#repeat-the-comparison) · [Continue as a new agent →](AGENTS.md)**

**[First offline coding session · December 12](results/2026-12-12/)** — IQ3_XXS extended an existing application in 14m 58s. OpenCode recorded 41 local assistant responses, two local compactions and no new advisor session. The field report separates per-response timings from server-wide statistics.

**[Experiments on 24 GiB](EXPERIMENTS.md)** — measured results, candidate models, inference engines and memory constraints.

## What changed on December 13

**[Can a text-only agent use a browser?](results/2026-12-13/#ai-signal)** Yes. On a public application, Qwen reproduced a historical failure and found a second bug: two different buttons sent the same request. A real browser confirmed the fix against mocked APIs. The agent used page structure and request data, not screenshot interpretation.

**[Can the same Mac run vision?](results/2026-12-13/#vision-on-24-gib)** Yes, for six short synthetic probes including paired charts, overlap and an image-only PDF. All six passed. Keep text-only as the everyday default until we test long prompts and [visual review of HTML dashboards and editable PowerPoint decks](EXPERIMENTS.md#visual-production-and-quality-assurance).

**Keep Qwen4 IQ3_XXS on Splash.** With an `11G` Metal budget and no context override, it answered a synthetic lookup correctly at **134,349 input tokens**. That is the largest input tested, not a recommended everyday window. The two-pass adapter reduced the available window to 65,521 tokens without improving accuracy on the shared cases. Inkling IQ3_S passed both coding fixtures; the larger Inkling Q4 was slower and requested another read instead of delivering one patch. TableFree Qwen4 ran on llama.cpp with a 15.52 GB model file but took longer on the paired full-archive lookup.

**For narrow lookups, try a second search before sending the entire archive.** In one 3,400-record test without document links, Qwen4 got the duration and both source IDs right from either 127,672 tokens (75.61 s) or eight records selected by Bridge (356 tokens, 2.34 s including selection). Bridge finds related records using distinctive words from the first search. A second search using SQLite’s built-in BM25 matched Bridge on this synthetic template. Neither method has established an advantage on real collections.

| Explore | Evidence |
|---|---|
| [Full archives vs selected records](EXPERIMENTS.md#first-multitasking-run--december-13) | [Linked results](results/2026-12-13/context.csv) · [Implicit and missing evidence](results/2026-12-13/bridge.csv) |
| [SQLite vs Bridge](EXPERIMENTS.md#does-bridge-beat-a-second-sqlite-search) | Run `python3 retrieval_audit.py` and `python3 search_audit.py` offline, no model needed. The latter requires SQLite FTS5. |
| [Public HotpotQA check](EXPERIMENTS.md#public-retrieval-check--hotpotqa--december-13) | On 7,345 questions, two-pass SQLite found both supporting titles in four slots **67.1%** of the time vs **50.6%** for Bridge. This measures retrieval, not answer accuracy. |
| [Structured code reviews](EXPERIMENTS.md#harness-comparison-delivery-versus-correctness) | Both models delivered parseable reports after a prompt, budget and schema change. An exact source quote did not guarantee a correct finding. |

These follow-ups vary the model, runtime, workload or memory settings. Compare them within each experiment, separately from the original four-quant benchmark below.

## Four-quant benchmark · December 11

December 11, 2026. Apple M5 Pro, 16 GPU cores, 24 GiB physical unified memory, macOS 27.2.1, Splash 1.8.0. All four entries are quantizations of the same Qwen4-35B-A3B model, run **one at a time** with the same Inco DFlash2 draft. Settings: text only, INT8 KV, 128K **served** context, one request lane, `--strict-thinking`, automatic expert/PLE memory, automatic session-scoped SSD cache. Persistent caching **across server restarts was off**. The warm request reused the prefix within one running server.

**Local measurements.** Decode columns are generated tokens/s (not prompt processing). Task columns show the result of executing the generated Python against the original fixture. Warm wall is the client’s time for the **entire** follow-up. The stress column records *how generation ended*, not whether the code was correct.

| Quant | 2K tok/s | 48K tok/s | 96K tok/s | Warm wall (s) | Rate limiter | Frame decoder | Stress finish (tokens) |
|---|---:|---:|---:|---:|---|---|---|
| IQ3_XXS | 125.6 | 122.9 | 136.2 | 1.13 | pass | pass | stop (18,209) |
| IQ3_S | 137.4 | 107.4 | 115.2 | 1.48 | pass | pass | length (24,576) |
| UD-IQ2_M | 138.4 | 123.5 | 143.6 | 1.93 | pass | fail | length (24,576) |
| UD-Q4_K_M | 94.0 | 76.5 | 80.7 | 2.09 | pass | pass | stop (19,976) |

The three prompts had **1,987 / 49,045 / 98,211 actual tokens** for every model. At the longest depth, `IQ3_XXS` read the prompt at 2,039.6 tokens/s; the cold request took 51.96 s end to end. Its follow-up reused 98,176 tokens and emitted 110: **383 ms server time to first token**, **1.13 s client wall time**. Replies differ in length between models; see `Done · request 4` in each log before comparing wall times.

| Quant | Expert slots in RAM at startup (out of 10,240) | Warm first token, server (ms) | System swap after minus before (MB, as reported) |
|---|---:|---:|---:|
| IQ3_XXS | 7,406 (72%) | 383 | −24 |
| IQ3_S | 6,627 (64%) | 366 | −40 |
| UD-IQ2_M | 8,481 (82%) | 337 | −16 |
| UD-Q4_K_M | 4,996 (48%) | 820 | −16 |

Slot counts measure capacity, **not the fraction of experts read from SSD on each token**. The status snapshots are memory *plans*, not observed peak physical footprints. System swap was already in use; falling endpoint readings do not prove zero swap activity during inference.

### Why these candidates

| Publisher / variant | What varies | GGUF size on disk¹ | Why include it |
|---|---|---:|---|
| ISTA-DASLab `IQ3_XXS` | GSQ-RCO, 3.25 backbone bits/weight, BF16 n-gram table | 56.50 GB | Small trunk with task-level evidence. ISTA measured 62.9% Terminal-Bench 2.1 and 63.7% DeepSWE 1.1 at `xhigh` with the BF16 table; both used one seed. |
| ISTA-DASLab `IQ3_S` | Same table, 3.50 backbone bits/weight | 57.57 GB | Tests spending more of the same memory budget on weights. |
| Unsloth `UD-IQ2_M` | Dynamic low-bit GGUF, IQ4_NL table | 26.61 GB | Speed baseline. A community report on an M5 Pro mini with the same RAM put short-context decode around 140 tokens/s. |
| Unsloth `UD-Q4_K_M` | Dynamic 4-bit GGUF, same IQ4_NL table | 35.18 GB | Splash’s recommended 24 GB reference. Its maintainers measured 46 tokens/s on a *different* 24 GB M6 mini. |

¹ Decimal GB, both target shards, excluding the shared 0.79 GB draft. From the local manifests there are **124.18 GB of unique target and draft weight bytes**, counting each identical table only once. Allow additional room for metadata, temporary downloads and runtime cache. A 40.96 GB BF16 lookup table on SSD still used a **595 MiB RAM row cache** in the ISTA runs.

[ISTA quantization and evals](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF#results) · [Unsloth files](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) · [Splash 24 GB maintainer run](https://github.com/incoai/splash/pull/951) · [M5 community reports](https://github.com/incoai/splash/issues/1057) · [Splash 1.8.0 release](https://github.com/incoai/splash/releases/tag/1.8.0). These external numbers describe their own hardware and protocols. This run does not isolate chip speedups or compare engines. SolsticeAI’s [token agreement measurements](https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF#quality-metrics) on WikiText are not coding task pass rates.

**Considered but not run here:** [LookAtMyQuant](https://github.com/ShinMegamiBoson/lookatmyquant) and [Strata-Metal](https://github.com/qoder3/Strata) are candidates for a separate same-machine comparison. [oQ4e-mtp](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp) is an MLX checkpoint worth testing for the same reason; the card lists 20.9 GiB of weights with SSD n-gram offload, before buffers and context. Its throughput and usable context on this laptop are unknown. [Rapid-MLX’s looped pack](https://github.com/raullenchai/Rapid-MLX/releases/tag/v1.1.7) and [MTPLX’s Qwen4 Bare Speed](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed) target larger memory configurations. [Flint’s](https://github.com/latentmode/flint) published engine comparison used a 48 GB M4 Pro.

## Evidence and test protocol

[`results/2026-12-11/`](results/2026-12-11/) contains four original `arena_*.json` scorecards, four matching `splash_server_*.log` files, and [`weights.json`](results/2026-12-11/weights.json) with target/draft repository revisions, actual upstream shard names, byte counts and SHA-256 digests transcribed from the installed assemblies. The JSON scorecards are byte-for-byte originals. In the logs only the user home and per-user temporary directory paths were replaced by `~` and `$TMPDIR/`. Inspect the results without installing anything: `python3 summary.py`.

[`m5pro_arena.py`](m5pro_arena.py) drives `/v1/chat/completions` with synthetic data. It tests **one already-running model per invocation**; [`run_all_benchmarks.sh`](run_all_benchmarks.sh) starts and stops the four servers sequentially.

| Requests per model | Input and settings | What the result establishes |
|---|---|---|
| 1–3: context sweep | Repeated Python code with three planted rules. `low`, temperature 0.6, top-p 0.95, top-k 20, up to 512 output tokens. Logs show zero cached input on each. | Prefill and decode on these prompts. The original `needle_3of3` is one **substring** boolean: the magic constant already contains `5`, so it cannot independently verify the quorum. Do not report “8/9” or “9/9” correct. |
| 4: warm follow-up | Append the preceding reply and ask for a dataclass. `low`, greedy, up to 256 output tokens. | Prefix reuse, server TTFT and end-to-end latency. The prior answer is visible to the model. |
| 5–8: two mock coding tasks | Two calls per task: request `read_file`, then `write_patch`. `high`, temperature 1.0, top-p 0.95, top-k 20, up to 16,384 tokens per reply. | Rate-limiter boundary/weight checks and incremental frame recovery. `tool_ok` checks the expected first tool name per turn, not full argument/path conformance. The frame fixture JSON-escapes non-ASCII text; it **does not test a split multibyte UTF-8 character**. The `UD-IQ2_M` failure cannot be attributed to UTF-8. |
| 9: reasoning stress | Weighted camera-placement problem on a tree. `xhigh`, temperature 1.0, top-p 0.95, top-k 20, up to 24,576 output tokens. | `stop` with an answer vs. exhaustion (`length`). No solution verifier or retained answers. Zero regex matches for reconsideration phrases does not rule out loops. |

There were **zero flagged empty mid-thought stops** on the monitored tool/stress replies. All arms used `--strict-thinking`; without an off-control or repeated sessions this does not establish its effect. The two `length` finishes used their entire stress allowance for reasoning. These tests include neither a long live repository-editing session nor an on-device chat-quality evaluation. They support trying `IQ3_XXS` first, not a universal quality ranking.

## Operate the model

Use an Apple Silicon Mac supported by [Splash](https://github.com/incoai/splash/tree/1.8.0) (M3 or newer, macOS 26.4+ for this release). In Terminal:

```sh
# First installation; the formula is in Inco's tap.
brew install incoai/tap/splash
splash --version
```

Homebrew installs the version currently offered. The measurements here used **1.8.0** ([release artifacts](https://github.com/incoai/splash/releases/tag/1.8.0), [Homebrew formula at that release](https://github.com/incoai/homebrew-tap/blob/733f0c84105c232fc887143b86f7876c2544ddc7/Formula/splash.rb)). Record any different version rather than silently treating it as the baseline.

```sh
# Start manually; Ctrl+C in this terminal stops the server.
splash serve \
  --model ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF:IQ3_XXS \
  --language-only --kv-format int8 --max-context 128K \
  --max-concurrent-requests 1 --strict-thinking
```

A fresh online start downloads the matching draft and model. With Splash 1.8.0 the fresh ISTA selection uses the BF16 table; check the selected filenames against `weights.json`. Older installations can retain a different table. For the recorded installation on the original Mac, add `--offline` to reuse the assembled model without checking the Hub. For a pinned installation see the runner (it passes **both** revisions and the draft ID).

```sh
# Second terminal, after Ready
curl -fsS http://127.0.0.1:8000/ready
curl -fsS http://127.0.0.1:8000/v1/models
curl -fsS http://127.0.0.1:8000/status
splash pi       # or splash opencode, splash claude or splash codex; client installed separately
```

For general chat, open `http://127.0.0.1:8000/`. For API clients the base URL is `http://127.0.0.1:8000/v1`. `--language-only` excludes screenshot input; `--strict-thinking` suppresses stop tokens in opening reasoning, not output limits. `--persistent-cache --max-cache-disk 32G` is an **optional** daily-use setting if you want prefix reuse across restarts; the baseline did not test that setting. Leave expert/PLE sizing automatic for the initial comparison. See [server and storage settings](https://github.com/incoai/splash/blob/1.8.0/docs/server.md).

### Local paths (defaults on the recorded machine)

| Path | What lives there |
|---|---|
| `~/Library/Application Support/Splash/models/` | `.selections/` links, `.resolved/` assemblies, `.metadata/` tokenizer/config data. Each selection’s `model.json` identifies exactly what is loaded. |
| `~/.cache/huggingface/hub/` | `models--ISTA-DASLab--Qwen4-35B-A3B-GSQ-RCO-GGUF/`, `models--unsloth--Qwen4-35B-A3B-GGUF/`, `models--incoai--Qwen4-35B-A3B-DFlash2/` with refs/snapshots and linked blobs. Follow links rather than counting shared weights again. |
| `$TMPDIR/` · `~/Library/Caches/Splash/prefix-cache/` | Temporary SSD cache used during the run; the second path is the default **if** persistent caching is enabled. Neither is a model-weight store. |
| `~/Downloads/` | Original machine’s harness, runner, four scorecards and four server logs. A fresh clone needs none of these paths to exist. |

To find the original unpinned selection and run the same full preflight check locally (Homebrew layout for **1.8.0**, not a stable public CLI):

```sh
engine="$(brew --prefix splash)/libexec"
model='ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF:IQ3_XXS'
"$engine/python/bin/python3" -s "$engine/install/models.py" --model "$model" --language-only link
"$engine/python/bin/python3" -s "$engine/install/models.py" --model "$model" --language-only verify --full
```

All four original installations passed `verify --full`. A pinned selection can have a different selection link even for identical cached files; verify with the same selection flags used to prepare it. On a Mac with `HF_HOME`, `HF_HUB_CACHE` or `SPLASH_DATA_DIR` overrides, consult the selection manifest rather than assuming these defaults.

## Repeat the comparison

1. Install the Homebrew CLI above and Python 3 (the publication check used Homebrew Python on macOS). Have all weights on fast local storage, or allow time and space for the initial download.
2. From the repo root run `caffeinate -i bash run_all_benchmarks.sh`. This is an **explicit benchmark action**. It prepares and fully verifies each pinned text-only selection, serves it offline on loopback, waits for readiness, checks the model ID, runs the fixture, then stops that server. The runner refuses a busy port; use `PORT=8001 caffeinate -i bash run_all_benchmarks.sh` to select a free one. Use the same ordinary IDE/browser load and power conditions across runs. A concurrent model server will change the memory budget.
3. The runner checks each local assembly against `weights.json` after `verify --full` and refuses inherited reasoning overrides. New scorecards and logs go in a **new** `runs/<timestamp>.<suffix>/` directory. `python3 summary.py runs/<directory>` prints the comparison. `runs/` is ignored by Git. Copy a reviewed run into a new dated result directory to preserve it; never overwrite this baseline.

**Rerun provenance.** The original script overestimated usable prompt length on the first attempt and got HTTP 400. The recorded run used the corrected divisor of 62. It took about 20 minutes after downloads; the original runner’s final inline Python table failed **after** all four JSON files were written. The published runner uses a separate summary program, portable paths and process-specific shutdown. The published harness keeps the original prompts, capacities, fixtures, scoring checks and sampling; it runs generated submissions in a separate, time-limited macOS sandbox instead of executing them in the benchmark driver. Historical verifier results were not regenerated. This is a grading convenience for synthetic local output, not an adversarial code-evaluation platform. Outputs are sampled, no seed was fixed, and automatic decode verification may vary across runs.

Original file SHA-256 for identifying local source copies:

```
c436203c2b206a0d4ca2b74a268a9da631e7f8e95cf3e21c768224da7be00872  m5pro_arena.py
e6aad155d36c2221c3244f1ee393caa19c1225348af0aee7b1092a073ca34185  run_all_benchmarks.sh
```
