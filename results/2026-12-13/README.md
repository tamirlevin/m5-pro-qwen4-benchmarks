# Browser use and vision on a 24 GiB Mac

13 December 2026 · Apple M5 Pro, 16 GPU cores, macOS 27.2.1 · Splash 1.8.0 · Qwen4-35B-A3B GSQ-RCO IQ3_XXS with BF16 lookup table and Inco DFlash2. Two different questions: can a model **operate** a browser without seeing pixels, and can it **interpret** images when given a vision encoder?

## AI Signal

The [public application at `d7eb468`](https://github.com/tamirlevin/ai-signal-cloudflare/tree/d7eb468def5c0203bc5d7232700957f08d5c7cdf) had 147 passing tests. The assignment was to investigate an old admin-page regression, add behavioural coverage using existing dependencies and demonstrate failure before the fix. The prompt did not name the commits or mention the second bug. Local files and tests only; no deployment, database changes, commits or pushes to the application.

Qwen traced the missing renderer and two helpers to [the Jev cleanup](https://github.com/tamirlevin/ai-signal-cloudflare/commit/f95ac48) and [their restoration](https://github.com/tamirlevin/ai-signal-cloudflare/commit/cc90f1f). It added three Vitest cases loading the actual frontend module with a small simulated DOM and mocked requests: render the controls, edit and save the profile, distinguish Build from Republish.

**The third test failed on the restored code.** A browser passes the click event as the listener’s first argument. Since [the addition of republishing](https://github.com/tamirlevin/ai-signal-cloudflare/commit/0b02f6d), that argument meant “republish” and the event was truthy. Qwen changed the Build listener from `runRefresh` to `() => runRefresh()` and disclosed the extra application edit. An earlier guard covered Jev handlers only.

| Independent local replay with the new tests | Passed | Observation |
|---|---:|---|
| `f95ac48` | 0/3 | Page displayed `renderAdmin is not defined`; controls absent |
| `d7eb468` (MTS) | 2/3 | Build requested forced republishing |
| `28fdd29` (main) | 1/3 | Same Build problem; the experimental judge panel is also absent by design |
| MTS plus listener fix | 3/3 | Full suite 150/150 in 18 files |

Independent Chrome replay with intercepted requests confirmed both buttons previously posted to `/api/refresh?republish=1`. After the fix, Build posted to `/api/refresh` and Republish retained its query. This tests request routing, not a live deployment or actual use of the daily allowance. That requires successful replacement of an existing edition. The local patch remains a review candidate; the simulated DOM adds maintenance cost and the tests share state.

**Browser follow-up.** When explicitly asked, the same text-only agent loaded the browser skill, served historical, committed and working assets on loopback with mock APIs, and used snapshots, clicks, form input and request inspection. It also captured a screenshot. Saving a JPEG is not evidence of interpreting it. The browser exercise supported the simulated event behaviour; it did not replace the repeatable tests.

### Session measurements

[Sanitised per-response measurements](ai-signal.csv) from the OpenCode session export. Build agent, Splash provider, high effort, [standard text-only server](../../README.md#operate-the-model), 131,072 context. Client sampling defaults were not independently pinned. Two user-to-idle intervals in the same session; an intervening exchange and idle time are excluded. This is a field observation, not two independent trials.

| Assistant records | Repair | Browser follow-up |
|---|---:|---:|
| Elapsed including tools | 639.618 s | 455.697 s |
| Responses / completed tool calls | 30 / 38 | 25 / 27 |
| Fresh / cached input | 64,636 / 1,437,024 | 45,428 / 1,039,680 |
| Largest single input including cache | 68,128 | 79,116 |
| Reasoning / other output | 26,367 / 7,446 | 16,453 / 7,705 |
| Generated / streaming second | 66.0 | 66.3 |
| Compactions | 0 | 1 |

Input sums count repeated prefixes. Streaming rate divides reasoning plus other output by summed first-token-to-stream-end time. One Code Mode call can contain several browser operations. The browser interval also includes a separate local compaction (620 fresh, 69,312 cached, 96 reasoning, 1,264 other output). Including it gives **25,518 generated tokens** for that interval versus 24,158 from assistant responses alone. No raw sessions, credentials or application files are included.

To repeat the task, clone the public repo with history, check out the full MTS revision above in a disposable clone, run `npm ci` and `npm run check` (Node 26.13.1, Vitest 4.1.10 here), then start a fresh local session with the assignment above and no answer key. Replay the resulting tests in temporary copies with each revision’s `public/app.js` and `public/personalization.js`. Use dummy tokens and intercept requests locally. This reproduces the task, not the exact generated patch.

## Vision on 24 GiB

**Six correct answers in six short requests**, mean 3.41 s. [All ten requests and replies](vision.csv) · [Synthetic input generator and grader](../../vision_lab.py). Five 1024 × 704 PNGs and a one-page raster PDF, no HTML or source data in the prompt. Changing only bar heights changed the answer from Birch to Cedar. Moving the orange panel changed overlap from false to true. The model also read `RX-9163` and chose 462 approved units over 735 draft units.

| Fresh server, vision first | Vision | Text only |
|---|---:|---:|
| Linked packet, 378 input tokens | 2.890 s | 2.328 s |
| Full archive, 2,581 input tokens | 3.980 s | 3.719 s |
| Startup expert slots / 10,240 | 3,328 | 3,813 |
| Largest sampled engine peak | 9.76 GiB | 9.30 GiB |
| Normal pressure and nominal thermal samples | 28/28 | 6/6 |
| System swap used, sampled range (MB) | 1,610–1,618 | 1,610–1,610 |

Both text answers were correct on both servers. Greedy, low effort, 1,024 output ceiling, zero cached prompt tokens. Timings cover the completion request. Approximately once per second the local driver recorded `/status` (`memory_actual.peak_bytes`, pressure, thermals) and `sysctl -n vm.swapusage`. The vision run included six more requests. The difference in engine peaks is **not** an isolated projector cost or total process footprint. One ordered pair cannot establish a general slowdown. The 128K setting was accepted; actual visual prompts were 745–755 tokens. No long-context vision, complex slides or OpenCode attachment path tested.

### Repeat the short trial

Use one server at a time. The [BF16 projector](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/5ad37d0645bfce69cab202c1077fad1243e25bed) was 902,822,048 bytes, SHA-256 `93d26db1c905ea7fe0635cd85ff7622c477b94dc5d6fbe3f9926a14ad123d69a`. Full verification passed; target shards and draft matched the [original digests](../2026-12-11/weights.json). Prepare weights and cache Python dependencies before offline use. On a first connected start omit `--offline`.

```sh
splash serve --offline --host 127.0.0.1 --port 8001 \
  --model ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF:IQ3_XXS \
  --revision 5ad37d0645bfce69cab202c1077fad1243e25bed \
  --draft-model incoai/Qwen4-35B-A3B-DFlash2 \
  --draft-revision c5a9152602aa9af9165e518f1df3aa09688217fe \
  --strict-thinking --kv-format int8 --max-context 128K \
  --max-concurrent-requests 1 --max-memory 12G --max-image-pixels 1048576
```

In a second terminal at the benchmark repo root, after `/v1/models` advertises image and PDF input:

```sh
mkdir -p runs
python3 context_lab.py --port 8001 --sizes 64 --seed 17 --modes packet full --out runs/vision-linked.jsonl
uv run --no-project --python 3.13 --with pillow==13.0.0 python vision_lab.py --port 8001 --out runs/vision.jsonl
```

Use `uv run --offline` with cached dependencies. The recorded font was macOS Arial Bold. Stop the trial server, replace `--max-image-pixels 1048576` with `--language-only` and repeat only the linked command with a new output path. The recorded control used the existing unpinned selection with matching weights. The interactive probe checks pressure before each request; monitor separately during inference. [Next: test whether looking at rendered work improves it.](../../EXPERIMENTS.md#visual-production-and-quality-assurance)
