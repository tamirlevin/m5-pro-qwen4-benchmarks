"""Score recovery of both supporting titles from ten HotpotQA candidate passages."""

import hashlib
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import duckdb

from context_lab import bridge_packet, packet
from search_audit import sqlite_packets

DIGEST = "c20b638ca82b21d04fe12e14ff417ad05153d4d215a65de54497fca4e972f7c6"


def audit(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Expected the pinned HotpotQA distractor validation file")
    rows = duckdb.connect(config={"threads": 1}).execute(
        "SELECT id, type, question, context, supporting_facts.title FROM read_parquet(?)",
        [str(path)],
    )
    totals = defaultdict(Counter)
    skipped = 0
    while row := rows.fetchone():
        key, kind, question, context, labels = row
        docs = list(zip(context["title"], context["sentences"], strict=True))
        random.Random(key).shuffle(docs)
        records = {title: title + "\n" + " ".join(lines) for title, lines in docs}
        required = set(labels)
        if (
            len(docs) != 10
            or len(records) != 10
            or len(required) != 2
            or not required <= records.keys()
        ):
            skipped += 1
            continue
        for k in (2, 4):
            bm25, expanded = sqlite_packets(records, question, k)
            methods = {
                "bm25": bm25,
                "expanded": expanded,
                "packet": packet(records, question, k),
                "bridge": bridge_packet(records, question, k),
            }
            counts = totals[k, kind]
            counts["trials"] += 1
            for name, keys in methods.items():
                if len(keys) > k or not set(keys) <= records.keys():
                    raise ValueError("Invalid retrieval")
                counts[name] += int(required.issubset(keys))
    print("skipped:", skipped, file=sys.stderr)
    print("limit,type,trials,bm25,expanded,packet,bridge")
    for (limit, kind), counts in sorted(totals.items()):
        print(limit, kind, counts["trials"], *(counts[m] for m in methods), sep=",")


if __name__ == "__main__":
    audit(Path(sys.argv[1]))
