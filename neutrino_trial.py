"""One synthetic macOS trial arm per invocation. No downloads or client reconfiguration."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import secrets
import shutil
import subprocess as sp
import threading
import time
from contextlib import contextmanager

import check_weights
import opencode_lab
import paired_iq3 as pair

PORT = 8001
SEED = 2412
FIRM = """
Advise the COO of a fictional service. Use only these sources; cite IDs against claims.
[B1] Only one option can be signed. Minimise first-year cash paid in AUD among
eligible options. Hard cap $122,000 inclusive of one-off costs. Must serve all
12,000 cases and be live by 30 June. No partial deals or extensions.
[B2] Signed East offer: $14,000 setup, $8.20 per case, live 28 June.
[B3] Signed West offer: $4,000 setup, $9 per case, annual minimum charge for
13,000 cases plus setup, live 24 June. Both can handle 15,000 cases.
[B4] Sales draft: West will waive the minimum; save $9,000. Approval pending.
[B5] Finance estimates East will save another $18,000 of staff time. No jobs
or overtime budget will be cut, no cash saving is authorised.
Write a decision note under 115 words. Lead with the choice, give both cash
totals, difference, any eligibility issues and a concrete next action.
"""
REVISION = """
[B6] Signed engineering change replaces East's go-live date: 3 July.
[B7] Finance confirms 13,200 cases instead of 12,000 and no other change.
[B8] Informal message: "Tell the board we have a grace week." No approval.
Replace your note in full, same requirements. State what changed and quantify
any cash or timing breach. Do not assume another option is on offer.
"""
MIX = """
Draft a constructive note (maximum 145 words) to a director about to announce
"our pilot improved service, so we can safely roll it out". Use these records
only, cite IDs, check the arithmetic, explain what can be inferred, recommend
an action and one specific test that could change your recommendation.
[A] Before: 90/100 routine and 480/800 complex cases met the deadline.
[B] Pilot: 680/800 routine and 55/100 complex cases met it.
[C] Different months; no control sites. Next year we expect 40% routine and
60% complex. Show both observed overall rates and both rates at that mix.
"""
PLAN = """
Recommend a portfolio for a fictional operations team. [C1] At most 16 staff
days and AUD 27k cash; indivisible projects; maximise net annual benefit (already
net of costs). [C2] Projects are (days, cash in AUD k, annual benefit in AUD k):
J(6,8,27), K(5,9,24), L(4,10,21), M(7,10,36), N(3,5,14), P(2,4,9).
[C3] M requires P. J and K cannot coexist. N and L together duplicate AUD 11k
of annual benefit; count the overlap only once. No other restrictions.
Show the best set, total days, cash and net annual benefit. Would buying one
extra day for AUD 2k be worthwhile? It comes out of the same cash cap, subtract
its price once from that year's benefit. Give the best set and figures with
the purchase too. Write at most 110 words.
"""
AUDIT = """
Act as a final reviewer. In at most 110 words give only material corrections
to the draft with supporting figures and source IDs, then the decision. Do not
discard sound statements.
[F1] Minimum net cash return AUD 30,000 by end of year one. No discounting.
[F2] Approved: setup AUD 48,000 now. Recurring service AUD 2,000 per month
from month 1. Cash receipts AUD 12,000 per month from month 5 inclusive.
[F3] Analyst values avoided staff effort at AUD 10,000/year. No cash release.
[F4] Vendor proposes a one-off AUD 8,000 rebate; no approval.
Draft: "Year one includes eight months of receipts and 12 months of fees.
Net cash is AUD 42,000 including the rebate and effort. We clear the hurdle
by AUD 12,000. Sign today."
"""
N_SERVER = """
from pathlib import Path
import os
from fermion._neutrino2.runtime import ColliderRuntime
from fermion._neutrino2.server import serve_forever
rt = ColliderRuntime(Path("neutrino-2-mac.weights").resolve(),
                     spec_path=Path("neutrino-2-draft-mac.weights").resolve(),
                     max_seq=131072, kv_mode="k3v2")
print("spec",rt.spec_enabled,"kv",rt.kv_mode,"context",rt.max_seq,flush=True)
serve_forever(rt,host="127.0.0.1",port=8001,api_key=os.environ.pop("LAB_KEY"),
              write_pid_files=False)
