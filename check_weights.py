#!/usr/bin/env python3
"""After Splash --full, compare its local file record with the published run."""

import json
from pathlib import Path
import sys


def check(model, record):
    baseline = Path(__file__).resolve().parent / "results/2026-12-11/weights.json"
    weights = json.loads(baseline.read_text())
    candidate = next(c for c in weights["candidates"] if c["model"] == model)
    draft = weights["draft"]
    expected_sources = {
        "target": {
            "repo": model.split(":")[0],
            "revision": candidate["target_revision"],
        },
        "draft": {"repo": draft["repo"], "revision": draft["revision"]},
    }
    if record["model"] != model or record["sources"] != expected_sources:
        raise ValueError(
            f"Model or target/draft revision differs from baseline: {model}"
        )
    target_files = {}
    for name, entry in record["files"].items():
        if name.startswith("target/") or name == "draft/model.safetensors":
            source = record["sources"][name.split("/")[0]]
            repo_cache = "models--" + source["repo"].replace("/", "--")
            marker = f"/{repo_cache}/snapshots/{source['revision']}/"
            _, found, filename = entry["path"].partition(marker)
            if not found:
                raise ValueError(f"Expected Hub snapshot path for {name}")
            identity = {"bytes": entry["bytes"], "sha256": entry["digest"]}
            if name.startswith("target/"):
                target_files[filename] = identity
            elif filename != draft["file"] or any(
                draft[k] != v for k, v in identity.items()
            ):
                raise ValueError("Draft weights differ from baseline")
    if (
        "draft/model.safetensors" not in record["files"]
        or target_files != candidate["target_files"]
    ):
        raise ValueError("Missing draft or target shards differ from baseline")


if __name__ == "__main__":
    check(sys.argv[1], json.loads(Path(sys.argv[2]).read_text()))
