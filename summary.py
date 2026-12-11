#!/usr/bin/env python3
"""Read the four scorecards; emit Markdown without loading a model."""

import json
from pathlib import Path
import sys


def main(directory):
    cards = sorted(directory.glob("arena_*.json"))
    if len(cards) != 4:
        raise SystemExit(f"Expected four scorecards in {directory}; found {len(cards)}")
    print(
        "| Quant | 2K tok/s | 48K tok/s | 96K tok/s | Warm wall (s) | Rate limiter | Frame decoder | Stress finish (tokens) |"
    )
    print("|---|---:|---:|---:|---:|---|---|---|")
    for path in cards:
        data = json.loads(path.read_text())
        sweeps = {s["target_depth"]: s["decode_tok_s"] for s in data["sweeps"]}
        tasks = data["agent_tasks"]
        end = data["xhigh_stress"]
        cells = [
            data["model"].split(":")[-1],
            *(f"{sweeps[d]:.1f}" for d in (2048, 49152, 98304)),
            f"{data['warm_96k_followup']['wall_s']:.2f}",
            *(
                "pass" if tasks[t]["unit_test_passed"] else "fail"
                for t in ("Task_A_RateLimiter", "Task_B_FrameDecoder")
            ),
            f"{end['finish_reason']} ({end['completion_tokens']:,})",
        ]
        print("| " + " | ".join(cells) + " |")


if __name__ == "__main__":
    baseline = Path(__file__).resolve().parent / "results" / "2026-12-11"
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else baseline)
