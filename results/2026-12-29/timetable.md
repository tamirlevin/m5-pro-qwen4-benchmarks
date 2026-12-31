# Thirteen checks passed. Changing the stop did nothing.

29 December 2026 · [Try the stop change](https://tamirlevin.github.io/m5-pro-qwen4-benchmarks/#timetable) · [Lab history](../../HISTORY.md)

**Decision.** I use Pi for focused local Qwen work. I still check the result through the same controls a passenger uses. Two clients produced a working page here; only Pi also finished normally. One synthetic task gives no general ranking.

## The test that missed the bug

Leave Thursday selected. At Pier Quay the timetable shows 08:15 to Island. Choose Pier Quay East. The correct list is 08:25 to Island and 16:55 to Museum. In one saved page the stop changed but the list still said 08:15.

Qwen working through Oh My Pi with Hashline had reported 13 passing checks. The sandbox blocked its browser helper. The substitute test set values and invoked the display function directly. The saved script ended with:

```js
day.addEventListener('change',show);
show();
```

That renders the first view and handles the day selector. Nothing listens for a change of stop. Switching the day away and back makes the correct trips appear. The Pi version included both listeners:

```js
day.addEventListener('change', show);
stopSelect.addEventListener('change', show);
show();
```

## Independent browser check

After each attempt, we kept the first page left on disk. In Chrome 159 we exercised all seven days and three stops by changing each control separately. A combination had to show the correct ordered times and destinations or the correct empty state at **all seven widths**: 320, 360, 390, 430, 768, 1024 and 1440 CSS pixels.

| Client, in run order | Change day | Change stop | Client exit | Seconds |
| --- | ---: | ---: | --- | ---: |
| OpenCode 2.6.7 | 0/21 | 0/21 | Request limit | 40.7 |
| Pi 1.12.0 | 21/21 | 21/21 | Normal | 52.3 |
| Oh My Pi 19.8.16 | 21/21 | 21/21 | Host safety stop | 76.6 |
| Oh My Pi 19.8.16 with Hashline | 21/21 | 0/21 | Request limit | 112.7 |

OpenCode left the original page unchanged. The default Oh My Pi page worked even though the safety guard stopped the server. Client time excludes model startup and independent grading.

## Conditions

One attempt per client with fresh homes, project and server. Each received the same broken page, base schedule and two dated notices. The answer key stayed outside the workspace. External network access was blocked. A local relay set temperature zero, reasoning off and limits of six minutes, 28 requests and 12,000 generated tokens per job.

24 GB M5 Pro, 16 GPU cores, macOS 27.3.1, Splash 1.9.3, Qwen4-35B-A3B ISTA IQ3_XXS, DFlash2, BF16 activations, INT8 KV and 128K context. A preliminary memory warning led to a 10G Metal budget for all four scored runs. The [everyday profile](../../BENCHMARK.md#operate-the-model) uses 11G. Tool access, prompts and recovery behaviour varied. We cannot isolate the editor’s effect or estimate human repair time.
