---
name: deliverable-qa
description: Verify an offline HTML dashboard or editable PowerPoint against source evidence and actual renders, then check corrections.
---

# Review a deliverable

Start with the user's intended decision, authoritative sources and editable output requirements. Keep the original. Use a scratch copy for rendering and edits. For a local assignment keep source, renders, review and any model calls local.

1. **Evidence.** Record the approved values, units, dates, exclusions and source locations before looking at the output. Flag unresolved conflicts. Check chart data and headline arithmetic against the source independently of the graphic.
2. **Structure.** For offline HTML, block external requests, open with Playwright, exercise important controls and keyboard paths, inspect console errors and measure overflow at 390 and 1440 px. For PPTX, inspect native objects and chart series with python-pptx. Change a headline and chart value in a disposable copy, save and reopen. Flag flattened content or off-slide shapes. Intentional backgrounds may overlap.
3. **Render.** Capture the page at both widths or render every slide. Prefer the target PowerPoint version; label LibreOffice output as a proxy. For a local conversion use an isolated LibreOffice user profile, then rasterise the PDF with pdftoppm. Verify expected page count. Record renderer and font substitutions if known.
4. **Inspect.** Check legibility, alignment, hierarchy, truncation, unintended collisions and chart interpretation. Use a vision-capable model only if it receives the rendered pixels. Without that or human inspection, label visual checks pending. A screenshot path or parsed text alone is insufficient.
5. **Correct and recheck.** Identify the exact slide or viewport, evidence, impact and smallest fix. Re-render affected outputs and rerun data, layout and editability checks. Stop after two revision cycles or earlier if no material issue remains. Report unresolved issues and failed checks explicitly.

Return a short table: location, observed vs expected, evidence, status. Distinguish source accuracy, functional behaviour, editability and visual quality. Do not claim a complete pass when any required check was skipped.
