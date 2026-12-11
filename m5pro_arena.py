#!/usr/bin/env python3
"""
m5pro_arena.py — 24 GB M5 Pro Local-LLM Adjudication Harness
Replays the December 2026 prompts and original scoring rules. The warm
client timer measures the whole response; server logs separately record TTFT.
See README.md for limitations of the original substring and coding checks.
"""

import ctypes
import json
import os
from pathlib import Path
import re
import resource
import subprocess
import sys
import sysconfig
import time
import urllib.request

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
LABEL = sys.argv[2] if len(sys.argv) > 2 else "candidate"


def http_get(path):
    try:
        with urllib.request.urlopen(f"{URL}{path}", timeout=15) as r:
            return json.loads(r.read().decode())
    except Exception:
        return {}


def http_post(path, payload):
    req = urllib.request.Request(
        f"{URL}{path}",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    t0 = time.monotonic()
    with urllib.request.urlopen(req, timeout=900) as r:
        data = json.loads(r.read().decode())
    return data, time.monotonic() - t0


def get_swap_mb():
    out = subprocess.check_output(["sysctl", "-n", "vm.swapusage"]).decode()
    return float(out.split("used = ")[1].split("M")[0])


def build_context_corpus(target_tokens: int) -> str:
    # Exact token measurement in Qwen4 tokenizer: this block is 62 tokens.
    block = (
        "def _shard_router_tick(node_id: int, term: int, lease_ms: int) -> dict:\n"
        "    return {'node': node_id, 'term': term, 'valid': lease_ms > 150, 'mask': (node_id << 4) ^ term}\n"
    )
    n_blocks = max(10, target_tokens // 62)
    chunks = [block] * n_blocks
    # Plant 3 architecture constraints at 15%, 50%, 85% depth
    chunks[int(n_blocks * 0.15)] = (
        "# ARCH_RULE_1: The frame header magic constant MUST be 0x5157454E.\n"
    )
    chunks[int(n_blocks * 0.50)] = (
        "# ARCH_RULE_2: The retry backoff multiplier MUST be exactly 3.5.\n"
    )
    chunks[int(n_blocks * 0.85)] = (
        "# ARCH_RULE_3: The fallback quorum threshold MUST be 5.\n"
    )
    return "".join(chunks)


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a file from the repository.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Relative file path"}
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_patch",
            "description": "Write complete Python code to a file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Target file path"},
                    "code": {
                        "type": "string",
                        "description": "Complete Python source code",
                    },
                },
                "required": ["path", "code"],
            },
        },
    },
]

TASK_A_SOURCE = """class SlidingWindowRateLimiter:
    def __init__(self, limit: int, window_sec: float):
        self.limit = limit
        self.window_sec = window_sec
        self.events = {}

    def allow(self, key: str, now: float, cost: int = 1) -> bool:
        # Fix all 4 bugs:
        # 1. Raise ValueError if cost <= 0; if cost > self.limit, return False without mutating state.
        # 2. Events at (effective_now - window_sec) are expired (keep only timestamp > cutoff).
        # 3. Clock rollback: if `now` < newest recorded timestamp for `key`, clamp effective_now to newest timestamp.
        # 4. Track `cost` weight per event instead of assuming cost=1.
        q = self.events.setdefault(key, [])
        cutoff = now - self.window_sec
        self.events[key] = [t for t in q if t >= cutoff]
        if len(self.events[key]) + cost <= self.limit:
            self.events[key].append(now)
            return True
        return False
"""

TASK_B_SOURCE = '''class FrameDecoder:
    """ Incremental byte-stream decoder for `Content-Length: <N>\\r\\n\\r\\n<UTF8-JSON-payload>` frames. """
    def __init__(self):
        self.buf = b""

    def feed(self, chunk: bytes) -> list[dict]:
        # Fix all 3 bugs:
        # 1. `N` in Content-Length is byte length of the UTF-8 payload, NOT character length (multi-byte UTF-8 splits across chunks).
        # 2. If a header has a negative or non-integer Content-Length, discard up to the next `\\r\\n\\r\\n` and continue parsing later frames.
        # 3. If the JSON body of a complete frame is invalid JSON, skip that frame and continue decoding remaining frames in buffer.
        pass
'''


