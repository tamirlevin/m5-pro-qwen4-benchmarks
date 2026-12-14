# Resume the local AI research

**Working question:** How much useful, independently verifiable work can a 24 GiB M5 Pro complete offline while it is also someone's everyday computer? Optimise for correct deliverables, human correction time, confidentiality and sustained responsiveness. Faster tokens and bigger machines are means, not success criteria.

## Paste into a new chat

> Continue https://github.com/tamirlevin/m5-pro-qwen4-benchmarks from the latest available `main`. Read `AGENTS.md`, `research/README.md`, the README and the current queue in `EXPERIMENTS.md`. Check the checkout against the remote if permitted and inspect the relevant dated evidence. Tell me what we know, what remains uncertain and the smallest next experiment. Do not assume a server is running or that an experiment, installation, external review or access to private material is authorised. Preserve new questions, decisions and updated plans in the repo before finishing.

**First practical question:** Can the agent catch and correct a material discrepancy across an editable deck and dashboard after the original evidence has left the context? [The paired-chart and checkpoint controls passed separately](../results/2026-12-14/README.md). Combine them on a new fictional brief, measure human repairs, and retain a no-skill control.

## How the questions evolved

These are edited exchanges, not verbatim transcripts. Dates refer to the research being discussed. Follow the linked records for methods and limitations.

