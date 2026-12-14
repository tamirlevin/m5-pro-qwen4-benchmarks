"""Paired macOS test, separate from the December 11 protocol. Never install a model."""

import argparse
import ctypes
import http.client
import json
import os
import re
import resource
import secrets
import shutil
import subprocess as sp
import sys
import sysconfig
import tempfile
import threading
import time
from contextlib import contextmanager
from pathlib import Path

if sys.argv[1:2] != ["--grade"]:
    import context_lab
    import m5pro_arena as arena
    import opencode_lab as cli


def available():
    return (
        b"AC Power" in sp.check_output(["pmset", "-g", "batt"])
        and sp.check_output(
            ["sysctl", "-n", "kern.memorystatus_vm_pressure_level"]
        ).strip()
        == b"1"
        and sp.run(
            ["lsof", "-nP", "-iTCP:8000-8001", "-sTCP:LISTEN"],
            stdout=sp.DEVNULL,
            check=False,
        ).returncode
        == 1
    )


HERE = Path(__file__).resolve().parent
SOURCE = "0bfe6425d09e7961fb333d76af147fb767d1b53d"
ENGINE = Path("/opt/homebrew/opt/splash/libexec")
NAME = "local/qwen4-iq3-trial"
QUASAR = "90074ab903cc252cd374161c9c84efedb1d53e80d83be6fc71c6e60dac8c397c"
OPTIONS = {"temperature": 1.0, "top_k": 20, "top_p": 0.95, "reasoning_effort": "high"}
FOLDER = "qwen-00001-of-00002.gguf"
JOBS = {
    "context_lab.py": """Fix grade() in context_lab.py. It must accept exactly one strict JSON object matching expected recursively, including types (1, 1.0 and true differ), ignoring object order. Reject duplicate keys at any depth, NaN, Infinity, non-object roots and malformed/non-string replies without raising. Preserve the existing accept_fence option (bare JSON always allowed, a single whole JSON or unlabelled code fence only when enabled).""",
    "m5pro_arena.py": """In m5pro_arena.py, replace the weak substring recall test with a new module-level recall(text) -> bool and call it when setting recall_ok. Accept the first JSON object at the start after whitespace, optionally wrapped in a json code fence. A prose summary may follow. Require magic_hex string 0x5157454E (case-insensitive), backoff number 3.5 and quorum integer 5. Order and extra fields do not matter. Reject duplicate keys, missing, malformed or mistyped values and prose-only answers without raising.""",
}


def checks(filename, functions):
    if filename == "frame_decoder.py":
        # The historical test escaped both multibyte characters. Force every split.
        def frame(obj):
            body = json.dumps(obj, ensure_ascii=False).encode()
            return f"Content-Length: {len(body)}\r\n\r\n".encode() + body

        first, last = {"msg": "héllo🚀"}, {"ok": 42}
        stream = frame(first) + b"Content-Length: x\r\n\r\n" + frame(last)
        decoder = functions["FrameDecoder"]()
        output = []
        for byte in stream:
            output.extend(decoder.feed(bytes([byte])))
        yield output == [first, last]
    elif filename == "context_lab.py":
        grade = functions["grade"]
        data = {"a": [{"v": 1}], "b": None}
        raw = '{"b":null, "a":[{"v":1}]}'
        yield grade(raw, data)
        for tag in ("json", ""):
            fenced = f"```{tag}\n{raw}\n```"
            yield grade(fenced, data, accept_fence=True)
            yield not grade(fenced, data)
            yield not grade(fenced + " notes", data, accept_fence=True)
        for item in ("true", "1.0", '"1"', '0,"v":1', "NaN", "2"):
            yield not grade(raw.replace(":1", ":" + item), data)
        yield not grade('{"k":Infinity}', {"k": float("inf")})
        yield not grade("[1]", [1])
        yield not grade(None, data)
        yield grade('{"x":false}', {"x": False}, accept_fence=True)
    else:
        recall = functions["recall"]
        raw = '{"backoff":3.5,"quorum":5,"magic_hex":"0x5157454E"}'
        yield recall(raw)
        yield recall("  " + raw.lower() + "\nSummary.")
        yield recall(f"```json\n{raw}\n```\nSummary.")
        yield recall('{"extra":"a}b",' + raw[1:])
        for bad in (
            '"quorum":4',
            '"quorum":5.0',
            '"quorum":"5"',
            '"quorum":2,"quorum":5',
            '"other":5',
        ):
            yield not recall(raw.replace('"quorum":5', bad) + " 5")
        yield not recall(raw.replace("3.5", '"3.5"'))
        yield not recall(raw.replace("4E", "4F"))
        yield not recall("summary " + raw)
        yield not recall(raw[:-1])
        yield not recall(None)
        yield bool(
            re.search(r"recall_ok\s*=\s*recall\(\s*txt\s*\)", functions["_source"])
        )


