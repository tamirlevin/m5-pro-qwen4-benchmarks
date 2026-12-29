[![The 24 GB Lab — A 56 GB AI on a 24 GB laptop. Getting it to run was the first problem.](docs/24gb-lab.png)](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/)

**[Read the full story →](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/)**

# The 24 GB Lab · Local AI on Apple silicon

I wanted to ask an AI about private documents without sending them off my laptop. My Mac has an M5 Pro chip and 24 GB of memory. Qwen4, the AI I chose, takes up 56.5 GB. Could it run at all?

It could, because [most of it stays on disk](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/#story). So I put it to work on the app I use to publish a daily news digest. All 147 tests were passing. Qwen wrote three more, and one failed: [the Build button was sending the same instruction as Republish](results/2026-12-13/README.md#ai-signal). It fixed that by changing one line.

I could check the fix by replaying the clicks. How would I check advice about which files I could safely delete? I made up two archives and asked Qwen how long to keep the survey records. [Both answers came with a deadline and a source.](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/#results) Only one source backed up the answer.

When I started, the limit was memory. Now it's how much I can check. I tried asking a second AI to review Qwen's advice on a made-up contract. [Both suggested asking the supplier to hold its price.](results/2026-12-24/README.md) Even if the supplier had agreed, I'd still have been $800 over budget.

That's the question I'm left with: how much time does AI save me once I count the time I spend checking its work?

## What I run on the Mac

I run **Qwen4-35B-A3B (ISTA IQ3_XXS)** with OpenCode and Splash 1.9.3 on a 24 GB M5 Pro. I use BF16 activations, INT8 KV, text only, a 128K context and one request at a time. Splash reads a large lookup table from the SSD as needed. That’s how the two main model files can occupy 56.5 GB on disk and still run on this Mac.

[Run it on your Mac](BENCHMARK.md#operate-the-model) · [Compare four Qwen builds](BENCHMARK.md#four-quant-benchmark--december-11) · [Qwen4 and Neutrino-2 results](results/2026-12-24/method.md)

The [interactive workstation guide](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html) uses recorded examples. You can explore the memory settings and inspect the harbour survey evidence in your browser without downloading a model. For offline use, [download the HTML file](docs/how-it-works.html) using **Download raw file**.

<a name="operate-the-model"></a>
<a name="local-paths-defaults-on-the-recorded-machine"></a>
<a name="repeat-the-comparison"></a>

<a name="what-changed-on-december-13"></a>
<a name="four-quant-benchmark--december-11"></a>
<a name="why-these-candidates"></a>
<a name="evidence-and-test-protocol"></a>

## How I choose what to test next

[Follow a claim through the interactive review](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/review-loop.html) · [Inspect the evidence and limits](research/review-loop.md)

| Who | What happens | What can go wrong |
|---|---|---|
| M1 · Claude Opus | Searches public sources every four hours, then compares its findings with my leads. Sends one private morning briefing. | The search can miss a relevant source. |
| M5 Pro · GPT-6.3 Astra | Searches independently before reading the conclusions. Checks an important claim and an omission. | Different models can rely on the same weak source. |
| M5 Pro · local Qwen | Reads selected public excerpts offline, answers, then sees the competing view. | It can challenge the reasoning but cannot retrieve missing evidence. |
| Me | Check what would change the decision, choose what to test and send better questions back. | More reviews can take more time than they save. |

We’ve tested the handoff through local Qwen. The M5 waits for the briefing, and Qwen needs a completed review. A busy Mac or an unsuitable case can mean no local verdict. [See the two Macs at work](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/research-layers.html).

[Research Wire](https://github.com/tamirlevin/research-wire) is now the Lab’s second open-source project. Try a fictional morning on one computer, without an account. Follow a result from the first claim to a correction and a second opinion. Then [see which mistake got through in a separate test](https://github.com/tamirlevin/research-wire/blob/main/EVALUATION.md).

[Explore what the M1 reads](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/research-layers.html#sources) · [Research Wire](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/mission.html) · [Trace decisions in Interlinks](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/interlinks.html#brief/review?graph=kind)

## Free to use and adapt

The Lab’s original code and documentation are open source under the [MIT licence](LICENSE). You can use, modify and share them, including commercially, with the copyright and licence notice included. Third-party models, runtimes and datasets have their own terms.
