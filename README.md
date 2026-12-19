# Local AI on a 24 GB Mac: what can it actually do?

**[Explore the seven layers of my AI workstation →](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html)**

I ran Qwen4-35B-A3B on an M5 Pro with 24 GB of unified memory. The model files alone occupy **56.50 GB on disk**. Getting them to run was the first question. The more interesting one was whether I could trust the work.

[![Open the interactive workstation guide. Seven layers connect OpenCode, tools, project knowledge, Splash, Qwen4, memory and the M5 Pro.](docs/workstation-preview.webp)](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html)

[Follow one request](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html#flow) · [See what fits in memory](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html#memory) · [Try the evidence challenge](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html#evidence)

The guide runs in your browser using recorded examples. No model download required. For offline use, [download the HTML file](docs/how-it-works.html) using **Download raw file**.

## Where I’d trust it, and where I’d check

**Fixing a bug.** In a web application, **Build** sent the same request as **Republish**. The text-only agent caught the problem with a new test and fixed one line. All 150 tests passed. An independent Chrome check against a simulated service confirmed that the two buttons now sent different requests. [See the repair →](results/2026-12-13/#ai-signal)

**Interpreting documents.** Asked about a harbour survey, the model cited a ferry-licence schedule. The region matched; the service didn’t. In a separate follow-up, all eight answers cited the right replacement documents, yet three were four days short. [See how a convincing answer went wrong →](results/2026-12-15/#evidence-diagnostic)

My working rule: **give the agent a way to check its work.** For code, exercise the behaviour. For advice, verify which source governs the decision and reconstruct the calculation. I’m still evaluating how much professional work can be used without rewriting.

## What I run

OpenCode with **Qwen4 IQ3_XXS on Splash 1.8.0**, text-only, one request at a time, 128K context. Splash keeps frequently needed data in unified memory and reads other parts from SSD. The fastest of four builds at the longest benchmark prompt failed a coding test. The one I kept passed both and generated **136.2 tokens/s** after reading 98,211 input tokens.

<a name="operate-the-model"></a>
<a name="local-paths-defaults-on-the-recorded-machine"></a>
<a name="repeat-the-comparison"></a>

**[Run it on your Mac](BENCHMARK.md#operate-the-model)** · [Storage and cache locations](BENCHMARK.md#local-paths-defaults-on-the-recorded-machine) · [Repeat the benchmark](BENCHMARK.md#repeat-the-comparison)

<a name="what-changed-on-december-13"></a>
<a name="four-quant-benchmark--december-11"></a>
<a name="why-these-candidates"></a>
<a name="evidence-and-test-protocol"></a>

**[Follow the research, day by day](HISTORY.md)** · [Four builds compared](BENCHMARK.md#four-quant-benchmark--december-11) · [Model files](BENCHMARK.md#why-these-candidates) · [Test limitations](BENCHMARK.md#evidence-and-test-protocol)

## How the research shapes the workstation

**[Research Wire →](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/mission.html)** See how my daily research agent checks new claims against earlier experiments and brings back questions worth investigating. [One-page PDF](docs/mission.pdf)

**[Interlinks →](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/interlinks.html#clinical/checkpoint?graph=kind)** A clinical case raised a question about local AI: can a summary keep the estimate but lose “subject to approval”? Trace the connection from the paper to what we actually tested with Qwen.

For offline use, download [Research Wire](docs/mission.html) and [Interlinks](docs/interlinks.html) into the same folder and open `mission.html`.