def grade_worker(filename):
    # Like arena.grade_worker: no tools or network inside the submission.
    code = sys.stdin.read()
    stdlib = Path(sysconfig.get_path("stdlib")).resolve()
    policy = f'''(version 1)(deny default)(allow sysctl-read)
    (allow file-read* (subpath "{stdlib}") (subpath "/usr/lib") (subpath "/System/Library/Frameworks"))'''
    resource.setrlimit(resource.RLIMIT_CPU, (4, 5))
    lib = ctypes.CDLL("/usr/lib/libsandbox.1.dylib")
    if lib.sandbox_init(policy.encode(), 0, ctypes.byref(ctypes.c_char_p())):
        raise RuntimeError("Sandbox unavailable")
    ns = {"__name__": "candidate", "_source": code}
    results = []
    try:
        exec(code, ns)  # noqa: S102 - isolated grader, after sandbox_init
        results.extend(checks(filename, ns))
    except (Exception, SystemExit) as error:  # noqa: BLE001 - submitted code may raise arbitrary errors
        print(type(error).__name__, file=sys.stderr)
    print(json.dumps([r is True for r in results]))


def grade(filename, code):
    try:
        result = sp.run(
            [sys.executable, "-ISB", __file__, "--grade", filename],
            cwd="/",
            input=code,
            capture_output=True,
            env={"PATH": "/usr/bin:/bin"},
            timeout=10,
            check=True,
        )
        verdicts = json.loads(result.stdout)
        return (
            verdicts
            if isinstance(verdicts, list) and all(type(x) is bool for x in verdicts)
            else []
        )
    except (sp.TimeoutExpired, ValueError):
        return []


def environment(home):
    home.mkdir(exist_ok=True)
    env = {
        "PATH": os.environ["PATH"],
        "HOME": str(home),
        "LANG": "en_US.UTF-8",
        "HF_HUB_OFFLINE": "1",
        "HF_HUB_DISABLE_TELEMETRY": "1",
        "PYTHONDONTWRITEBYTECODE": "1",
        "SPLASH_DATA_DIR": str(home / "data"),
    }
    for key in ("CONFIG", "DATA", "CACHE", "STATE"):
        env[f"XDG_{key}_HOME"] = str(home / key)
    (home / "tmp").mkdir(exist_ok=True)
    env["TMPDIR"] = str(home / "tmp")
    return env


