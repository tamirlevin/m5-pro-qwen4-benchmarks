# QUASAR Qwen4 · 14 December 2026

**Candidate for a matched test, not a replacement.** The [publisher’s pinned results](https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF/blob/894b53b57d89dbef6e6c16cd0c89986009a5aa9b/README.md) imply just one extra correct AIME response (84 vs 83 over 30 problems sampled four times) and three GPQA Diamond answers (158 vs 155 of 198) for Q2_K_XL versus Unsloth UD-Q6_K_XL. This does not establish reliable superiority. The head-to-head reasoning test used llama-server, high effort, temperature 1, top-p 0.95, top-k 20 and the BF16 lookup table. The card distinguishes 24 GB dedicated GPUs from 24 GB Macs. Its speed figures are from an RTX 6000 Ada.

For nearly equal first shards (15.52 vs 15.54 decimal GB), QUASAR reports 13.0–13.7% lower divergence from BF16 than ISTA IQ3_XXS across chat and two Wiki settings. This measures token probabilities, not fewer incorrect answers. The [Swift variant](https://huggingface.co/QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF/blob/175f3e4f7a275f3e3ff558476875288f751535bb/README.md) changes the underlying model too.

## Local header check only

M5 Pro, 24 GiB, Splash 1.8.0, text only. No inference, prompts or sampling. Using [Splash’s inspection code](https://github.com/incoai/splash/blob/1.8.0/install/upstream.py) and the [baseline draft and table revisions](../2026-12-11/weights.json):

1. List `QUASAR-QAT/Qwen4-35B-A3B-GGUF` at `894b53b57d89dbef6e6c16cd0c89986009a5aa9b` with the Hub API (`?blobs=true`). Supply an `install.hub.Repository` with those filenames and sizes. For `repo.open`, return a byte stream from HTTP ranges: first 12 MiB of each first shard and first 16 KiB of each table.
2. In a fresh temporary directory per case, run `install.upstream.inspect_target(repo, variant, True, scratch)` for IQ3_XXS, Q2_K_XL and Q4_K_M. Repeat with `gguf_target(repo, [first, table], scratch)` explicitly selecting `ngram/Qwen4-35B-A3B-ngram-BF16.gguf_file` instead of the bundled 11.52 GB IQ4_NL split. For IQ3_XXS also test the existing ISTA BF16 table as the second stream.
3. For each returned target `t`, call `check_model("gguf", "none", t.config, gguf_headers=t.gguf_headers, draft=draft_config_path)` with the cached Inco DFlash2 config. All seven combinations passed as Qwen4-35B-A3B. This does not validate tensor contents, automatic alternate-table selection, load behaviour or memory fit.

**Next if warranted:** compare only the two IQ3_XXS builds. Verify the shared BF16 table and tokenizer compatibility, then hold Splash, draft, sampling, context, memory cap and client fixed. Alternate repeated unseen repository fixes and long-context evidence corrections. Score correctness, retries and human repair time before throughput. Keep the existing default until task performance justifies a change.
