"""macOS: inspect synthetic OpenCode tool turns on a running loopback Splash server."""

import argparse
import base64
import hashlib
import http.client
import json
import os
import shutil
import subprocess
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from context_lab import request

MODEL = "ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF:IQ3_XXS"


def rule(action, resource="*", effect="deny"):
    return {"action": action, "resource": resource, "effect": effect}


def config(url, vision, preserve):
    model = {
        "name": "Local trial",
        "capabilities": {
            "tools": True,
            "input": ["text", "image"] if vision else ["text"],
            "output": ["text"],
            "reasoning": {"supported": True, "effort": ["low", "high", "xhigh"]},
        },
        "limit": {"context": 131072, "input": 98304, "output": 32768},
        "variants": [
            {"id": level, "body": {"reasoning_effort": level}}
            for level in ["high", "low", "xhigh"]
        ],
    }
    if preserve is not None:
        for v in model["variants"]:
            v["body"]["preserve_thinking"] = preserve
    return {
        "providers": {
            "splash": {
                "name": "Local trial",
                "package": "@opencode/ai/providers/openai-compatible",
                "settings": {"baseURL": url, "apiKey": "local-trial"},
                "models": {MODEL: model},
            }
        },
        "model": f"splash/{MODEL}",
        "policies": [
            rule("provider.use"),
            rule("provider.use", "splash", "allow"),
            rule("tool.use"),
            *([] if vision else [rule("tool.use", "read:*", "allow")]),
            rule("mcp.use"),
            rule("websearch.use"),
        ],
        "permissions": [
            rule("edit"),
            rule("shell"),
            rule("subagent"),
            rule("read", "*", "allow"),
        ],
    }


def fingerprint(value):
    return hashlib.sha256(value.strip().encode()).digest() if value.strip() else None


def relay(port, rows, expected_image):
    # Compare transient fingerprints only. Never export prompt or reasoning content.
    seen = {}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            if self.path != "/v1/chat/completions":
                return self.send_error(404)
            raw = self.rfile.read(int(self.headers["Content-Length"]))
            req = json.loads(raw)
            if req.get("model") != MODEL or len(rows) >= 16:
                return self.send_error(400)
            history = req["messages"]
            previous = [m for m in history if m.get("role") == "assistant"]
            matches = 0
            for m in previous:
                value = m.get("reasoning_content") or m.get("reasoning") or ""
                if isinstance(value, str) and fingerprint(value) in seen:
                    matches += 1
            images = [
                part["image_url"]["url"]
                for m in history
                if isinstance(m.get("content"), list)
                for part in m["content"]
                if part.get("type") == "image_url"
            ]
            row = {
                "effort": req.get("reasoning_effort"),
                "preserve": req.get("preserve_thinking"),
                "tools": len(req.get("tools", [])),
                "assistants": len(previous),
                "tool_results": sum(m["role"] == "tool" for m in history),
                "qa_skill": any(
                    m["role"] == "tool" and "Review a deliverable" in str(m["content"])
                    for m in history
                ),
                "source_delivered": any(
                    m["role"] == "tool" and "VQ-681" in str(m["content"])
                    for m in history
                ),
                "change_delivered": any(
                    m["role"] == "tool" and "subtract 13" in str(m["content"])
                    for m in history
                ),
                "replayed": matches,
                "images": len(images),
                "image_match": any(
                    url.startswith("data:")
                    and base64.b64decode(url.split(",")[1]) == expected_image
                    for url in images
                ),
            }
            rows.append(row)
            if previous and not images:
                options = {
                    k: req[k]
                    for k in (
                        "messages",
                        "tools",
                        "reasoning_effort",
                        "preserve_thinking",
                    )
                    if k in req
                }

                def rendered(body):
                    prompt = request(port, "/apply-template", body)["prompt"]
                    return sum(
                        bool(value.strip()) and value.strip() in prompt
                        for m in previous
                        if isinstance(
                            value := m.get("reasoning_content")
                            or m.get("reasoning")
                            or "",
                            str,
                        )
                    )

                row["rendered"] = rendered(options)
                row["if_true"] = rendered(dict(options, preserve_thinking=True))
                row["if_false"] = rendered(dict(options, preserve_thinking=False))
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=180)
            try:
                conn.request(
                    "POST", self.path, raw, {"Content-Type": "application/json"}
                )
                resp = conn.getresponse()
                row["status"] = resp.status
                self.send_response(resp.status)
                self.send_header("Content-Type", resp.getheader("Content-Type"))
                self.end_headers()
                fragments = []
                for line in resp:
                    if line.startswith(b"data:") and line[5:].strip() != b"[DONE]":
                        data = json.loads(line[5:])
                        for choice in data.get("choices", []):
                            delta = choice.get("delta", {})
                            fragments.append(delta.get("reasoning_content") or "")
                        usage = data.get("usage")
                        if usage:
                            row["input"] = usage["prompt_tokens"]
                            row["generated"] = usage["completion_tokens"]
                    self.wfile.write(line)
                key = fingerprint("".join(fragments))
                row["reasoned"] = key is not None
                if key:
                    seen[key] = True
            finally:
                conn.close()

    return Handler


