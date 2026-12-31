# The correction that went missing

30 December 2026 · [Try the decision](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/review-loop.html#correction) · [Review method](../../research/review-loop.md)

**Decision.** Keep the Mac’s configuration. The [Inferrax report](https://github.com/erfanzar/inferrax/issues/44) gives a reason to test a particular failure if it appears in Splash. It cannot establish a Splash defect.

## What changed in the source?

An [early report](https://github.com/erfanzar/inferrax/issues/44#issuecomment-8181121042) described different answers after reusing work from memory. In the [reporter’s update](https://github.com/erfanzar/inferrax/issues/44#issuecomment-8192865902) after [a44f43d](https://github.com/erfanzar/inferrax/commit/a44f43da0a2c197ddbda3e8ff3c991eb05cd4693), nine repeats matched the cold answer in each tested condition. The reporter considered that problem fixed. Restoring from disk could still change the answer, including with speculative decoding disabled.

## What reached local Qwen?

Two fresh Pi sessions received the same unranked 23 public links and could choose any lead. Both picked this issue. Neither saw the other answer.

| Reading | What the model saw | Where the answer went wrong | Elapsed |
| --- | --- | --- | ---: |
| High | The latest results via GitHub’s API | Extended the finding too far beyond the tested system | 366.8 s |
| xHigh | An earlier discrepancy, despite fetching the full page | Described the issue as ongoing and credited the wrong change | 333.9 s |

The second reading extracted 1,111 lines. Qwen selected lines 900–1,111, removed empty lines and limited the result to the first 100. The output stopped at line 999. The update appeared at lines 1,030–1,031 and 1,075 in that extraction. A successful download alone tells us little about which evidence shaped the answer.

## Limits

24 GB M5 Pro, Qwen4-35B-A3B ISTA IQ3_XXS, Splash 1.9.3, BF16 activations, DFlash2, INT8 KV, 128K text, 11G Metal budget. Pi 1.12.0 used its native tools, default sampling, fresh workspaces and a 15-minute client limit. The server confirmed each requested effort level. Elapsed time includes startup and shutdown. These were separate direct investigations; an earlier reading through a different interface failed to finish and contributed no verdict.

The first reading made 28 tool calls and the second made 13. Web responses differed. The coordinator had seen the first answer. One run per setting cannot establish an effort advantage, a gain from web access or a saving in human time.
