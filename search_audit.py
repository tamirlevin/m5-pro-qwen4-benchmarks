"""Compare single-pass and expanded lexical search on synthetic archives only."""

import random
import sqlite3
from contextlib import closing

from context_lab import archive, bridge_packet, terms


def search(db, words, limit):
    query = " OR ".join(f'"{word}"' for word in sorted(words))
    if not query:
        return []
    return [
        key
        for (key,) in db.execute(
            "SELECT key FROM docs WHERE docs MATCH ? ORDER BY rank, rowid LIMIT ?",
            (query, limit),
        )
    ]


def sqlite_packets(records, question, limit=8):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE VIRTUAL TABLE docs USING fts5(key UNINDEXED, body)")
        db.executemany("INSERT INTO docs VALUES (?, ?)", records.items())
        words = terms(question)
        hits = search(db, words, limit)
        direct = hits[: limit // 2]
        extra = set()
        for key in direct:
            extra.update(t for t in terms(records[key]) - words if t.isalpha())
        expanded = search(db, extra, limit + len(direct))
        return hits, list(dict.fromkeys(direct + expanded + hits))[:limit]


def audit(size, copies, shuffle):
    totals = [0, 0, 0]
    for seed in range(200, 225):
        records, question, answer = archive(size, seed, "implicit")
        (draft,) = (text for text in records.values() if "Not approved." in text)
        for i in range(copies):
            records[f"copy{i}"] = f"{draft} Revision {i + 1}."
        if shuffle:
            items = list(records.items())
            random.Random(seed + 1000).shuffle(items)
            records = dict(items)
        required = {answer["decision"], answer["schedule"]}
        for i, keys in enumerate(
            (*sqlite_packets(records, question), bridge_packet(records, question))
        ):
            if len(keys) > 8 or not set(keys) <= records.keys():
                raise ValueError("Invalid retrieval")
            totals[i] += int(required.issubset(keys))
    return totals


if __name__ == "__main__":
    print("base_records,extra_drafts,reshuffled,trials,bm25,bm25_expanded,bridge")
    for n in (64, 1200, 2600, 3400):
        for copies, shuffle in ((0, False), (8, False), (8, True)):
            print(n, copies, shuffle, 25, *audit(n, copies, shuffle), sep=",")
