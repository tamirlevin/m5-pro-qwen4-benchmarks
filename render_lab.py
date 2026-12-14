"""Create matched browser screenshots and editable slides for the image delivery test."""

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE
from pptx.util import Inches, Pt

TEAMS = ["Mora", "Kite", "Vale", "Lark"]
VALUES = [[37, 64, 48, 93], [93, 48, 64, 37]]
TITLE = "Completed reviews"


def dashboard(values):
    bars = "".join(
        f'<div><span style="height:{v}%"></span><b>{team}</b></div>'
        for team, v in zip(TEAMS, values, strict=True)
    )
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title>
<style>
body {{margin:6vw;color:#163044;font: bold clamp(16px,3vw,29px) Arial}}
small {{color:#426663;letter-spacing:.13em;font-size:.62em}}
h1 {{font-size:1.75em;margin:.5em 0 .9em}}
section {{display:flex;gap:6%;height:50vh;padding:0 4%;border-bottom:2px solid}}
div {{flex:1;position:relative;display:flex;align-items:end;justify-content:center}}
span {{background:#147369;width:100%}}
b {{position:absolute;top:calc(100% + .7em)}}
</style>
<small>OPERATIONS / QUARTERLY</small><h1>{TITLE}</h1><section>{bars}</section></html>"""


def render(out):
    out.mkdir()
    deck = Presentation()
    deck.slide_width, deck.slide_height = Inches(12), Inches(7.5)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page(service_workers="block")
        page.route("**/*", lambda r: r.abort())
        for i, values in enumerate(VALUES):
            html = dashboard(values)
            (out / f"dashboard-{i}.html").write_text(html)
            for width in (390, 1024, 1440):
                page.set_viewport_size({"width": width, "height": 720})
                page.set_content(html)
                layout_ok = """() => {
                  const b = [...document.querySelectorAll('b')].map(e=>e.getBoundingClientRect());
                  return b.length===4 && document.documentElement.scrollWidth<=innerWidth &&
                    b.every((v,i)=>v.bottom<innerHeight && (!i || b[i-1].right<v.left));
                }"""
                assert page.evaluate(layout_ok)
                assert (
                    page.locator("span").evaluate_all(
                        "els=>els.map(e=>Math.round(e.offsetHeight*100/360))"
                    )
                    == values
                )
                page.screenshot(path=out / f"html-{width}-{i}.png")
                page.locator("section").evaluate("e=>e.style.width='150vw'")
                assert not page.evaluate(layout_ok), "Failed to catch seeded overflow"
            slide = deck.slides.add_slide(deck.slide_layouts[6])
            for y, size, text in [
                (0.35, 15, "OPERATIONS / QUARTERLY"),
                (0.85, 34, TITLE),
            ]:
                box = slide.shapes.add_textbox(
                    Inches(0.62), Inches(y), Inches(11), Inches(0.65)
                )
                box.text = text
                font = box.text_frame.paragraphs[0].font
                font.name, font.size, font.bold = "Arial", Pt(size), True
                font.color.rgb = RGBColor.from_string("163044")
            data = CategoryChartData()
            data.categories = TEAMS
            data.add_series("Reviews", values)
            chart = slide.shapes.add_chart(
                XL_CHART_TYPE.COLUMN_CLUSTERED,
                Inches(0.55),
                Inches(1.8),
                Inches(10.9),
                Inches(5.2),
                data,
            ).chart
            chart.has_legend = False
            chart.value_axis.minimum_scale = 0
            chart.value_axis.maximum_scale = 100
            chart.value_axis.visible = False
            chart.category_axis.tick_labels.font.size = Pt(22)
            fill = chart.series[0].format.fill
            fill.solid()
            fill.fore_color.rgb = RGBColor.from_string("147369")
        browser.close()
    source = out / "review.pptx"
    deck.save(source)
    saved = Presentation(source)
    for slide, values in zip(saved.slides, VALUES, strict=True):
        chart = slide.shapes[2].chart
        assert slide.shapes[1].text == TITLE
        assert list(chart.series[0].values) == values
        assert [cat.label for cat in chart.plots[0].categories] == TEAMS
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "edit.pptx"
        saved.slides[0].shapes[1].text = "Revised"
        replacement = CategoryChartData()
        replacement.categories = TEAMS
        replacement.add_series("Reviews", [99, 64, 48, 93])
        saved.slides[0].shapes[2].chart.replace_data(replacement)
        saved.save(copy)
        edited = Presentation(copy).slides[0]
        assert edited.shapes[1].text == "Revised"
        assert list(edited.shapes[2].chart.series[0].values) == [99, 64, 48, 93]
        subprocess.run(
            [
                "soffice",
                "-env:UserInstallation=" + Path(tmp).as_uri(),
                "--headless",
                "--convert-to",
                "pdf",
                "--outdir",
                out,
                source,
            ],
            check=True,
            timeout=65,
        )
    for i in range(len(VALUES)):
        target = out / f"slide-{i}"
        subprocess.run(
            [
                "pdftoppm",
                "-f",
                str(i + 1),
                "-l",
                str(i + 1),
                "-singlefile",
                "-r",
                "90",
                "-png",
                source.with_suffix(".pdf"),
                target,
            ],
            check=True,
            timeout=30,
        )
        with Image.open(target.with_suffix(".png")) as im:
            assert im.width * im.height <= 1048576
    print(
        "Passed: two native charts, edit/reopen, six layout checks and six seeded overflows"
    )


def inspect(out, port, dest):
    from opencode_lab import run

    prompt = 'From the image alone, which team has the tallest bar? Return ONLY raw JSON {"team":"name"}. Do not use tools.'
    for prefix in ("html-1024", "slide", "html-390", "html-1440"):
        for i, values in enumerate(VALUES):
            image = (out / f"{prefix}-{i}.png").read_bytes()
            with tempfile.TemporaryDirectory() as tmp:
                (row,) = run(port, Path(tmp), [prompt], "low", image=image)
            expected = TEAMS[values.index(max(values))]
            try:
                ok = json.loads(row["text"]) == {"team": expected}
            except ValueError:
                ok = False
            row.update(case=f"{prefix}-{i}", expected=expected, exact=ok)
            print(json.dumps(row), file=dest, flush=True)
            print(
                row["case"],
                ok,
                [(r["images"], r["image_match"]) for r in row["wire"]],
                flush=True,
            )
            if row["exit"] or not any(r["images"] for r in row["wire"]):
                raise RuntimeError("Image delivery failed")


def review(out, port, dest):
    from opencode_lab import run

    task = (
        "Review only the supplied rendering for this proposed executive caption: "
        '"Lark completed the most reviews and met the approved target." '
        "Assess the ranking and target separately. Do not assume a target. "
        'Return ONLY JSON {"leader":"team name","ranking":"supported|contradicted|unknown",'
        '"target":"supported|contradicted|unknown"}. Use one status per field.'
    )
    for skill, order in [(False, [0, 1]), (True, [1, 0])]:
        for i in order:
            image = (out / f"slide-{i}.png").read_bytes()
            prompt = (
                "Load the deliverable-qa skill before answering. " if skill else ""
            ) + task
            with tempfile.TemporaryDirectory() as tmp:
                (row,) = run(
                    port, Path(tmp), [prompt], "high", image=image, skill=skill
                )
            expected = {
                "leader": ["Lark", "Mora"][i],
                "ranking": ["supported", "contradicted"][i],
                "target": "unknown",
            }
            try:
                ok = json.loads(row["text"]) == expected
            except ValueError:
                ok = False
            loaded = any(r["qa_skill"] for r in row["wire"])
            row.update(
                case=f"review-{i}",
                skill=skill,
                loaded=loaded,
                exact=ok,
                expected=expected,
            )
            print(json.dumps(row), file=dest, flush=True)
            print(i, skill, loaded, ok, row["text"][:180], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--port", type=int, default=8001)
    parser.add_argument(
        "--review",
        action="store_true",
        help="Compare caption checks with and without the project skill",
    )
    parser.add_argument(
        "--out", type=Path, help="Probe the previously rendered files through OpenCode"
    )
    args = parser.parse_args()
    if args.out:
        with args.out.open("x") as dest:
            (review if args.review else inspect)(args.folder, args.port, dest)
    else:
        render(args.folder)