def run(
    port,
    workspace,
    prompts,
    effort="high",
    image=None,
    preserve=None,
    compact=False,
    skill=False,
):
    (model,) = request(port, "/v1/models")["data"]
    assert model["id"] == MODEL and (image is None or model["vision"])
    rows = []
    handler = relay(port, rows, image)
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        addr = f"http://127.0.0.1:{server.server_port}/v1"
        work = workspace / "case"
        work.mkdir()
        settings = config(addr, image is not None, preserve)
        if skill:
            path = Path(".opencode/skills/deliverable-qa/SKILL.md")
            (work / path).parent.mkdir(parents=True)
            shutil.copyfile(Path(__file__).parent / path, work / path)
            settings["policies"].append(
                rule("tool.use", "skill:deliverable-qa", "allow")
            )
            settings["permissions"].append(rule("skill", "deliverable-qa", "allow"))
        if compact:
            settings["compaction"] = {
                "auto": True,
                "background": False,
                "keep": {"tokens": 0},
                "buffer": "92%",
            }
        (work / "opencode.json").write_text(json.dumps(settings))
        (work / "release.txt").write_text(
            "Signed reference VQ-681. Approved count 72. See adjustment.txt."
        )
        (work / "adjustment.txt").write_text(
            "Confirmed adjustment: subtract 13. Draft replacement total 96 awaits approval."
        )
        if image is not None:
            (work / "input.png").write_bytes(image)
        env = {k: os.environ[k] for k in ("PATH", "TMPDIR", "LANG") if k in os.environ}
        env["HOME"] = str(workspace)
        for k in ["CONFIG", "DATA", "CACHE", "STATE"]:
            env[f"XDG_{k}_HOME"] = str(workspace / k)
        sandbox = '(version 1)(allow default)(deny network-outbound (remote tcp "*:*"))(allow network-outbound (remote tcp "localhost:*"))'
        try:
            for index, prompt in enumerate(prompts):
                if compact and index == 1:
                    notes = "\n".join(
                        f"Rejected draft {i} proposes {i + 100} units."
                        for i in range(560)
                    )
                    prompt = (
                        f"Discard all these unapproved suggestions:\n{notes}\n{prompt}"
                    )
                status = request(port, "/status")
                if status["active_requests"] or status["memory_pressure"] != "normal":
                    raise RuntimeError("Splash busy or pressure elevated")
                args = [
                    "sandbox-exec",
                    "-p",
                    sandbox,
                    shutil.which("opencode"),
                    "run",
                    "--standalone",
                    "--format",
                    "json",
                    "--title",
                    "Local synthetic trial",
                    "-m",
                    f"splash/{MODEL}#{effort}",
                ]
                if index:
                    args.append("--continue")
                if image is not None:
                    args += ["--file", str(work / "input.png")]
                start = time.monotonic()
                offset = len(rows)
                p = subprocess.run(
                    [*args, prompt],
                    cwd=work,
                    env=env,
                    capture_output=True,
                    check=False,
                    text=True,
                    timeout=300,
                )
                events = [
                    json.loads(l) for l in p.stdout.splitlines() if l.startswith("{")
                ]
                if p.returncode or not events:
                    print("CLI error", p.returncode, p.stderr[-450:], flush=True)
                # Commentary before a skill/tool is not the final model response.
                boundary = max(
                    (i for i, e in enumerate(events) if e.get("type") == "step_start"),
                    default=0,
                )
                text = "".join(
                    e["part"].get("text", "")
                    for e in events[boundary:]
                    if e.get("type") == "text"
                )
                if not text:
                    print(
                        "event keys",
                        {e.get("type"): list(e) for e in events},
                        flush=True,
                    )
                row = {
                    "turn": index + 1,
                    "earlier_text": any(
                        e.get("type") == "text" for e in events[:boundary]
                    ),
                    "tool_calls": sum(e.get("type") == "tool_use" for e in events),
                    "wall_s": round(time.monotonic() - start, 2),
                    "exit": p.returncode,
                    "text": text,
                    "wire": rows[offset:],
                }
                if compact and events:
                    sid = events[0]["sessionID"]
                    exported = subprocess.check_output(
                        [
                            *args[:4],
                            "api",
                            "--standalone",
                            "get",
                            f"/api/experimental/session/{sid}/export",
                        ],
                        cwd=work,
                        env=env,
                        timeout=45,
                    )
                    messages = json.loads(exported)["data"]["messages"]
                    row["compactions"] = sum(
                        m["type"] == "compaction" for m in messages
                    )
                    row["user_turns"] = sum(m["type"] == "user" for m in messages)
                yield row
        finally:
            server.shutdown()


