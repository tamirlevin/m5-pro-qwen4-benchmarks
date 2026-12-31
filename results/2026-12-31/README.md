# What did the passing examples prove?

31 December 2026 · [Review the decision](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/review-loop.html#documents) · [Lab history](../../HISTORY.md)

**Decision.** Check a complete output before accepting a repair. The numbers below come from another researcher’s Mac. The Lab’s local task was to investigate the evidence.

## External evidence

On a 24 GB M5 running Splash 1.7.8 and Pi 1.8, a researcher asked Qwen4 to build a Python converter from CommonMark to HTML. Both runs with a syntax checker reached the 40-minute limit. The [log](https://github.com/momoha29294324/qwen4-local-bench/blob/1e67aa1448186112b4d712ef557619b5a3dffe4b/results/night-2026-12-08/night.log#L21-L32) separates short examples from whole documents:

| Run | Modified examples matched | Complete documents matched |
| --- | ---: | ---: |
| N8-PC-1 | 646/652 | 1/60 |
| N8-PC-2 | 530/652 | 0/60 |

A document can miss a match on one detail. These counts do not measure the severity of the differences. The [score file](https://github.com/momoha29294324/qwen4-local-bench/blob/1e67aa1448186112b4d712ef557619b5a3dffe4b/results/night-2026-12-08/cmark-runs.csv) gives means of 61.90 without the extension and 67.85 with it, two runs each at temperature 1.0. No matched self-review condition was included.

## Local reading and independent check

Local Qwen chose this repository from 20 public links. It calculated both means correctly and distinguished a failed grade from the author’s report about what the agent said. It missed the whole-document results and described the researcher’s everyday multi-language checker when explaining the experiment.

The [author’s distinction](https://github.com/momoha29294324/qwen4-local-bench/blob/1e67aa1448186112b4d712ef557619b5a3dffe4b/README.md#L295), [run queue](https://github.com/momoha29294324/qwen4-local-bench/blob/1e67aa1448186112b4d712ef557619b5a3dffe4b/bench/agents/queue-nuit-2026-12-08.txt#L6-L8) and [Python extension](https://github.com/momoha29294324/qwen4-local-bench/blob/1e67aa1448186112b4d712ef557619b5a3dffe4b/bench/agents/templates/pi18pc/.pi/agent/extensions/verif-python.ts) settle the question. The measured runs checked Python syntax with `ast.parse`. They cannot establish a benefit from installing the broader checker. The [later Swift runs](https://github.com/momoha29294324/qwen4-local-bench/tree/1e67aa1448186112b4d712ef557619b5a3dffe4b/results/swift-2026-12-12) changed several conditions.

**Lab conditions:** one fresh Pi 1.12.0 session on a 24 GB M5 Pro, local Qwen4-35B-A3B ISTA IQ3_XXS, Splash 1.9.3, BF16 activations, INT8 KV, 128K text, High. The public workspace was isolated from private work. Pi could retrieve public sources. Qwen had no other verdict. Elapsed time was 192 seconds including startup, with eight model requests and 21 shell calls. Human checking time was unmeasured.
