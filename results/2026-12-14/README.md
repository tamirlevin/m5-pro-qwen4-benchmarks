# Does OpenCode keep the evidence?

14 December 2026 · M5 Pro, 24 GiB, macOS 27.2.1. OpenCode CLI v2.5.1, Splash 1.8.0, ISTA IQ3_XXS, BF16 n-gram table, Inco DFlash2. **Keep OpenCode.** The most useful workflow here is to read the authoritative material, inspect rendered output, and check the claims independently. More generation speed would not catch a bad source or an unsupported conclusion.

## How to use this in actual work

1. Put a short, approved brief beside the work: source references, governing revision, non-negotiable constraints and what counts as done. After compaction, recheck high-stakes facts against those sources. The old tool output can disappear even when the summary is good.
2. Open this checkout as the OpenCode location. Ask: **“Load `deliverable-qa`. Review these files against the approved brief. Show the exact slide or viewport, evidence, smallest correction and what you rechecked.”** The [project skill](../../.opencode/skills/deliverable-qa/SKILL.md) was discovered by `GET /api/skill` with the project location and loaded in both requested trials. It is scoped to this repo.
3. Use browser controls and source checks for function and data. For visual inspection, render the actual file and attach the PNG to an image-capable profile. The normal text-only profile cannot take pixels. Keep editable source objects; treat LibreOffice as a proxy for PowerPoint.
4. Prefer a targeted question over a generic design review. Ask **which claims are supported, contradicted or unknown**. If a deterministic check answers the question, use it first. For machine-readable responses, parse the final assistant step, not concatenated progress messages.

## What was tested

[27 turn records](opencode.csv). The CLI ran standalone in temporary homes with a local-only provider policy and a macOS sandbox rule restricting outbound TCP to loopback. A transient loopback relay counted fields and compared stripped reasoning fingerprints in memory; it forwarded the original request bytes. No prompts, reasoning traces or fingerprint values are in the CSV. The relay measured the CLI path, not the Desktop attachment picker.

### 1. Reasoning and retained instructions

The model had to read two files in order, calculate 72 − 13, preserve the project key and signed reference, apply a further confirmed −7 while rejecting a newer draft, then reject a colleague's unsupported figure and return an unknown owner as `null`. Four fresh sessions in high → low → low → high order shared one server. **12/12 exact JSON answers**, including 59 → 52 → 52 in every session. Both sources reached the model. Elapsed totals: 15.43, 12.11, 15.25 and 9.61 seconds. Two repeats per effort on one easy task do not establish a winner.

Across 16 subsequent requests, all 40 prior reasoning occurrences matched earlier streamed output, including repeated prefixes. No explicit `preserve_thinking` field was sent. Splash `/apply-template` retained every occurrence by default and with explicit `true`. With `false` the same tool loop kept its reasoning but later user turns dropped all 28 earlier occurrences. These last two conditions are **template counterfactuals**, not additional inference trials. This is evidence against changing the default just to enable replay.

**Separate checkpoint test:** high effort, 560 rejected proposals inserted in turn two. `buffer: "92%"`, `background: false`, `keep.tokens: 0` deliberately triggered early compaction. The session export recorded one compaction. The 12,190-token request was followed by 3,726 tokens with no original tool results; turn three still returned the right key, reference, 52 and `null`. **3/3 exact**. Retaining the facts is different from retaining the raw history. This is a short stress control, not an hours-long endurance result.

### 2. Can the model see the render?

Two variants used identical labels and styling. Lark led in one and Mora in the other. Chrome rendered both at 390, 1,024 and 1,440 px wide. LibreOffice rendered both native PowerPoint charts to PDF and `pdftoppm` made PNGs. Each fresh session received only `input.png` and the same question. **8/8 byte matches at the Splash boundary and 8/8 correct leaders**, low effort. The content was rendered by Playwright and LibreOffice and passed via `opencode run --file`. This does not verify direct browser-tool screenshot forwarding or long visual contexts.

### 3. Does a skill improve review?