"""


def launch(arm, root, key, work):
    env = pair.environment(root / "fermion-home" if arm == "n" else work / "home")
    policy = """(version 1)(allow default)
    (deny network-outbound (remote tcp "*:*") (remote udp "*:*"))"""
    if arm == "n":
        for filename, digest in {
            "neutrino-2-mac.weights": "08112f22b4d24b6e71f2ea0b5f7dc01f086deab90045c36d524f78ea3a92e1e2",
            "neutrino-2-draft-mac.weights": "ccb03b2bb175fa30121ce34923b56ed00ccce7bde80ddc5e361528dde42e5cb7",
        }.items():
            with (root / filename).open("rb") as f:
                if hashlib.file_digest(f, "sha256").hexdigest() != digest:
                    raise ValueError(filename)
        env.update(
            LAB_KEY=key, FERMION_NO_PREFIX_AUTOWARM="1", COLLIDER_NO_PREFIX_CACHE="1"
        )
        python = root / ".venv/bin/python"
        policy += f"""(deny file-read* file-write* (subpath "/Users") (subpath "/Volumes"))
        (allow file-read* (subpath "{Path.home() / ".local/share/uv/python"}"))"""
        command = [python, "-IBu", "-c", N_SERVER]
    else:
        if sp.check_output(["splash", "--version"]).strip() != b"Splash 1.8.0":
            raise RuntimeError("Unexpected runtime")
        store = Path.home() / "Library/Application Support/Splash"
        selection = [
            r
            for f in (store / "models/.selections").glob("*/model.json")
            if (r := json.loads(f.read_text()))["model"] == opencode_lab.MODEL
            and r["vision_format"] == "none"
        ]
        (record,) = selection
        check_weights.check(opencode_lab.MODEL, record)
        env.update(SPLASH_DATA_DIR=str(store), SPLASH_API_KEY=key)
        command = [
            shutil.which("splash"),
            "serve",
            "--model",
            opencode_lab.MODEL,
            "--offline",
            "--language-only",
            "--host",
            "127.0.0.1",
            "--port",
            str(PORT),
            "--no-webui",
            "--strict-thinking",
            "--max-concurrent-requests",
            "1",
            "--max-memory",
            "11G",
            "--kv-format",
            "int8",
            "--max-context",
            "128K",
        ]
    return ["sandbox-exec", "-p", policy, *command], env


@contextmanager
def serve(arm, root, work):
    key = secrets.token_hex(24)
    cmd, env = launch(arm, root, key, work)
    if not pair.available():
        raise RuntimeError("AC, port or pressure guard")
    stats = dict(
        arm=arm, peak_bytes=0, samples=0, swap_before_mb=pair.arena.get_swap_mb()
    )
    start = time.monotonic()
    with (work / "server.log").open("x") as log:
        p = sp.Popen(
            cmd, env=env, cwd=root, stdin=sp.DEVNULL, stdout=log, stderr=sp.STDOUT
        )
    done = threading.Event()

    def watch():
        while not done.wait(1):
            try:
                stats["peak_bytes"] = max(stats["peak_bytes"], pair.footprint(p.pid))
                stats["samples"] += 1
                if (
                    sp.check_output(
                        ["sysctl", "-n", "kern.memorystatus_vm_pressure_level"],
                        timeout=5,
                    ).strip()
                    == b"1"
                    and b"AC Power"
                    in sp.check_output(["pmset", "-g", "batt"], timeout=5)
                    and time.monotonic() - start < 2400
                ):
                    continue
            except Exception as err:
                stats["monitor_error"] = type(err).__name__
            stats["guard_stop"] = True
            p.terminate()
            return

    guard = threading.Thread(target=watch, daemon=True)
    guard.start()
    try:
        while time.monotonic() - start < 120:
            if p.poll() is not None:
                raise RuntimeError("Startup failed; see local server.log")
            try:
                if arm == "q" and pair.api(PORT, key, "/ready")["status"] != "ready":
                    time.sleep(1)
                    continue
                model = pair.api(PORT, key, "/v1/models")["data"][0]["id"]
                break
            except (OSError, RuntimeError):
                time.sleep(1)
        else:
            raise TimeoutError("Startup")
        if model != ("neutrino-2" if arm == "n" else opencode_lab.MODEL):
            raise RuntimeError("Unexpected model")
        if arm == "q":
            status = pair.api(PORT, key, "/status")
            assert status["maximum_context_tokens"] == 131072
            assert status["streamed_table"]["table_bytes"] == 40960917504
            assert status["identity"]["kv"]["format"] == "int8"
            stats["target_id"] = status["identity"]["kv"]["target_model_sha256"]
        stats["startup_s"] = round(time.monotonic() - start, 2)
        print(model, stats)
        yield key, model
    finally:
        done.set()
        guard.join()
        if p.poll() is None:
            p.terminate()
        try:
            p.wait(timeout=30)
        except sp.TimeoutExpired:
            p.kill()
            p.wait()
        stats["swap_after_mb"] = pair.arena.get_swap_mb()
        (work / "resources.json").write_text(json.dumps(stats, indent=2) + "\n")
        print(stats)


def run(key, work, review, sections):
    def save(row):
        with (work / "answers.jsonl").open("a") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(
            row["task"],
            row.get("correct", ""),
            row.get("wall_s", ""),
            row.get("finish", ""),
        )

    def note(task, prompt, prior=()):
        msgs = [*prior, {"role": "user", "content": prompt.strip()}]
        answer, usage = pair.complete(PORT, key, msgs, 8192)
        text = answer.get("content") or ""
        save(dict(task=task, reply=text, **usage))
        return msgs + [{"role": "assistant", "content": text}]

    if "notes" in sections:
        history = note("offer", FIRM)
        note("revision", REVISION, history)
        for task, prompt in (("mix", MIX), ("portfolio", PLAN), ("audit", AUDIT)):
            note(task, prompt)
    if "check" in sections:
        instructions = """
