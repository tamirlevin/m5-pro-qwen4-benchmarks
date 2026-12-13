"""Local Splash vision probes. Generate fictional slides; send only their pixels."""

import argparse
import base64
import io
import json
import time
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from context_lab import grade, request


def slides(font):
    def canvas():
        image = Image.new("RGB", (1024, 704), "white")
        return image, ImageDraw.Draw(image)

    def label(draw, x, y, text, size=32):
        draw.text(
            (x, y), text, font=ImageFont.truetype(str(font), size), fill="#152a40"
        )

    image, draw = canvas()
    label(draw, 55, 57, "Service desk", 52)
    for i, (name, code) in enumerate(
        [("North", "KF-4827"), ("West", "RX-9163"), ("South", "PT-3075")]
    ):
        y = 185 + i * 140
        draw.rectangle((50, y, 970, y + 112), fill="#e8eff3")
        label(draw, 85, y + 30, name, 40)
        label(draw, 535, y + 30, code, 40)
    yield "read", image, 'Return the West code as {"code":"..."}', {"code": "RX-9163"}

    # Identical words and colours, only the bar lengths change.
    for name, heights, answer in [
        ("chart-a", [145, 388, 236, 305], "Birch"),
        ("chart-b", [305, 145, 388, 236], "Cedar"),
    ]:
        image, draw = canvas()
        label(draw, 65, 48, "Completed reviews", 45)
        for i, (team, height) in enumerate(
            zip(["Ash", "Birch", "Cedar", "Elm"], heights)
        ):
            x = 100 + i * 230
            draw.rectangle((x, 570 - height, x + 122, 570), fill="#247867")
            label(draw, x + 12, 595, team)
        yield (
            name,
            image,
            'Which team has the tallest bar? Return {"team":"..."}',
            {"team": answer},
        )

    for name, left in [("separate", 602), ("overlap", 410)]:
        image, draw = canvas()
        label(draw, 52, 55, "Review queue", 48)
        draw.rounded_rectangle((95, 205, 525, 450), radius=16, fill="#3962bb")
        draw.rounded_rectangle((left, 330, left + 360, 580), radius=16, fill="#df6529")
        yield (
            name,
            image,
            'Do the blue and orange panels overlap? Return {"overlap":true} or {"overlap":false}',
            {"overlap": left < 525},
        )

    image, draw = canvas()
    label(draw, 64, 75, "Project register", 54)
    label(draw, 64, 222, "Draft allocation:  735 units", 40)
    label(draw, 64, 333, "Approved allocation:  462 units", 40)
    yield (
        "pdf",
        image,
        'Return the approved allocation as {"units":integer}',
        {"units": 462},
    )


def probe(port, font):
    (model,) = request(port, "/v1/models")["data"]
    if not model.get("vision"):
        raise RuntimeError("Server did not advertise vision")
    for name, image, question, answer in slides(font):
        buf = io.BytesIO()
        pdf = name == "pdf"
        image.save(buf, "PDF" if pdf else "PNG", resolution=144)
        encoded = base64.b64encode(buf.getvalue()).decode("ascii")
        if pdf:
            media = {
                "type": "file",
                "file": {
                    "filename": "page.pdf",
                    "file_data": "data:application/pdf;base64," + encoded,
                },
            }
        else:
            media = {
                "type": "image_url",
                "image_url": {"url": "data:image/png;base64," + encoded},
            }
        content = [
            media,
            {"type": "text", "text": question + ". Raw JSON only, no Markdown."},
        ]
        payload = {
            "model": model["id"],
            "messages": [{"role": "user", "content": content}],
            "temperature": 0,
            "reasoning_effort": "low",
            "max_tokens": 1024,
        }
        status = request(port, "/status")
        if status["active_requests"] or status["memory_pressure"] != "normal":
            raise RuntimeError("Server busy or memory pressure elevated")
        start = time.monotonic()
        response = request(port, "/v1/chat/completions", payload)
        wall = time.monotonic() - start
        choice = response["choices"][0]
        text = choice["message"].get("content")
        yield {
            "case": name,
            "model": model["id"],
            "expected": answer,
            "reply": text,
            "exact": grade(text, answer),
            "finish": choice["finish_reason"],
            "wall_s": round(wall, 3),
            "usage": response["usage"],
            "timings": response.get("timings"),
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8001)
    parser.add_argument(
        "--font",
        type=Path,
        default=Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    )
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    with args.out.open("x") as dest:
        for row in probe(args.port, args.font):
            print(json.dumps(row), file=dest, flush=True)
            print(
                row["case"],
                row["exact"],
                row["wall_s"],
                row["usage"]["prompt_tokens"],
                flush=True,
            )