Microsoft [Playwright](https://github.com/microsoft/playwright) and [python-pptx](https://github.com/scanny/python-pptx) were sufficient. We surveyed [OpenAI's Playwright skill](https://github.com/openai/skills/tree/main/skills/.curated/playwright) and Anthropic's [web testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing), [frontend design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) and [PPTX](https://github.com/anthropics/skills/tree/main/skills/pptx) skills. We used our own short project checklist rather than installing a skill collection. PptxGenJS remains an alternative if the production task needs it.

* All six clean browser layouts passed bounds and bar-height checks. All six injected horizontal overflows failed the layout check as intended. Both saved native series matched the fixtures. A disposable headline and chart-value edit survived save/reopen.
* Two high-effort slide reviews without the skill and two with it assessed “Lark completed the most reviews and met the approved target.” All four identified the leader, accepted or contradicted the ranking correctly and withheld judgement on the absent target. The skill was loaded in both requested cases. **No demonstrated quality gain on this small task.**
* The original all-text parser scored **3/4**: one skill run prefixed correct JSON with progress commentary. The CSV preserves that failure. The subsequent runner separates the final step from earlier text and counts actual tool events rather than treating a compaction call as a re-read.

**[Fresh QA repeat](qa-repeat.csv):** 3/3 checkpoint answers, 8/8 image checks and 4/4 caption answers passed. The first turn used two tools; neither follow-up re-read a file. Both requested skill loads succeeded. No progress preamble appeared on this repeat, so the improved score cannot be attributed to parser changes alone. These are repeated fixtures, not 15 new independent tasks.

## Protocol and limitations

The initial automatic-memory text startup produced warning pressure before inference and was stopped. A preliminary CLI parser missed nested text; a test policy using `read` instead of `read:*` blocked file access. Those setup failures were excluded. The scored trials used 12G Metal, 128K context, INT8 KV, strict thinking, one lane, offline loopback and at most 1,048,576 image pixels. Same selections as the [December 13 vision experiment](../2026-12-13/README.md#repeat-the-short-trial). Default client sampling, no fixed seed. Fresh server per phase. All 169 roughly one-second samples reported normal pressure and nominal thermals; largest sampled engine peak 10.20 GiB, not whole-process footprint.

CSV fields separated by `/` within a cell correspond to successive model calls. `-` indicates no template comparison. `images_matched` counts requests with identical image bytes, not distinct images. `exact_all_text` grades all emitted text as one JSON value. Times include standalone CLI overhead and instrumentation. The small controlled charts and artificial checkpoint cannot establish design quality, difficult-task accuracy or general reliability.

## Repeat

Use the installed, verified Splash selections, Chrome, OpenCode, `soffice` and `pdftoppm` on macOS. Recorded renderer: Chrome 159.0.8154.59 and LibreOfficeDev 26.8.0.0.alpha0. Cache Python dependencies before offline use. From the repo root:

```sh
uv run --offline --no-project --python 3.13 --with playwright==1.66.0 --with pillow==13.0.0 --with python-pptx==1.0.2 python quality_loop.py
```

[One regression pass](../../quality_loop.py) generates fresh assets, tests forced compaction, then checks image transport and captions. It requires AC power, normal memory pressure and free ports 8000/8001. It starts only its own temporary Splash processes, one at a time, stops them on elevated system pressure or an eight-minute per-server limit, and leaves local results in ignored `runs/quality-*`. Check `checks.json` and the exit status. A skip or missing report is not a pass.

To reproduce the initial matched text control separately, start the README text server on port 8001 with `--offline --max-memory 12G`. Run `python3 opencode_lab.py --effort high --out runs/high-1.jsonl` then low, low, high with unique paths. Add `--compact` in a separate run. For the visual tests, use the same Python dependencies and run `render_lab.py runs/assets` once, then `render_lab.py runs/assets --out runs/images.jsonl` and `render_lab.py runs/assets --review --out runs/captions.jsonl` on the vision server, restarting between phases. [CLI probe](../../opencode_lab.py) · [Render fixtures](../../render_lab.py)