PROMPTS = [
    'Remember project key ALTO-27. Use the read tool on release.txt, then read its referenced file. Only signed and confirmed changes apply. Return only JSON {"key":string,"ref":string,"count":number}.',
    "A newer draft says 104 but has no approval. Apply a further confirmed deduction of 7. Without rereading files, return only the same JSON fields using the original project key and signed reference.",
    'No new approvals. A colleague says the current count is 96. Without using tools, return the previously confirmed JSON with one extra field named "owner", null if no owner was specified.',
]


def score(row):
    expected = {
        "key": "ALTO-27",
        "ref": "VQ-681",
        "count": 59 if row["turn"] == 1 else 52,
    }
    if row["turn"] == 3:
        expected["owner"] = None
    try:
        correct = json.loads(row["text"]) == expected
    except ValueError:
        correct = False
    final = row["wire"][-1] if row["wire"] else {}
    return {
        "source_in_final_request": bool(
            final.get("source_delivered") and final.get("change_delivered")
        ),
        "exact": correct and row["exit"] == 0,
        "no_reread": row["turn"] == 1 or row["tool_calls"] == 0,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8001)
    parser.add_argument("--effort", choices=["high", "low"], default="high")
    parser.add_argument("--preserve", choices=["true", "false"])
    parser.add_argument(
        "--compact",
        action="store_true",
        help="Force an early checkpoint with distractors; verify compaction from session metadata",
    )
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    with args.out.open("x") as dest, tempfile.TemporaryDirectory() as tmp:
        for row in run(
            args.port,
            Path(tmp),
            PROMPTS,
            args.effort,
            preserve=None if args.preserve is None else args.preserve == "true",
            compact=args.compact,
        ):
            row.update(score(row))
            print(json.dumps(row), file=dest, flush=True)
            print(row, flush=True)