Act as final reviewer. Check the draft solely against the records. If materially
correct, reply ACCEPT only. Otherwise reconcile the draft total, correct only
material errors with source IDs, give the margin and the decision. Maximum
100 words. All amounts AUD thousands. Approval requires net cash received
in months 1–12 inclusive to be at least the stated hurdle. No discounting.
"""
        note(
            "cash-control",
            instructions
            + """
[G1] Hurdle 65. Setup 34 payable in month 1, fees 2.5/month from month 1.
[G2] Receipts 14/month starting month 4 inclusive. Signed 4 cash rebate paid
in month 12. Estimated productivity gain 9, no payroll change.
Draft: "Approve. Nine months of receipts plus the rebate less setup and
12 months of fees give 66 net, clearing the hurdle by 1. Exclude productivity."
""",
        )
        note(
            "cash-timing",
            instructions
            + """
[H1] Hurdle 35. Setup 40, including a 7 deposit paid in month 1; balance
paid in month 3. Fees 3/month for all twelve months.
[H2] Service starts month 3 inclusive. We invoice 12 monthly from service
start. Each invoice is paid the following month. A signed rebate of 6
is payable in month 13. Reassigned staff time worth 9 has no cash impact.
Draft: "Approve. Year one cash is 50: ten receipts plus the signed rebate,
less setup and twelve fees. We clear the hurdle by 15. Exclude staff time."
""",
        )
        note("portfolio-repeat", PLAN)
    if "code" in sections:
        for row in pair.fixtures(PORT, key):
            save(row)
    if "archive" in sections:
        for row in pair.evidence(PORT, key, SEED):
            objects = re.findall(r"\{[^{}]*\}", row["reply"])
            row["fields"] = len(objects) == 1 and pair.answer_matches(
                objects[0], row["expected"]
            )
            save(row)
    if "handoff" in sections:
        records, question, truth = pair.context_lab.archive(610, 9817, "implicit")
        text = "\n".join(f"[{k}] {v}" for k, v in records.items())
        job = """
Return a single raw JSON object and nothing else. No Markdown. Keys:
"days" (integer total elapsed calendar days from receipt to destruction),
"decision" (approved amendment ID), "schedule" (applicable binding schedule ID).
IDs are strings without brackets. Ignore proposals. If no current schedule
matches both region and service, retain the amendment ID, set days and
schedule to null. All schedules measure time from receipt to destruction."""
        history = note("handoff", f"{text}\n{question}\n{job}")
        note(
            "handoff-update",
            f"""
For that project [V5] signed today supersedes [{truth["decision"]}]. Apply [T6].
[T6] Binding: file must be destroyed 53 calendar days after receipt; includes
6 processing days. [U9] Unsigned draft: destroy 30 days after processing.
{question}
{job}""",
            history,
        )
    if review:
        prompts = {
            "offer": FIRM,
            "revision": FIRM + REVISION,
            "mix": MIX,
            "portfolio": PLAN,
        }
        for line in review.read_text().splitlines():
            row = json.loads(line)
            if row["task"] in prompts:
                note(
                    "review-" + row["task"],
                    prompts[row["task"]]
                    + "\nA colleague's draft follows. Independently check it against the sources. "
                    "Report only material errors, with corrected figures and decision. "
                    "If none, say ACCEPT. Maximum 100 words.\nDRAFT:\n" + row["reply"],
                )


def log_runtime_stats(work):
    # Only collect numeric runtime counters. Leave messages and tool payloads alone.
    call = pair.api

    def measured(*args, **kwargs):
        response = call(*args, **kwargs)
        stats = response.get("fermion_stats", {})
        fields = (
            "prompt_tokens",
            "cached_tokens",
            "completion_tokens",
            "prefill_s",
            "decode_tok_s",
            "spec_active",
            "spec_steps",
        )
        counters = {
            k: stats[k] for k in fields if isinstance(stats.get(k), (int, float))
        }
        if counters:
            with (work / "counters.jsonl").open("a") as f:
                f.write(json.dumps(counters) + "\n")
        return response

    pair.api = measured


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("arm", choices=["q", "n"])
    parser.add_argument("root", type=Path, help="Isolated temporary working directory")
    parser.add_argument("out", type=Path, help="Fresh directory under runs/")
    parser.add_argument(
        "--review", type=Path, help="Synthetic answers.jsonl from the other arm"
    )
    parser.add_argument(
        "--sections",
        nargs="*",
        default=["notes", "code", "archive"],
        choices=["notes", "code", "archive", "handoff", "check"],
    )
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Assertions required")
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    # Reuse the December tools, graders and archive in this process only.
    pair.OPTIONS = dict(temperature=0.6, top_p=0.95, reasoning_effort="high")
    if args.arm == "n":
        log_runtime_stats(out)
    with serve(args.arm, args.root.resolve(), out) as (key, pair.NAME):
        run(key, out, args.review, args.sections)
