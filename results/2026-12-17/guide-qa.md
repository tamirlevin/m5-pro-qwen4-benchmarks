# Interactive guide QA · 17 December 2026

Local replacement of [how-it-works.html](../../docs/how-it-works.html) against the checkout at `0db73d0`. Chrome 159.0.8154.108 on macOS, Playwright, local file with external requests blocked. This checks the guide, not new model inference.

| Area | Check and correction | Result |
|---|---|---|
| Data | Compared all 41 embedded [reply rows](../2026-12-12/responses.csv) with the CSV. Checked [target and draft sizes](../2026-12-11/weights.json), [startup plan and timing](../2026-12-11/splash_server_1_gsq_iq3_xxs_bf16.log), [11 GiB trials](../2026-12-15/full-resources.csv), [12 GiB probe](../2026-12-13/README.md#vision-on-24-gib), [seed 41 retrieval](../2026-12-13/bridge.csv), [incorrect schedule](../2026-12-15/repeat-answers.csv), [chart values](../../render_lab.py) and [checkpoint](../2026-12-14/opencode.csv). | Matched the checked values. |
| Interactions | The first render showed undefined handoff names. Fixed the node lookup. Checked the eight labels against the highlighted endpoints, both drafts, boundary tests, seven layers, profile and prompt switches, case links and return paths. | Passed. `#evidence` survived reload and browser history navigation. |
| Layout | Checked widths 320, 390, 600, 800, 1024, 1151, 1280, 1440 and 1536 CSS pixels. Fixed wrapped panel controls and an overflowing hardware label at 800 px. Inspected desktop, tablet and phone renders. | Final sweep: 507 state checks, no detected overflow, page errors or external requests. |
| Keyboard and print | Checked arrow navigation, the reply slider, control names, dialog dismissal, full screen and print invocation. Generated 24 A4 landscape PDFs in Chrome and inspected representative rasterised pages. | Each tested selection fit one page. No formal screen-reader audit. |

To spot-check offline, open the downloaded HTML, try **Model intelligence → Try drafting**, then **How it works → Test → Run a test**. Under **In practice**, compare the first and fourth evidence choices, select **Show layers**, then return to the study. Check the selected reply before and after compaction in the coding timeline. Print the current view. These examples replay saved data or illustrate a mechanism; the professional review remains pending.