def prepare(root, arm):
    folder = root / arm
    command = [
        ENGINE / "python/bin/python3",
        "-sB",
        "-m",
        "install.local",
        folder,
        "--draft-model",
        root / "draft",
        "--language-only",
    ]
    if not (folder / FOLDER).is_file():
        raise FileNotFoundError(folder / FOLDER)
    assembly = Path(
        sp.check_output(
            command, cwd=ENGINE, env=environment(root / "home"), text=True
        ).strip()
    )
    assert assembly.resolve().is_relative_to(root / "home")
    record = json.loads((assembly / "model.json").read_text())
    assert record["model"] == str(folder) and record["vision_format"] == "none"
    identities = {k: v["digest"] for k, v in record["files"].items()}
    baseline = json.loads((HERE / "results/2026-12-11/weights.json").read_text())
    first, table = baseline["candidates"][0]["target_files"].values()
    expected = {
        "target/" + FOLDER: first["sha256"] if arm == "a" else QUASAR,
        "target/" + FOLDER.replace("00001", "00002"): table["sha256"],
        "draft/model.safetensors": baseline["draft"]["sha256"],
    }
    for k, digest in expected.items():
        assert identities[k] == digest and (assembly / k).resolve().is_relative_to(root)
    print("Prepared", arm, identities["target/" + FOLDER][:12])
    return identities


def guard_profile():
    home = Path.home()
    protected = (
        "Local-AI-Lab",
        ".config/opencode",
        ".local/share/opencode",
        ".cache/huggingface",
        "Library/Application Support/Splash",
    )
    denied = " ".join(f'(subpath "{home / p}")' for p in protected)
    return f"""(version 1)(allow default)
    (deny network-outbound (remote tcp "*:*") (remote udp "*:*"))
    (allow network-outbound (remote tcp "localhost:*"))
    (deny file-read* file-write* {denied})"""


def api(port, key, path, body=None):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=600 if body else 5)
    try:
        conn.request(
            "POST" if body else "GET",
            path,
            json.dumps(body) if body else None,
            {"Content-Type": "application/json", "Authorization": "Bearer " + key},
        )
        response = conn.getresponse()
        data = response.read()
        if response.status != 200:
            raise RuntimeError((response.status, data[:220]))
        return json.loads(data)
    finally:
        conn.close()


def footprint(pid):
    # Darwin rusage_info_v0: 16-byte UUID, seven uint64 fields, physical footprint.
    lib = ctypes.CDLL("/usr/lib/libproc.dylib")
    parents = {}
    for row in sp.check_output(["ps", "-axo", "pid=,ppid="], text=True).splitlines():
        child, parent = map(int, row.split())
        parents.setdefault(parent, []).append(child)
    group = [pid]
    total = 0
    for child in group:
        group.extend(parents.get(child, []))
        info = (ctypes.c_uint64 * 12)()
        if lib.proc_pid_rusage(child, 0, ctypes.byref(info)) == 0:
            total += info[9]
    return total


