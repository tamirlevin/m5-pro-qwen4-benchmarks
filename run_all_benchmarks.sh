#!/usr/bin/env bash
# Pinned Splash/Homebrew layout for the measured release. Foreground only.
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
if [[ ${1:-} == --iq3-pair ]]; then
  shift
  exec python3 -B -u "$root/paired_iq3.py" "$@"
fi
port="${PORT:-8000}"
url="http://127.0.0.1:$port"
engine="$(brew --prefix splash)/libexec"
draft="incoai/Qwen4-35B-A3B-DFlash2"
draft_rev="c5a9152602aa9af9165e518f1df3aa09688217fe"
ista_rev="5ad37d0645bfce69cab202c1077fad1243e25bed"
unsloth_rev="3260a77d6f04ad2a5b227b1915b6a1d148140fad"
pid=""

stop_server() {
  if [[ -n "$pid" ]]; then
    kill -TERM "$pid" 2>/dev/null || true
    wait "$pid" 2>/dev/null || true
    pid=""
  fi
}
trap stop_server EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

for override in SPLASH_REASONING_EFFORT SPLASH_DEFAULT_REASONING_EFFORT \
                SPLASH_THINKING_TOKEN_BUDGET SPLASH_THINKING_END_TEXT SPLASH_API_KEY; do
  if [[ -n "${!override:-}" ]]; then
    echo "Unset $override for this baseline run." >&2
    exit 1
  fi
done
[[ "$(splash --version)" == 'Splash 1.8.0' ]] || {
  echo 'This baseline requires Splash 1.8.0; record other releases as separate experiments.' >&2
  exit 1
}
if lsof -nP -iTCP:"$port" -sTCP:LISTEN >/dev/null; then
  echo "Port $port is in use; set PORT to a free loopback port." >&2
  exit 1
fi
mkdir -p "$root/runs"
out="$(mktemp -d "$root/runs/$(date +%Y%m%d-%H%M%S).XXXXXX")"
cd "$out"
echo "Writing to $out"

run_candidate() {
  local model="$1" label="$2" revision="$3" log="splash_server_$2.log"
  local selection=(--model "$model" --revision "$revision" --draft-model "$draft"
                   --draft-revision "$draft_rev" --language-only)
  local installer=("$engine/python/bin/python3" -s -u "$engine/install/models.py")
  "${installer[@]}" "${selection[@]}" prepare
  "${installer[@]}" "${selection[@]}" verify --full
  local assembly
  assembly="$("${installer[@]}" "${selection[@]}" link)"
  python3 "$root/check_weights.py" "$model" "$assembly/model.json"
  splash serve "${selection[@]}" --offline --host 127.0.0.1 --port "$port" \
    --kv-format int8 --max-context 128K --max-concurrent-requests 1 \
    --strict-thinking >"$log" 2>&1 &
  pid=$!
  local deadline=$((SECONDS + 600))
  until curl --max-time 2 -fsS "$url/ready" >/dev/null 2>&1; do
    if ! kill -0 "$pid" 2>/dev/null || (( SECONDS >= deadline )); then
      tail -20 "$log" >&2
      return 1
    fi
    sleep 2
  done
  python3 -u "$root/m5pro_arena.py" "$url" "$label" "$model"
  stop_server
}

run_candidate "ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF:IQ3_XXS" 1_gsq_iq3_xxs_bf16 "$ista_rev"
run_candidate "ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF:IQ3_S" 2_gsq_iq3_s_bf16 "$ista_rev"
run_candidate "unsloth/Qwen4-35B-A3B-GGUF:UD-IQ2_M" 3_unsloth_ud_iq2_m "$unsloth_rev"
run_candidate "unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_M" 4_unsloth_ud_q4_k_m "$unsloth_rev"
python3 "$root/summary.py" "$out"
