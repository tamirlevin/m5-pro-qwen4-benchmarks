[![The 24 GB Lab — A 56 GB AI on a 24 GB laptop. Getting it to run was the first problem.](docs/24gb-lab.png)](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/)

# The 24 GB Lab · Local AI on Apple silicon

I wanted to know how much work I could hand to an AI running entirely on the Mac I already owned. I set one limit: whatever I tried had to work within its **24 GB of memory**, alongside the applications I use every day.

Getting a model to run was the first hurdle. Then it found a mistake I hadn’t asked it to look for.

## How an AI found a publishing mistake that 147 tests missed

I use a web app to put together a daily news digest. When I’m preparing an edition, I want to be able to build it without asking the app to replace one that’s already live.

I asked Qwen, the AI running on my laptop, to investigate an old problem with the app’s admin page. While it was there, Qwen wrote a test to see whether the browser sent different instructions when I clicked **Build** and **Republish**.

Both clicks asked the server to republish.

Qwen changed one line. I could [replay both clicks](results/2026-12-13/#ai-signal) against a simulated service and see the requests change. Nothing went live during the test.

## What would it take to trust the same AI with my documents?

I tried giving Qwen a job that involved reading policy. Imagine inheriting a set of harbour survey files and having to decide when you can dispose of them. What would you need to see before you pressed delete?

I built a fictional archive and left out the one rule that would settle the question. Qwen still found a deadline. [I followed its citation, then tried the job with a second AI.](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/#results)

That gave me another way to check Qwen’s work. It had drafted advice on a contract after the cheaper supplier said it couldn’t start on time. [Would a second opinion catch the mistake before I sent the recommendation?](results/2026-12-24/README.md)

## What I run on the Mac

I’ve kept **Qwen4-35B-A3B (ISTA IQ3_XXS)** with OpenCode and Splash 1.8.0 on an M5 Pro. I use text only, a 128K context and one request at a time. Splash reads a large lookup table from the SSD as needed. That’s how the two main model files can occupy 56.5 GB on disk and still run on a 24 GB Mac.

[Run it on your Mac](BENCHMARK.md#operate-the-model) · [Compare four Qwen builds](BENCHMARK.md#four-quant-benchmark--december-11) · [Qwen4 and Neutrino-2 results](results/2026-12-24/method.md)

[![Open the interactive workstation guide. Seven layers connect OpenCode, tools, project knowledge, Splash, Qwen4, memory and the M5 Pro.](docs/workstation-preview.webp)](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html)

The [interactive workstation guide](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/how-it-works.html) uses recorded examples. You can explore the memory settings and inspect the harbour survey evidence in your browser without downloading a model. For offline use, [download the HTML file](docs/how-it-works.html) using **Download raw file**.

<a name="operate-the-model"></a>
<a name="local-paths-defaults-on-the-recorded-machine"></a>
<a name="repeat-the-comparison"></a>

<a name="what-changed-on-december-13"></a>
<a name="four-quant-benchmark--december-11"></a>
<a name="why-these-candidates"></a>
<a name="evidence-and-test-protocol"></a>

## How I choose what to test next

Each morning [Research Wire](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/mission.html) brings me a shortlist of ideas from public research. The Neutrino comparison began when I questioned what that list might be leaving out. [Trace that decision in Interlinks](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/interlinks.html#brief/review?graph=kind) or [browse the earlier experiments](HISTORY.md).

## Free to use and adapt

The Lab’s original code and documentation are open source under the [MIT licence](LICENSE). You can use, modify and share them, including commercially, with the copyright and licence notice included. Third-party models, runtimes and datasets have their own terms.