@contextmanager
def server(root, arm, out, stats):
    if not available():
        raise RuntimeError("Power, pressure or port guard")
    port = 8001
    key = secrets.token_hex(24)
    cmd = [
        "sandbox-exec",
        "-p",
        guard_profile(),
        shutil.which("splash"),
        "serve",
        "--model-dir",
        root / arm,
        "--draft-model",
        root / "draft",
        "--offline",
        "--language-only",
        "--model",
        NAME,
        "--host",
        "127.0.0.1",
        "--port",
        str(port),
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
    env = environment(root / "home")
    env["SPLASH_API_KEY"] = key
    started = time.monotonic()
    stats.update(peak_bytes=0, samples=0, swap_start_mb=arena.get_swap_mb())
    with (out / "splash.log").open("x") as log:
        p = sp.Popen(
            cmd, cwd=root, env=env, stdin=sp.DEVNULL, stdout=log, stderr=sp.STDOUT
        )
    stop = threading.Event()

    def monitor():
        while not stop.wait(2):
            try:
                stats["samples"] += 1
                stats["peak_bytes"] = max(stats["peak_bytes"], footprint(p.pid))
                if (
                    sp.check_output(
                        ["sysctl", "-n", "kern.memorystatus_vm_pressure_level"]
                    ).strip()
                    == b"1"
                    and b"AC Power" in sp.check_output(["pmset", "-g", "batt"])
                    and time.monotonic() - started < 2400
                ):
                    continue
            except Exception as error:  # noqa: BLE001 - any monitor failure stops this server
                stats["monitor_error"] = type(error).__name__
            stats["guard_stop"] = True
            p.terminate()
            return

    watcher = threading.Thread(target=monitor, daemon=True)
    watcher.start()
    try:
        for _ in range(120):
            if p.poll() is not None:
                raise RuntimeError("Server exited at startup")
            try:
                if api(port, key, "/ready")["status"] == "ready":
                    break
            except (OSError, RuntimeError):
                pass
            time.sleep(1)
        else:
            raise TimeoutError("Startup")
        m = api(port, key, "/v1/models")["data"][0]
        assert m["id"] == NAME and not m["vision"] and p.poll() is None
        status = api(port, key, "/status")
        (out / "status.json").write_text(json.dumps(status))
        assert status["memory_pressure"] == "normal" and not status["active_requests"]
        assert status["maximum_context_tokens"] == 131072
        assert status["identity"]["kv"]["format"] == "int8"
        assert status["streamed_table"]["table_bytes"] == 40960917504
        assert status["draft_context"]["target_prefill_rows"] > 0
        stats["target_id"] = status["identity"]["kv"]["target_model_sha256"]
        stats["startup_s"] = round(time.monotonic() - started, 2)
        yield port, key
    finally:
        stop.set()
        watcher.join()
        if p.poll() is None:
            p.terminate()
        try:
            p.wait(timeout=40)
        except sp.TimeoutExpired:
            p.kill()
            p.wait()
        stats["swap_end_mb"] = arena.get_swap_mb()
        (out / "resources.json").write_text(json.dumps(stats))


def solve(port, key, folder, source, filename):
    folder.mkdir()
    work = folder / "case"
    sp.run(
        [
            "git",
            "worktree",
            "add",
            "--quiet",
            "--detach",
            "--no-checkout",
            work,
            SOURCE,
        ],
        cwd=source,
        check=True,
    )
    sp.run(
        [
            "git",
            "restore",
            "--source=" + SOURCE,
            "--staged",
            "--worktree",
            "--",
            filename,
        ],
        cwd=work,
        check=True,
    )
    cfg = cli.config(f"http://127.0.0.1:{port}/v1", False, None)
    provider = cfg["providers"]["splash"]
    provider["models"] = {NAME: provider["models"][cli.MODEL]}
    provider["models"][NAME]["variants"][0]["body"].update(OPTIONS)
    provider["settings"]["apiKey"] = key
    cfg["model"] = "splash/" + NAME
    cfg["policies"].extend(
        cli.rule("tool.use", f"{t}:*", "allow")
        for t in ["edit", "write", "patch", "apply_patch"]
    )
    cfg["permissions"].append(cli.rule("edit", filename, "allow"))
    cfg["permissions"].extend(
        [
            cli.rule("read"),
            cli.rule("read", filename, "allow"),
            cli.rule("external_directory"),
        ]
    )
    settings = work / "opencode.json"
    settings.write_text(json.dumps(cfg))
    prompt = (
        JOBS[filename]
        + " Read the file, then edit it in place. No shell or other files. Finish with one sentence. Tests run externally."
    )
    start = time.monotonic()
    try:
        result = sp.run(
            [
                "sandbox-exec",
                "-p",
                guard_profile(),
                shutil.which("opencode"),
                "run",
                "--standalone",
                "--format",
                "json",
                "--title",
                "IQ3 synthetic maintenance",
                "-m",
                cfg["model"] + "#high",
                prompt,
            ],
            cwd=work,
            env=environment(folder),
            check=False,
            text=True,
            capture_output=True,
            timeout=420,
        )
    except sp.TimeoutExpired as exc:
        result = sp.CompletedProcess(
            [], 124, (exc.stdout or b"").decode(errors="replace"), "timeout"
        )
    finally:
        settings.unlink(missing_ok=True)
    events = [
        json.loads(s)
        for s in result.stdout.splitlines()
        if s.startswith("{") and s.endswith("}")
    ]
    tools = [e["part"] for e in events if e["type"] == "tool_use"]
    actions = []
    for part in tools:
        state = part["state"]
        args = state.get("input", {})
        target = args.get("filePath", args.get("path", ""))
        actions.append(
            {
                "tool": part["tool"],
                "status": state.get("status"),
                "target": isinstance(target, str)
                and bool(target)
                and (work / target).resolve() == work / filename,
            }
        )
    if not tools:
        (folder / "cli-error.log").write_text(result.stderr + result.stdout[-1000:])
    edited = work / filename
    verdicts = (
        grade(filename, edited.read_bytes())
        if edited.is_file() and not edited.is_symlink()
        else []
    )
    return {
        "task": filename,
        "exit": result.returncode,
        "actions": actions,
        "passed": sum(verdicts),
        "correct": result.returncode == 0
        and len(verdicts) == (17 if filename == "context_lab.py" else 15)
        and all(verdicts),
        "wall_s": round(time.monotonic() - start, 2),
    }


def complete(port, key, msgs, limit, **options):
    start = time.monotonic()
    r = api(
        port,
        key,
        "/v1/chat/completions",
        dict(model=NAME, messages=msgs, max_tokens=limit, **OPTIONS, **options),
    )
    choice = r["choices"][0]
    stats = {
        "input": r["usage"]["prompt_tokens"],
        "output": r["usage"]["completion_tokens"],
        "wall_s": round(time.monotonic() - start, 2),
        "finish": choice["finish_reason"],
    }
    return choice["message"], stats


def fixtures(port, key):
    for name, path, text in [
        ("Task_A_RateLimiter", "rate_limiter.py", arena.TASK_A_SOURCE),
        ("Task_B_FrameDecoder", "frame_decoder.py", arena.TASK_B_SOURCE),
    ]:
        msgs = [
            {
                "role": "system",
                "content": f"You are a coding agent. First call `read_file` on `{path}`, then fix all bugs listed in comments and call `write_patch` on `{path}`.",
            },
            {
                "role": "user",
                "content": f"Please inspect `{path}` and submit the complete fixed implementation via `write_patch`.",
            },
        ]
        row = {"task": name, "turns": [], "correct": False}
        for action in ("read_file", "write_patch"):
            m, t = complete(
                port, key, msgs, 8192, tools=arena.TOOLS, tool_choice="auto"
            )
            row["turns"].append(t)
            calls = m.get("tool_calls") or []
            if len(calls) != 1 or calls[0]["function"]["name"] != action:
                break
            try:
                args = json.loads(calls[0]["function"]["arguments"])
            except (TypeError, ValueError):
                break
            if not isinstance(args, dict) or args.get("path") != path:
                break
            if action == "read_file" and set(args) == {"path"}:
                msgs.extend(
                    [
                        m,
                        {
                            "role": "tool",
                            "tool_call_id": calls[0]["id"],
                            "content": text,
                        },
                    ]
                )
            elif (
                action == "write_patch"
                and set(args) == {"path", "code"}
                and isinstance(args["code"], str)
            ):
                row["tools_ok"] = True
                row["correct"] = arena.grade_submission(name, args["code"])
                if path == "frame_decoder.py":
                    row["historical"] = row["correct"]
                    row["utf8"] = grade(path, args["code"].encode()) == [True]
                    row["correct"] = row["historical"] and row["utf8"]
            else:
                break
        yield row


def answer_matches(reply, truth):
    try:
        actual = json.loads(reply)
    except ValueError:
        return False
    return actual == truth and type(actual["days"]) == type(truth["days"])


def evidence(port, key, seed):
    for n, case in [(425, "missing"), (2630, "implicit")]:
        records, q, truth = context_lab.archive(n, seed, case)
        text = "\n".join(f"[{k}] {v}" for k, v in records.items())
        instruction = 'Return only JSON {"days":integer or null,"decision":"ID","schedule":"ID" or null}. Use the governing approved decision and applicable binding schedule IDs without brackets. If the schedule is missing retain the decision ID but use null for days and schedule. Ignore proposals.'
        msgs = [{"role": "user", "content": f"{text}\n{q} {instruction}"}]
        for i in range(2):
            if i:
                days = 41 + seed % 23
                amendment = f"[R81] Signed replacement supersedes [{truth['decision']}]. New controlling schedule [S42]. [S42] Signed: {days} calendar days, including 4 processing days. [P73] Later draft proposes 7 days. Not approved."
                msgs.append(
                    {
                        "role": "user",
                        "content": f"Update for that same project: {amendment}\n{q} {instruction}",
                    }
                )
                truth = {"days": days, "decision": "R81", "schedule": "S42"}
            m, t = complete(port, key, msgs, 4096)
            msgs.append(m)
            reply = m.get("content") or ""
            fence = re.fullmatch(r"\s*```(?:json)?\s*\n(.*?)\n```\s*", reply, re.DOTALL)
            yield dict(
                task=case + ("-update" if i else ""),
                seed=seed,
                **t,
                reply=reply,
                expected=truth,
                fenced_match=bool(fence)
                and t["finish"] == "stop"
                and answer_matches(fence[1], truth),
                correct=t["finish"] == "stop" and answer_matches(reply, truth),
            )


def main():
    if not __debug__:
        raise RuntimeError("Python assertions must be enabled for preflight")
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--check", action="store_true")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--smoke", action="store_true")
    modes.add_argument("--evidence-only", action="store_true")
    args = parser.parse_args()
    os.umask(0o077)
    root = args.root.resolve(strict=True)
    assert root != Path.home() and root.stat().st_mode & 0o077 == 0
    assert sp.check_output(["splash", "--version"]).strip() == b"Splash 1.8.0"
    assert sp.check_output(["opencode", "--version"]).strip() == b"opencode v2.5.1"
    arms = "a" if args.smoke else "ab"
    identities = {arm: prepare(root, arm) for arm in arms}
    if len(arms) == 2:
        first = identities["a"]
        second = identities["b"]
        assert set(first) == set(second)
        assert [k for k in first if first[k] != second[k]] == ["target/" + FOLDER]
    if args.check:
        return
    out = Path(tempfile.mkdtemp(prefix="pair-", dir=root))
    print("Run:", out)
    source = out / "source"
    if not args.evidence_only:
        sp.run(
            ["git", "clone", "--quiet", "--no-local", "--no-checkout", HERE, source],
            check=True,
        )
    (out / "identities.json").write_text(json.dumps(identities, indent=2))
    targets = {}
    for i, arm in enumerate("a" if args.smoke else "abba"):
        folder = out / f"{i + 1}{arm}"
        folder.mkdir()
        stats = {}
        with (
            server(root, arm, folder, stats) as (port, key),
            (folder / "scores.jsonl").open("x") as scores,
        ):

            def save(row, label=folder.name, stream=scores):
                print(json.dumps(row), file=stream, flush=True)
                print(label, row["task"], row["correct"], row.get("wall_s", ""))

            assert targets.setdefault(arm, stats["target_id"]) == stats["target_id"]
            assert len(set(targets.values())) == len(targets)
            if not args.evidence_only:
                for name in JOBS:
                    row = solve(port, key, folder / name[:-3], source, name)
                    save(row)
                    if not row["actions"] and row["exit"] not in (0, 124):
                        raise RuntimeError("No CLI tools; inspect local diagnostics")
                    if args.smoke:
                        break
            if not args.smoke:
                if not args.evidence_only:
                    for row in fixtures(port, key):
                        save(row)
                for row in evidence(port, key, 15120 + i // 2):
                    save(row)
        if stats.get("guard_stop") or not stats["peak_bytes"]:
            raise RuntimeError("Resource check failed")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--grade"]:
        grade_worker(sys.argv[2])
    else:
        main()
