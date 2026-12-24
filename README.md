[![The 24 GB Lab — Running Qwen4 35B on an M5 Pro. 56.5 GB on disk. 24 GB of RAM.](docs/24gb-lab.png)](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/)

# The 24 GB Lab · Local AI on Apple silicon

[![Open source: MIT](docs/mit.svg)](LICENSE) &nbsp; **[Explore the Lab](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/)** · [Compare builds](BENCHMARK.md#four-quant-benchmark--december-11) · [Run it on your Mac](BENCHMARK.md#operate-the-model)

**How much work can I trust to the Mac I already own?** My local AI agent found a bug in a web app with 147 passing tests. The same model also told me how long to keep harbour survey records by looking up the rules for ferry licences.

That gap is what I’m exploring here. I keep the memory budget at **24 GB** and ask what each model can finish, where it goes wrong and how much checking it leaves me.

## Two buttons, one wrong request

Clicking **Build** sent exactly the same request as **Republish**. A click event was landing in an argument that meant “republish”. Qwen wrote a test that caught the mix-up and changed one line. All 150 tests passed, including three new ones.

I could check the fix myself. With a simulated service behind the app, Chrome showed two identical requests before the patch and two distinct requests afterwards. [Inspect the repair →](results/2026-12-13/#ai-signal)

## The answer that sounded right

In a fictional records archive, the schedule I needed was missing. Qwen still gave a precise answer: **97 days**. Its source covered the right region but the wrong service. The useful answer would have been to tell me what was missing.

I could replay the clicks in a browser. Here I had to open the rule and check who it covered. [Follow the evidence →](results/2026-12-15/#evidence-diagnostic)

## Who checks the second opinion?

I was checking whether the research agent on my M1 had followed its brief when I stopped to ask: **What happened in the last 24 hours that could change how I work?** A separate search turned up Neutrino-2. It hadn’t appeared in the morning report.

Neutrino’s peak server footprint was about 38% smaller than Qwen’s on the same Mac. I tried it as a second reader. It agreed with a mistake in Qwen’s advice that a fresh Qwen review caught.

Then I tried another archive question. This time Neutrino got the answer exactly right: **85 days**. The document it cited was real. It belonged to a different project.

I kept Qwen. I also changed the question I ask when two models agree: *What could I check without asking either of them?*

**[Read the Qwen4 and Neutrino-2 comparison →](results/2026-12-24/README.md)** · [Trace the decision in Interlinks](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/interlinks.html#brief/review?graph=kind)

## How 56.5 GB runs on a 24 GB Mac

The two Qwen4-35B-A3B files I use are a 15.54 GB model backbone and a 40.96 GB lookup table. Splash reads the table from SSD as needed. In my run it kept a **595 MiB cache** for those lookups. The separate DFlash2 draft adds 0.79 GB on disk.

I originally chose Qwen’s **ISTA IQ3_XXS** build after trying four versions on the same M5 Pro. The fastest after 98,211 input tokens failed the frame decoder test. ISTA passed both coding tests and generated **136.2 tokens/s** at that depth. That was one run per build. I use it with OpenCode and Splash 1.8.0, text only, with a 128K context and one request at a time.

[![Open the interactive workstation guide. Seven layers connect OpenCode, tools, project knowledge, Splash, Qwen4, memory and the M5 Pro.](docs/workstation-preview.webp)](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html)

[Follow one request](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html#flow) · [See what fits in memory](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html#memory) · [Try the evidence challenge](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html#evidence)

The guide runs in your browser using recorded examples. No model download required. For offline use, [download the HTML file](docs/how-it-works.html) using **Download raw file**.

<a name="operate-the-model"></a>
<a name="local-paths-defaults-on-the-recorded-machine"></a>
<a name="repeat-the-comparison"></a>

<a name="what-changed-on-december-13"></a>
<a name="four-quant-benchmark--december-11"></a>
<a name="why-these-candidates"></a>
<a name="evidence-and-test-protocol"></a>

**[Reproduce the benchmark](BENCHMARK.md#repeat-the-comparison)** · [Model files](BENCHMARK.md#why-these-candidates) · [Storage and cache](BENCHMARK.md#local-paths-defaults-on-the-recorded-machine) · [Test limitations](BENCHMARK.md#evidence-and-test-protocol) · [Research notes](HISTORY.md)

## How the research shapes the workstation

**[Research Wire →](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/mission.html)** See how my daily research agent checks new claims against earlier experiments and brings back questions worth investigating. [One-page PDF](docs/mission.pdf)

**[Interlinks →](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/interlinks.html#clinical/checkpoint?graph=kind)** A clinical case raised a question about local AI: can a summary keep the estimate but lose “subject to approval”? Trace the connection from the paper to what we actually tested with Qwen.

For offline use, download [Research Wire](docs/mission.html) and [Interlinks](docs/interlinks.html) into the same folder and open `mission.html`.

## Free to use and adapt

The Lab’s original code and documentation are open source under the [MIT licence](LICENSE). You can use, modify and share them, including commercially, with the copyright and licence notice included. Third-party models, runtimes and datasets have their own terms.
