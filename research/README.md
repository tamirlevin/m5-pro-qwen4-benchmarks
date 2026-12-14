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

## Ideas to keep in view

* **Teaching:** extend the [offline guide](../docs/how-it-works.html) with a proposed chapter 08: the same interface shown as a human sees it, as structured browser controls, and as pixels. Pair a functional error with a visual defect to show what each view misses.
* **Professional evaluation, rolling 12 months:** begin with synthetic documents. A later, separately authorised private track would test version-heavy retrieval on a frozen, non-synced copy, then reconstruct a project with the final report withheld, examine Microsoft 365 integration and governance with the responsible security team, and assess the business case. Keep that material outside this public repo. No access is implied by the plan.
* **Method:** find existing implementations, reproduce them, adapt and combine, then build only what is missing. Prefer serial trials on one loaded model. Revisit larger hardware only when measured constraints justify it.

For future entries, preserve the question and why the answer changed, even when no code was written. The [queue](../EXPERIMENTS.md#current-queue) owns priorities; dated results own measurements.
