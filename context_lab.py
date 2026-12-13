"""Offline comparison: whole synthetic archive vs ranked, linked records."""

import argparse
import http.client
import json
import math
import random
import re
import time
from collections import Counter
from pathlib import Path


def terms(text):
    return set(re.findall(r"\w+", text.casefold()))


def packet(records, query, limit=8):
    """Rank records by rare query terms. Follow explicit [ID] references one hop."""
    index = {key: terms(body) for key, body in records.items()}
    freq = Counter(word for words in index.values() for word in words)
    weights = {
        word: math.log((len(records) + 1) / (freq[word] + 1))
        for word in sorted(terms(query))
    }
    scores = {
        k: sum(w for term, w in weights.items() if term in words)
        for k, words in index.items()
    }
    chosen = {}
    for key in sorted(records, key=scores.get, reverse=True):
        if scores[key] <= 0:
            break
        for ref in [key, *re.findall(r"\[([\w-]+)\]", records[key])]:
            if ref in records and len(chosen) < limit:
                chosen[ref] = records[ref]
        if len(chosen) == limit:
            break
    return chosen


def archive(n, seed):
    rng = random.Random(seed)
    keys = rng.sample(range(100000, 1000000), n)
    ids = [f"D{k}" for k in keys]
    project = f"Kestrel-{rng.randrange(100, 999)}"
    question = f"What is the current approved retention in days for {project}?"
    records = {}
    for i, key in enumerate(ids):
        name = rng.choice(["Kestrel", "Orchid", "Opal", "Linden"])
        records[key] = (
            f"{name}-{i + 1000} | approved retention: {rng.randrange(5, 200)} days. "
            f"Regional review {rng.randrange(2020, 2026)}. Applies only to this project."
        )
    old, decision, annex, draft = [ids[i] for i in (n // 10, n // 2, 4 * n // 5, n - 1)]
    days = rng.randrange(31, 90)
    records[old] = f"{project} | 2024 approved retention: 120 days."
    records[decision] = (
        f"{project} | 2025 approved amendment supersedes [{old}]. "
        f"Use the duration in schedule [{annex}]."
    )
    records[annex] = f"Binding schedule: archive duration {days} days."
    records[draft] = f"{project} | 2026 proposed retention: 15 days. Not approved."
    return records, question, {"days": days, "decision": decision, "schedule": annex}


def request(port, path, payload=None):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=600)
    try:
        conn.request(
            "GET" if payload is None else "POST",
            path,
            None if payload is None else json.dumps(payload),
            {"Content-Type": "application/json"},
        )
        response = conn.getresponse()
        body = response.read()
        if response.status != 200:
            raise RuntimeError(f"{path}: {response.status} {body[:240]!r}")
        return json.loads(body)
    finally:
        conn.close()


def grade(text, expected, *, accept_fence=False):
    if accept_fence:
        fence = re.fullmatch(
            r"\s*```(?:json)?\s*\n(.*?)\n```\s*", text or "", re.DOTALL
        )
        if fence:
            text = fence[1]
    try:
        actual = json.loads(text or "")
    except ValueError:
        return False
    return actual == expected


def compare(port, sizes, seed, modes):
    (model,) = request(port, "/v1/models")["data"]
    for n in sizes:
        records, question, answer = archive(n, seed)
        for mode in modes:
            start = time.monotonic()
            chosen = packet(records, question) if mode == "packet" else records
            context = "\n".join(f"[{k}] {v}" for k, v in chosen.items())
            prompt = (
                f"Records:\n{context}\n{question} Ignore drafts. Return only raw JSON without Markdown "
                'with keys "days" (integer), "decision" (controlling amendment ID), '
                '"schedule" (binding schedule ID). IDs are strings without brackets.'
            )
            payload = {
                "model": model["id"],
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0,
                "reasoning_effort": "low",
                "max_tokens": 1024,
            }
            selection_ms = round((time.monotonic() - start) * 1000, 1)
            api = "/v1/chat/completions"
            count = request(port, api + "/count_tokens", payload)["input_tokens"]
            status = request(port, "/status")
            if status["active_requests"] or status["memory_pressure"] != "normal":
                raise RuntimeError(
                    "Server busy or memory pressure elevated; stop here."
                )
            row = {
                "model": model["id"],
                "seed": seed,
                "records": n,
                "mode": mode,
                "selected": len(chosen),
                "selection_ms": selection_ms,
                "evidence_present": {answer["decision"], answer["schedule"]}
                <= chosen.keys(),
                "input_tokens": count,
                "window": model["context_length"],
            }
            if count + payload["max_tokens"] > model["context_length"]:
                yield dict(row, skipped="insufficient output reserve")
                continue
            start = time.monotonic()
            data = request(port, api, payload)
            wall = time.monotonic() - start
            choice = data["choices"][0]
            text = choice["message"].get("content")
            status = request(port, "/status")
            yield dict(
                row,
                wall_s=round(wall, 3),
                finish=choice["finish_reason"],
                exact=grade(text, answer),
                evidence_correct=grade(text, answer, accept_fence=True),
                expected=answer,
                reply=text,
                usage=data["usage"],
                timings=data.get("timings"),
                pressure_after=status["memory_pressure"],
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--sizes", type=int, nargs="+", default=[64, 1200, 2600])
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument(
        "--modes", nargs="+", choices=["packet", "full"], default=["packet", "full"]
    )
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if not all(10 <= n <= 10000 for n in args.sizes):
        parser.error("Choose 10 to 10000 records")
    with args.out.open("x") as dest:
        for row in compare(args.port, args.sizes, args.seed, args.modes):
            print(json.dumps(row), file=dest, flush=True)
            print(
                {
                    k: row.get(k)
                    for k in (
                        "records",
                        "mode",
                        "input_tokens",
                        "wall_s",
                        "exact",
                        "skipped",
                    )
                },
                flush=True,
            )