def test_task_a(code: str) -> bool:
    ns = {}
    exec(code, ns)
    RL = ns["SlidingWindowRateLimiter"]
    rl = RL(limit=5, window_sec=10.0)
    assert rl.allow("u1", 100.0, cost=3) is True
    assert rl.allow("u1", 105.0, cost=3) is False
    assert rl.allow("u1", 105.0, cost=2) is True
    assert rl.allow("u1", 110.0, cost=3) is True
    assert rl.allow("u1", 108.0, cost=1) is False
    try:
        rl.allow("u1", 110.0, cost=0)
        return False
    except ValueError:
        return True


def test_task_b(code: str) -> bool:
    ns = {}
    exec(code, ns)
    FD = ns["FrameDecoder"]
    fd = FD()
    body1 = json.dumps({"msg": "héllo🚀"}).encode("utf-8")
    frame1 = f"Content-Length: {len(body1)}\r\n\r\n".encode("ascii") + body1
    bad_hdr = b"Content-Length: -5\r\n\r\n"
    bad_json = b"Content-Length: 4\r\n\r\n{bad"
    body2 = json.dumps({"ok": 42}).encode("utf-8")
    frame2 = f"Content-Length: {len(body2)}\r\n\r\n".encode("ascii") + body2
    stream = frame1 + bad_hdr + bad_json + frame2
    # Original fixture: default ensure_ascii escapes the non-ASCII characters.
    # These slices split headers and bodies, not actual multibyte UTF-8.
    out = []
    for i in range(0, len(stream), 7):
        out.extend(fd.feed(stream[i : i + 7]))
    return out == [{"msg": "héllo🚀"}, {"ok": 42}]


def count_rederivation_loops(thinking_text: str) -> int:
    patterns = [
        r"\bActually,\s*wait\b",
        r"\bWait,\s*let me reconsider\b",
        r"\bHold on,\s*let's re-evaluate\b",
    ]
    return sum(len(re.findall(p, thinking_text, flags=re.IGNORECASE)) for p in patterns)


def grade_worker(task, verdict_fd):
    """Run only in a fresh process; refuse to execute submissions if setup fails."""
    check = {"Task_A_RateLimiter": test_task_a, "Task_B_FrameDecoder": test_task_b}[
        task
    ]
    code = sys.stdin.read()
    stdlib = str(Path(sysconfig.get_path("stdlib")).resolve())
    profile = (
        "(version 1)(deny default)(allow sysctl-read)"
        f"(allow file-read* (subpath {json.dumps(stdlib)}) "
        '(subpath "/usr/lib") (subpath "/System/Library/Frameworks"))'
    )
    library = ctypes.CDLL("/usr/lib/libsandbox.1.dylib")
    error = ctypes.c_char_p()
    resource.setrlimit(resource.RLIMIT_CPU, (5, 6))
    if library.sandbox_init(profile.encode(), 0, ctypes.byref(error)) != 0:
        raise RuntimeError(f"Cannot activate macOS sandbox: {error.value!r}")
    try:
        passed = check(code)
    except (Exception, SystemExit):
        passed = False
    os.write(verdict_fd, b"P" if passed else b"F")
    return 0


def grade_submission(task, code):
    reader, writer = os.pipe()
    with os.fdopen(reader, "rb") as verdict:
        with os.fdopen(writer, "wb") as output:
            command = [
                sys.executable,
                "-I",
                "-S",
                "-B",
                str(Path(__file__).resolve()),
                "--grade",
                task,
                str(output.fileno()),
            ]
            try:
                completed = subprocess.run(
                    command,
                    input=code,
                    text=True,
                    cwd="/",
                    env={"PATH": "/usr/bin:/bin"},
                    pass_fds=(output.fileno(),),
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    timeout=12,
                )
            except subprocess.TimeoutExpired:
                return False
        if completed.returncode != 0:
            raise RuntimeError(
                f"Grading worker exited with {completed.returncode}; no score recorded."
            )
        # A clean exit before the fixture returns produces no verdict.
        return verdict.read(2) == b"P"


