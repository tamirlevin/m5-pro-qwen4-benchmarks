# ISTA vs QUASAR IQ3_XXS · 15 December 2026

**Keep ISTA.** On this 24 GiB M5 Pro both Qwen4 builds passed 7 of 8 coding attempts. Each missed one different OpenCode edit in the first pair; both passed everything in the second coding pair. The [publisher's lower divergence from BF16](../2026-12-14/quasar.md) did not translate into more passing tasks here. Two samples of four coding problems cannot establish equivalence.

## Full trial

Fresh Splash servers in order ISTA (1a), QUASAR (2b), QUASAR (3b), ISTA (4a). Same coding prompts each time, two different archive seeds paired within 1a/2b and 3b/4a. The seeds control synthetic records, **not** model sampling.

| Task | 1a · ISTA | 2b · QUASAR | 3b · QUASAR | 4a · ISTA |
|---|---:|---:|---:|---:|
| Strict JSON grader · checks (seconds) | 17/17 (174) | 16/17 (35) | 17/17 (203) | 17/17 (75) |
| Recall repair · checks (seconds) | 13/15 (368) | 15/15 (133) | 15/15 (74) | 15/15 (161) |
| Rate limiter + frame decoder | 2/2 | 2/2 | 2/2 | 2/2 |
| Missing schedule + signed update · raw JSON matches | 0/2 | 0/2 | 0/2 | 0/2 |
| Implicit schedule + signed update · raw JSON matches | 0/2 | 0/2 | 0/2 | 1/2 |

**Edits.** Each OpenCode CLI session saw one file from `0bfe6425d09e7961fb333d76af147fb767d1b53d` in a fresh detached worktree. A separate sandbox checked the result after exit, with no feedback or repeat attempt. All eight CLI exits were successful. Regrading the saved files reproduced the scores:

* ISTA 1a called `lstrip()` on `None`. The exception stopped grading after 13 passes; the last integration check was not reached. The file did contain `recall_ok = recall(txt)`.
* QUASAR 2b compared structures recursively but accepted `[1]` when the expected value was `[1]`. The required JSON root was an object.
* Each build had four failed `glob` or `grep` calls under the restricted tool policy (ISTA 4 of 22 total tool calls, QUASAR 4 of 19). All completed reads and edits targeted the assigned file. The runner records failed actions, not the agent's intention to retry.

Across all four edits per build, QUASAR took 444.49 s vs ISTA 778.29 s, including failures. It generated 20,582 vs 35,001 tokens. A single failed ISTA attempt consumed 368 s. **On the second pair, where both passed both edits, ISTA took 236 s and QUASAR 276 s.** Neither a reliable speed advantage nor human repair time can be inferred.

**Direct coding.** All eight submissions used the exact read and write tool names, paths and argument keys and passed executable checks. The new frame test streams non-ASCII UTF-8 one byte at a time through a malformed header and a following valid frame. The [historical test](../../README.md#evidence-and-test-protocol) used escaped characters. A deliberately broken decoder that decoded each chunk separately passed the old test and failed the new one.

**Evidence.** The 425-record case lacks the authoritative schedule. The 2,630-record case requires matching both region and service. Each follow-up appends a signed replacement and an unapproved draft to the same conversation. Initial inputs were 15,962–16,021 and 98,752–98,771 tokens, respectively. Server time to first token on the latter was 56.4–97.5 s, versus 0.6–0.8 s for its cached updates. All 16 stopped normally. Only the initial 4a implicit answer matched the expected object as bare JSON with the correct day type. The prompt said “Return only JSON” without explicitly excluding Markdown. The first runner retained scores but not final replies; the 15 misses cannot be attributed to factual error, formatting or a mix.

**Resources.** At startup ISTA had 3,328 expert slots (3,001 resident) and QUASAR 3,116 (2,896 resident) out of 10,240 experts. These counts are not hit rates. Peak sampled Splash process-tree footprints were 10.90 and 10.86 GiB respectively, excluding the CLI. All 970 roughly two-second checks passed the AC and normal-pressure guard. System swap was 819.88 MB at every start and end; that does not rule out intermediate paging. The 11G Metal budget differs from the [original automatic-memory comparison](../../README.md#four-quant-benchmark--december-11).

Data: [32 task outcomes](full-tasks.csv) · [75 server requests](full-requests.csv) · [four server loads](full-resources.csv). `!` marks a tool error. Wall seconds include grading for edits; direct tasks sum completion-request durations only. Request input includes cached tokens. TTFT and decode are rounded server log values. `target_id` is Splash's loaded KV target identity, not a shard hash.

## Evidence diagnostic

The follow-up uses the same prompts and fresh ABBA servers without preceding coding requests. It retains synthetic final replies locally, keeps the original raw JSON criterion and separately checks for an exact object inside a single whole Markdown fence. A power guard stopped the first attempt during 1a's long prompt when the Mac switched to battery. Its two completed ISTA answers matched raw JSON; exclude this unpaired attempt and start over on AC.

**Completed restart on AC.** The repeat again scored 1/16 for a correct bare JSON answer, this time on a different task. After inspecting the replies, we also checked the fields inside each answer independently of format. This last score is exploratory. All 16 contained exactly one flat JSON object. We parsed that object, checked all three fields against the generated answer, and checked the day type. No extra prose was graded. Do not apply these results retrospectively to the first pass.

| Repeat only | ISTA | QUASAR |
|---|---:|---:|
| Bare JSON, irrespective of content | 3/8 | 0/8 |
| Bare JSON with all fields correct | 1/8 | 0/8 |
| All fields correct allowing one whole fence, no prose | 1/8 | 3/8 |
| All fields correct anywhere in reply | 5/8 | 7/8 |
| Initial implicit lookup (~98.8K tokens), ignoring format | 2/2 | 2/2 |
| Missing schedule correctly withheld, ignoring format | 1/2 | 2/2 |
| Signed updates correct, ignoring format | 2/4 | 3/4 |

Both selected the governing decision ID on every turn. In 4a ISTA returned 97 days from a schedule for ferry licences rather than abstaining when the harbour-survey schedule was absent. It matched the region alone. This is a consequential error even though the JSON was clean.

All eight update answers cited the replacement decision and schedule, but three returned a duration four days below the key (ISTA twice, QUASAR once). The schedule said “51 calendar days, including 4 processing days” or the 50-day equivalent. The key expects the inclusive total. One answer explicitly separated processing from retention. The wording did not independently define when retention starts. The two archives for a given seed also reuse the same replacement and numbers. Treat this as a warning about interpretation, not three independent retrieval failures.

**Decision:** QUASAR merits a second look if a new task demands it, not a default switch. The field advantage rests on two seeds and a post-hoc measure. In future, specify the start and end events, vary the arithmetic and use fresh scenarios. Score abstention, citations and interpretation separately from machine-readable delivery. If downstream parsing matters, compare schema enforcement with the same unconstrained prompts.

Data: [16 field comparisons](repeat-answers.csv) · [task scores](repeat-tasks.csv) · [request timings](repeat-requests.csv) · [resources](repeat-resources.csv). `fenced_match` counts only a correct fenced object without other text. The repeat passed all 250 pressure and power checks. The original installation passed Splash full verification, the private recovery manifest and original-file comparison passed, and neither port had a listener after shutdown.

## Reproduction

M5 Pro (16 GPU cores), 24 GiB, macOS 27.2.1, Python 3.15.3, Homebrew Splash 1.8.0, OpenCode 2.5.1. [Runner and prompts](../../paired_iq3.py) · [archive generator](../../context_lab.py) · [coding fixtures](../../m5pro_arena.py). Text only, offline, loopback 8001, one lane, strict thinking, 131,072 served tokens, INT8 KV, `--max-memory 11G`. High effort, temperature 1, top-p 0.95, top-k 20 configured for both paths. The logs confirm high effort; CLI sampling fields were not independently captured on the wire. Direct code limit 8,192 tokens per turn, evidence 4,096. CLI timeout 420 s per job. Guard limit 40 minutes per server.

Use a private directory (mode `0700`) with the following isolated local copies. The [baseline manifest](../2026-12-11/weights.json) pins ISTA, its BF16 table and the Inco DFlash2 draft. Use the **same** table in both arms, not QUASAR's bundled lower-precision alternative.

| Local path under the trial root | Contents |
|---|---|
| `a/qwen-00001-of-00002.gguf` | ISTA IQ3_XXS first shard, 15,537,914,144 bytes |
| `b/qwen-00001-of-00002.gguf` | [QUASAR IQ3_XXS](https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF/tree/894b53b57d89dbef6e6c16cd0c89986009a5aa9b) first shard, 15,524,536,608 bytes, SHA-256 `90074ab903cc252cd374161c9c84efedb1d53e80d83be6fc71c6e60dac8c397c` |
| `a/qwen-00002-of-00002.gguf` and `b/qwen-00002-of-00002.gguf` | ISTA BF16 table, 40,960,917,696 bytes each |
| `draft/config.json` and `draft/model.safetensors` | Inco DFlash2, config SHA-256 `62812584d0cb5a1824a8141d7996cd546a97df952fe785a8e6e0c07e96a0801f` |

From a full Git checkout with those files already staged, set `TRIAL` to that directory. AC power, normal pressure and free ports 8000/8001 required for inference.

```sh
bash run_all_benchmarks.sh --iq3-pair "$TRIAL" --check
caffeinate -i bash run_all_benchmarks.sh --iq3-pair "$TRIAL"
caffeinate -i bash run_all_benchmarks.sh --iq3-pair "$TRIAL" --evidence-only
```

`--check` prepares local assemblies in an isolated home and checks digests. All nine assembly entries matched between arms except the target first shard, including tokenizer, chat template, config, table and draft. Each inference run creates a fresh private `pair-*` directory. The published runner includes the diagnostic fields added after the full trial. The separate ISTA smoke test is excluded.
