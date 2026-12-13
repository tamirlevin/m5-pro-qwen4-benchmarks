"""Measure source coverage without inference. No model, downloads or private files."""

from context_lab import archive, bridge_packet, packet


def audit(case, size, seeds):
    totals = {"packet": 0, "bridge": 0}
    for seed in seeds:
        records, question, answer = archive(size, seed, case)
        required = {answer["decision"], answer["schedule"]} - {None}
        for mode, select in (("packet", packet), ("bridge", bridge_packet)):
            chosen = select(records, question)
            if len(chosen) > 8 or any(records[k] != v for k, v in chosen.items()):
                raise ValueError("Invalid evidence packet")
            totals[mode] += int(required <= chosen.keys())
    return totals


if __name__ == "__main__":
    # Development seeds were 0–24. Missing measures amendment recall only:
    # a model must still decide not to report an unsupported duration.
    seeds = range(100, 125)
    print("case,records,trials,packet,bridge")
    for case in ("linked", "implicit", "missing"):
        for n in (64, 1200, 2600, 3400):
            scores = audit(case, n, seeds)
            print(f"{case},{n},{len(seeds)},{scores['packet']},{scores['bridge']}")
