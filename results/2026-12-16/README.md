# Post-move QA: both servers ran, one answer failed

16 December 2026 · `7b08b79` · Apple M5 Pro, 24 GiB, macOS 27.2.1, AC power. [Same offline command and fixtures](../2026-12-14/README.md#repeat), OpenCode 2.5.1, Splash 1.8.0, ISTA IQ3_XXS with DFlash2. Unmodified [quality loop](../../quality_loop.py): 12 GiB Metal budget, 128K context, INT8 KV, strict thinking, one lane, default sampling, no fixed seed. The local run used the scheduler's compatibility path.

`memory_pressure -Q` showed 79% free before launch versus 55–56% around the earlier failed starts. Both text and vision completed in **181.4 seconds** total. All 181 roughly one-second samples of `kern.memorystatus_vm_pressure_level` were normal. This supports available headroom as an explanation; the comparison did not isolate any app or establish a threshold. Both servers stopped and the ports were free afterwards.

| Repeated fixture | Strict passes | Input tokens per request, in run order (`/` within one turn) |
|---|---:|---|
| Continuity and forced compaction, high | 3/3 | 3689/4257/4458, 13696/3999, 4649 |
| Chart leader, low | 8/8 | 4376, 4370, 4382, 4382, 3934, 3934, 4656, 4658 |
| Caption without skill, high | 2/2 | 4428, 4428 |
| Caption with skill, high | 1/2 | 4494/5194, 4500/5950 |

**Overall: 14/15, exit 1.** All 12 visual cases received matching image bytes. Both requested skill loads succeeded. On the first skill-assisted caption, the leading JSON object correctly identified Mora, contradicted the proposed ranking and left the target unknown. The final response then added prose, including an unsupported reference to a script. The complete response failed the [JSON-only requirement](../../render_lab.py). Unlike the earlier progress-message issue, this text followed the answer within the final step. Keep strict grading; check the next scheduled repeat before attributing the failure to the skill.
