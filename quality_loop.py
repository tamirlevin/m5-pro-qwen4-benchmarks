"""One bounded, offline macOS regression pass. Never reuse or stop a user's server."""

import json
import subprocess as sp
import tempfile
import threading
import time
from contextlib import contextmanager
from pathlib import Path

from context_lab import request
from opencode_lab import MODEL, PROMPTS, run, score
from render_lab import inspect, render, review

PORT = 8001


def available():
    power = sp.check_output(["pmset", "-g", "batt"], text=True)
    pressure = sp.check_output(
        ["sysctl", "-n", "kern.memorystatus_vm_pressure_level"], text=True
    )
    return (
        "AC Power" in power
        and pressure.strip() == "1"
        and all(
            sp.run(
                ["lsof", "-nP", f"-iTCP:{port}", "-sTCP:LISTEN"],
                stdout=sp.DEVNULL,
                check=False,
            ).returncode
            == 1
            for port in (8000, PORT)
        )
    )


@contextmanager
def server(folder, vision):
    if not available():
        raise RuntimeError("Server present, on battery or memory pressure elevated")
    flags = (
        [
            "--revision",
            "5ad37d0645bfce69cab202c1077fad1243e25bed",
            "--draft-model",
            "incoai/Qwen4-35B-A3B-DFlash2",
            "--draft-revision",
            "c5a9152602aa9af9165e518f1df3aa09688217fe",
            "--max-image-pixels",
            "1048576",
        ]
        if vision
        else ["--language-only"]
    )
    command = [
        "splash",
        "serve",
        "--offline",
        "--model",
        MODEL,
        "--host",
        "127.0.0.1",
        "--port",
        str(PORT),
        "--kv-format",
        "int8",
        "--max-context",
        "128K",
        "--max-concurrent-requests",
        "1",
        "--strict-thinking",
        "--max-memory",
        "12G",
        *flags,
    ]
    stop = threading.Event()
    started = time.monotonic()
    name = "vision" if vision else "text"
    with (folder / f"{name}.log").open("x") as log:
        proc = sp.Popen(command, stdin=sp.DEVNULL, stdout=log, stderr=sp.STDOUT)

    def guard():
        while not stop.wait(1):
            try:
                pressure = sp.check_output(
                    ["sysctl", "-n", "kern.memorystatus_vm_pressure_level"],
                    timeout=5,
                    text=True,
                )
                if pressure.strip() == "1" and time.monotonic() - started < 480:
                    continue
            except (sp.SubprocessError, OSError):
                pass
            proc.terminate()
            return

    watcher = threading.Thread(target=guard, daemon=True)
    watcher.start()
    try:
        for _ in range(90):
            if proc.poll() is not None:
                raise RuntimeError(f"{name} server exited")
            try:
                if request(PORT, "/ready")["status"] == "ready":
                    break
            except (OSError, RuntimeError):
                pass
            time.sleep(1)
        else:
            raise TimeoutError("Startup")
        (model,) = request(PORT, "/v1/models")["data"]
        if model["id"] != MODEL or model["vision"] != vision or proc.poll() is not None:
            raise RuntimeError("Unexpected server")
        yield
    finally:
        stop.set()
        watcher.join()
        if proc.poll() is None:
            proc.terminate()
        proc.wait(timeout=60)


def main():
    if not available():
        print("Skipped: AC power, normal pressure and free ports 8000/8001 required")
        return
    Path("runs").mkdir(exist_ok=True)
    folder = Path(tempfile.mkdtemp(dir="runs", prefix="quality-"))
    print(folder, flush=True)
    render(folder / "assets")
    with server(folder, False), tempfile.TemporaryDirectory() as tmp:
        rows = list(run(PORT, Path(tmp), PROMPTS, compact=True))
        with (folder / "continuity.jsonl").open("x") as dest:
            for row in rows:
                row.update(score(row))
                print(json.dumps(row), file=dest)
    with server(folder, True):
        for task in (inspect, review):
            with (folder / f"{task.__name__}.jsonl").open("x") as dest:
                task(folder / "assets", PORT, dest)
    checks = assess(folder)
    (folder / "checks.json").write_text(json.dumps(checks, indent=2))
    print(checks)
    if not all(checks.values()):
        raise SystemExit(
            "Quality regression or incomplete evidence; inspect local results"
        )


def assess(folder):
    rows = list(map(json.loads, (folder / "continuity.jsonl").read_text().splitlines()))
    checks = {
        "source": rows[0]["source_in_final_request"],
        "replay": any(
            w["replayed"] > 0
            and w["replayed"] == w.get("rendered") == w.get("if_true")
            and w.get("if_false") == 0
            for w in rows[1]["wire"]
        ),
        "checkpoint": rows[-1]["compactions"] >= 1 and rows[-1]["user_turns"] == 3,
        "continuity": all(r["exact"] and r["no_reread"] for r in rows),
    }
    for name, count in [("inspect", 8), ("review", 4)]:
        cases = list(
            map(json.loads, (folder / f"{name}.jsonl").read_text().splitlines())
        )
        checks[name] = len(cases) == count and all(
            not r["exit"]
            and r["exact"]
            and r.get("skill") == r.get("loaded")
            and any(w["image_match"] for w in r["wire"])
            for r in cases
        )
    return checks


if __name__ == "__main__":
    main()