def main():
    models = http_get("/v1/models").get("data", [])
    if len(models) != 1:
        raise RuntimeError("Expected one locally served Splash model.")
    model_id = models[0]["id"]
    if len(sys.argv) > 3 and model_id != sys.argv[3]:
        raise RuntimeError(f"Expected {sys.argv[3]}, server reports {model_id}")
    swap_start = get_swap_mb()

    report = {
        "label": LABEL,
        "model": model_id,
        "swap_start_mb": swap_start,
        "sweeps": [],
        "agent_tasks": {},
        "xhigh_stress": {},
    }
    print(f"=== M5 Pro Arena: {LABEL} ({model_id}) ===")

    # 1. Context Sweep: 2K, 48K, 96K + Warm 96K follow-up
    for depth in (2048, 49152, 98304):
        corpus = build_context_corpus(depth)
        msgs = [
            {
                "role": "user",
                "content": f"{corpus}\n\nReturn a JSON object with keys `magic_hex`, `backoff`, and `quorum` from ARCH_RULE_1..3, then write a 150-word summary of the shard lease logic.",
            }
        ]
        resp, wall = http_post(
            "/v1/chat/completions",
            {
                "model": model_id,
                "messages": msgs,
                "reasoning_effort": "low",
                "temperature": 0.6,
                "top_p": 0.95,
                "top_k": 20,
                "max_tokens": 512,
            },
        )
        c = resp["choices"][0]
        u = resp.get("usage", {})
        t = resp.get("timings", {})
        txt = c["message"].get("content") or ""
        recall_ok = "0x5157454E" in txt and "3.5" in txt and "5" in txt
        dec_tps = t.get("predicted_per_second") or (
            u.get("completion_tokens", 0) / max(wall, 0.01)
        )
        pref_tps = t.get("prompt_per_second") or 0.0
        row = {
            "target_depth": depth,
            "prompt_tokens": u.get("prompt_tokens"),
            "completion_tokens": u.get("completion_tokens"),
            "prefill_tok_s": round(pref_tps, 1),
            "decode_tok_s": round(dec_tps, 1),
            "wall_s": round(wall, 2),
            "needle_3of3": recall_ok,
        }
        report["sweeps"].append(row)
        print(
            f"[Sweep {depth // 1024}K] prompt={row['prompt_tokens']} | prefill={row['prefill_tok_s']} tok/s | decode={row['decode_tok_s']} tok/s | 3/3_needles={recall_ok} | wall={row['wall_s']}s"
        )

        if depth == 98304:
            # Warm Turn-2 follow-up at 96K
            msgs.append(c["message"])
            msgs.append(
                {
                    "role": "user",
                    "content": "Now write a concise Python dataclass `ArchConfig` holding those exact 3 constants with type annotations.",
                }
            )
            resp2, wall2 = http_post(
                "/v1/chat/completions",
                {
                    "model": model_id,
                    "messages": msgs,
                    "reasoning_effort": "low",
                    "temperature": 0.0,
                    "max_tokens": 256,
                },
            )
            t2 = resp2.get("timings", {})
            print(
                f"[Warm 96K Follow-Up] wall={wall2:.2f}s | decode={t2.get('predicted_per_second', 0):.1f} tok/s | cached_tokens={t2.get('cache_n', 'n/a')}"
            )
            report["warm_96k_followup"] = {
                "wall_s": round(wall2, 2),
                "decode_tok_s": t2.get("predicted_per_second"),
                "cache_n": t2.get("cache_n"),
            }

    # 2. Multi-Turn Agent Tool-Use Tasks (Task A & Task B)
    for task_name, fname, src in [
        ("Task_A_RateLimiter", "rate_limiter.py", TASK_A_SOURCE),
        ("Task_B_FrameDecoder", "frame_decoder.py", TASK_B_SOURCE),
    ]:
        msgs = [
            {
                "role": "system",
                "content": f"You are a coding agent. First call `read_file` on `{fname}`, then fix all bugs listed in comments and call `write_patch` on `{fname}`.",
            },
            {
                "role": "user",
                "content": f"Please inspect `{fname}` and submit the complete fixed implementation via `write_patch`.",
            },
        ]
        mid_stops = 0
        tool_ok = True
        passed = False
        tps_list = []

        for turn in (1, 2):
            resp, wall = http_post(
                "/v1/chat/completions",
                {
                    "model": model_id,
                    "messages": msgs,
                    "tools": TOOLS,
                    "tool_choice": "auto",
                    "reasoning_effort": "high",
                    "temperature": 1.0,
                    "top_p": 0.95,
                    "top_k": 20,
                    "max_tokens": 16384,
                },
            )
            c = resp["choices"][0]
            m = c["message"]
            t = resp.get("timings", {})
            u = resp.get("usage", {})
            tcalls = m.get("tool_calls") or []
            content = m.get("content") or ""
            finish = c.get("finish_reason")
            tps = t.get("predicted_per_second") or (
                u.get("completion_tokens", 0) / max(wall, 0.01)
            )
            tps_list.append(round(tps, 1))

            if finish == "stop" and content.strip() == "" and len(tcalls) == 0:
                mid_stops += 1

            msgs.append(m)
            if turn == 1:
                if not tcalls or tcalls[0]["function"]["name"] != "read_file":
                    tool_ok = False
                    break
                msgs.append(
                    {"role": "tool", "tool_call_id": tcalls[0]["id"], "content": src}
                )
            elif turn == 2:
                if not tcalls or tcalls[0]["function"]["name"] != "write_patch":
                    tool_ok = False
                    break
                try:
                    args = json.loads(tcalls[0]["function"]["arguments"])
                except (ValueError, TypeError):
                    args = None
                if not isinstance(args, dict) or not isinstance(args.get("code"), str):
                    tool_ok = False
                    break
                passed = grade_submission(task_name, args["code"])

        report["agent_tasks"][task_name] = {
            "tool_ok": tool_ok,
            "unit_test_passed": passed,
            "mid_thought_stops": mid_stops,
            "decode_tok_s": tps_list,
        }
        print(
            f"[{task_name}] tool_ok={tool_ok} | unit_test_passed={passed} | mid_stops={mid_stops} | tok/s={tps_list}"
        )

    # 3. xhigh Deep-Thinking Stability Stress Test
    resp_xh, wall_xh = http_post(
        "/v1/chat/completions",
        {
            "model": model_id,
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "Write a Python function `min_camera_cover_weighted(edges: list[tuple[int,int]], weights: list[int]) -> int` "
                        "for an unrooted tree of N=len(weights) nodes (0..N-1). Every node must be covered by a camera at itself or an adjacent node; "
                        "additionally, no two adjacent nodes may BOTH have cameras unless their combined weight is even. "
                        "Return the minimum total weight of cameras, or -1 if impossible. Handle N=1 and disconnected inputs gracefully."
                    ),
                }
            ],
            "reasoning_effort": "xhigh",
            "temperature": 1.0,
            "top_p": 0.95,
            "top_k": 20,
            "max_tokens": 24576,
        },
    )
    c_xh = resp_xh["choices"][0]
    m_xh = c_xh["message"]
    u_xh = resp_xh.get("usage", {})
    t_xh = resp_xh.get("timings", {})
    think_txt = m_xh.get("reasoning_content") or m_xh.get("reasoning") or ""
    ans_txt = m_xh.get("content") or ""
    loops = count_rederivation_loops(think_txt)
    xh_mid_stop = c_xh.get("finish_reason") == "stop" and ans_txt.strip() == ""
    report["xhigh_stress"] = {
        "finish_reason": c_xh.get("finish_reason"),
        "completion_tokens": u_xh.get("completion_tokens"),
        "reasoning_tokens": u_xh.get("completion_tokens_details", {}).get(
            "reasoning_tokens"
        ),
        "decode_tok_s": round(t_xh.get("predicted_per_second", 0), 1),
        "rederivation_pivots": loops,
        "mid_thought_stop": xh_mid_stop,
        "wall_s": round(wall_xh, 1),
    }
    print(
        f"[xhigh Stress] finish={c_xh.get('finish_reason')} | comp_tok={u_xh.get('completion_tokens')} | tok/s={report['xhigh_stress']['decode_tok_s']} | pivots={loops} | mid_stop={xh_mid_stop}"
    )

    swap_end = get_swap_mb()
    status_end = http_get("/status")
    report["swap_end_mb"] = swap_end
    report["swap_delta_mb"] = round(swap_end - swap_start, 1)
    report["status_memory_plan"] = status_end.get("memory_plan", {})

    with open(f"arena_{LABEL}.json", "w") as f:
        json.dump(report, f, indent=2)
    print(
        f"Saved full report to arena_{LABEL}.json (Swap delta: {report['swap_delta_mb']:+.1f} MB)\n"
    )


if __name__ == "__main__":
    if sys.argv[1:2] == ["--grade"]:
        sys.exit(grade_worker(sys.argv[2], int(sys.argv[3])))
    main()