| Date | Question or observation | Answer, decision and remaining question |
|---|---|---|
| Dec 11, 2026 | Should the fastest quant win? | [Four-quant baseline](../README.md#four-quant-benchmark--december-11): the faster long-input alternative missed a coding fixture. Keep IQ3_XXS with DFlash2. Fix the weak recall and UTF-8 tests under a new protocol. |
| Dec 12 | Can the local model extend real software? | [Ledger field report](../results/2026-12-12/README.md): 41 assistant replies and two compactions. Delivery is useful evidence, not proof of correctness. Preserve an independent review step. |
| Dec 13 | Can we fit more useful knowledge without buying memory? | [Bridge](../EXPERIMENTS.md#follow-up-records-without-links) helped on synthetic records. Expanded SQLite BM25 beat it on [public retrieval](../EXPERIMENTS.md#public-retrieval-check--hotpotqa--december-13). Broaden a search before concluding that evidence is absent. |
| Dec 13 | Is a structured review with exact quotes trustworthy? | [Delivery vs correctness](../EXPERIMENTS.md#harness-comparison-delivery-versus-correctness): accurate quotations can support wrong conclusions. Grade schema, provenance and reproduced behaviour separately. |
| Dec 13 | Give Qwen an established app. Why did it simulate a browser when it had one? | [AI Signal](../results/2026-12-13/README.md#ai-signal): repeatable tests and a one-off browser check serve different purposes. The agent found a second defect. Explicitly requesting browser verification changed tool use. |
| Dec 13 | Does text-only mean vision cannot fit? | [Vision trial](../results/2026-12-13/README.md#vision-on-24-gib): text-only was a configuration choice. Six short probes passed at a 12G Metal cap. Long visual context and everyday performance remain open. |
| Dec 13 | Clean HTML and slides still need eyes. Can we reduce manual rework? | [Visual QA](../EXPERIMENTS.md#visual-production-and-quality-assurance): compare text, automated checks, pixels and both. Require editable PowerPoint objects, accurate figures and actual rendering. |
| Dec 13–14 | Is DSH a better harness, or are we overlooking OpenCode features? | [Harness research](harness.md): first reuse existing skills, tools and references. Compare clients on the same server. Investigate native Mac interaction separately. |
| Dec 14 | Could lowering effort actually slow the agent down? | [AlphaSignal reading](qwen4-reading.md): the upstream authors warn that retries can erase per-turn savings. Measure time to a verified outcome, including failed attempts. |
| Dec 14 | We have abundant, disposable inference. Must it also be fast? | **Quality and sustained intelligence first.** The owner prefers OpenCode and the 80/20 rule. Spend extra turns where they protect evidence or reduce rework. [Paired trials](../results/2026-12-14/README.md) found no quality difference on a small task. Test realistic handoffs and error recovery before chasing speed, changing clients or building a harness. |
| Dec 14 | Would the [Fable 5 coding fine-tune](#fable-5-coding-fine-tune--14-december-2026) fit, and how much of the distillation claim can we verify? | The cited dataset matches its upstream snapshot. The actual training subset and any improvement over ordinary Qwen4 remain unverified. Watch for matched coding results before spending time on another runtime. |
| Dec 14 | Should every harness support PowerPoint? When would a different output serve people better? | [Reuse existing slide tools](#portable-presentation-production--14-december-2026). Keep evidence and decisions independent of the delivery format. Compare a deck and an interactive briefing on the work readers can actually do. |
| Dec 14 | Does dividing work into small tasks lose the bigger picture? | [Test orientation before production](#orientation-before-production--14-december-2026). Distinguish information lost to summaries from knowledge that never appeared in the sources. |

## Orientation before production · 14 December 2026

**Proposed synthetic comparison.** Give the same model the same decision brief, outline and source material. Compare an evidence digest with a whole-folder read. Keep the output to an executive opening, the ordered slide headlines and three questions that would change the advice. Blind-grade the decision, causal reasoning, contrary evidence, omissions and the reader's ability to retell the argument before evaluating slide design.

Next, replay the same material chronologically. Start with scope and obligations. After each event, record what changed, what was rejected and why, what remains open and what to ask next. Have a fresh session resume using a short `AGENTS.md` pointing to the current argument, decision history and source index. Test added human judgement separately: a decision supplied only in this arm is new evidence, not better recall.

Use the outline as an explicit coverage map. Learn editorial patterns from a separate sanitised example without importing its facts. Keep the same-case reference answer sealed until every blind arm is frozen. A version revised after seeing the answer is a coaching exercise.

## Portable presentation production · 14 December 2026

**Reuse before building.** [Anthropic's PPTX skill](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx) includes template editing, native object helpers and validation. [OpenAI's earlier Slides skill](https://github.com/openai/skills/tree/7b54889398822db28c72aeec8e95be7c20418d1a/skills/.curated/slides) includes layout helpers, font checks, rendering and overflow tests. Both revisions carry Apache-2.0 licences and use PptxGenJS for new decks. OpenAI [removed the earlier skill from the catalogue](https://github.com/openai/skills/commit/fdf90d652aea00d3fa57803a348744b1d7670fcb); assess its dependencies and maintenance before adopting code. These are public candidates, not a demonstration that local use matches the hosted [Claude](https://claude.com/docs/office-agents/powerpoint) or [ChatGPT](https://help.openai.com/en/articles/20001242-chatgpt-for-powerpoint) add-ins.

**Design for the decision.** A transcript can replace some note-taking without replacing interview judgement. Likewise, an approved finding, its basis, contrary evidence, uncertainty and decision implications can support several outputs. Use editable PowerPoint for handover and group decisions; offline HTML for exploration and scenarios. Keep identifiable sources separate. A collapsed panel or hidden JavaScript field is still distributed data. Build each output from only what its audience may receive.

**Next test, synthetic only:** compare the existing baseline and reused tooling on one template with native charts and a late factual correction. Give readers a decision, a challenge to the evidence and a handover edit. Compare answer quality, time to verify, edit effort and stale or unauthorised information in both formats. A private deployment also needs demonstrable access separation, retention controls and inspection of exported files, caches and logs.

## Fable 5 coding fine-tune · 14 December 2026

**Watch, no inference trial.** The [community release](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF/tree/086f9554c0347f076535fa8579e2a18320eef5c2) describes a rank-32 LoRA on Qwen4-35B-A3B, one epoch, 400 selected trajectories, 4,096-token training sequences and 50 optimiser steps. The adapter header reports `pilot_lora_v1`, rank and alpha 32. This supports the existence of an adapter, not its training history. Falling training loss cannot establish better debugging. The [independent evaluation](https://huggingface.co/spaces/jollyanthem65/qwen4-fable-coding-eval) was still awaiting compute.

**Provenance check.** Compare `siblings` from the Hugging Face API `/api/datasets/{owner}/fable-5-coding-and-debugging-traces/revision/{sha}?blobs=true` by filename, using `lfs.sha256` where present and `blobId` otherwise. All 260 entries in the [cited copy](https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces/tree/dd283de3f8b7ab5ecb2f4a26a22717f162d71557) matched [the original publisher's 31 July snapshot](https://huggingface.co/datasets/greghavens/fable-5-coding-and-debugging-traces/tree/c63e82adec30798edcbd6e1dcb0014d2b15de236), including `traces.jsonl`. Its manifest lists 2,380 trajectories and 12,490 cumulative rows. This verifies the mirror against Hub metadata, not the generating service, the selection of 400 examples or the merge.

**Fit estimate.** IQ2_XS (14.68 GB) or Q3_K_M (17.41 GB) plus a separately accessed PLE table might run with a short context on 24 GiB. File sizes are not working sets. The Q3_K_M GGUF header lacks `split.count` and `split.tensors.count`; [Splash 1.8.0](https://github.com/incoai/splash/blob/1.8.0/docs/models.md) expects those for split GGUFs. Its loop adapter is not a generic LoRA loader. The installed llama.cpp exposes `--ple`. That is a plausible test path, not confirmed compatibility. If warranted, first compare matched base and tuned builds with identical quantisation, table, runtime and unseen repository repairs. Then compare the usable setup with [our IQ3_XXS baseline](../README.md#four-quant-benchmark--december-11) on regressions, tool errors, retries, correction time and memory pressure.

## Ideas to keep in view

* **Teaching:** extend the [offline guide](../docs/how-it-works.html) with a proposed chapter 08: the same interface shown as a human sees it, as structured browser controls, and as pixels. Pair a functional error with a visual defect to show what each view misses.
* **Professional evaluation, rolling 12 months:** begin with synthetic documents. A later, separately authorised private track would test version-heavy retrieval on a frozen, non-synced copy, then reconstruct a project with the final report withheld, examine Microsoft 365 integration and governance with the responsible security team, and assess the business case. Keep that material outside this public repo. No access is implied by the plan.
* **Method:** find existing implementations, reproduce them, adapt and combine, then build only what is missing. Prefer serial trials on one loaded model. Revisit larger hardware only when measured constraints justify it.

For future entries, preserve the question and why the answer changed, even when no code was written. The [queue](../EXPERIMENTS.md#current-queue) owns priorities; dated results own measurements.
