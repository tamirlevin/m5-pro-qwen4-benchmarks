# What does it cost to give an agent a skill?

17 December 2026 · 24 GiB M5 Pro · OpenCode 2.5.1 · Qwen4 tokenizer used with Splash 1.8.0

A model has to know a skill exists before it can choose to read it. I counted two pieces of text separately: a description the model might see up front and the instructions it could read later.

| Skill | Estimated listing tokens | Instruction tokens |
|---|---:|---:|
| PowerPoint | 205 | 7,236 |
| Excel | 239 | 2,317 |
| Word | 221 | 1,781 |
| PDF | 131 | 2,101 |
| Ponytail | 125 | 703 |
| Systematic debugging | 58 | 2,309 |
| Verification before completion | 80 | 845 |
| **Total** | **1,059** | **17,292** |

I used the pinned [Office skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills), [Ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail) and [Superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills) files. Tokenizer file SHA-256: `aaa11f4df413fe6adfc94feb135ba1cfecf0f9df04183057d1f2ef5096c32304`. Python packages: `tokenizers==0.23.3` and `pyyaml==6.0.4`. For each `skills/<id>/SKILL.md`, use the directory name for `id` and load the tokenizer with `tokenizers.Tokenizer.from_file`.

```python
_, header, body = text.split('---', 2)
fm = yaml.safe_load(header)
listing = f"  <skill>\n    <id>{id}</id>\n    <name>{fm['name']}</name>\n    <description>{fm['description'].strip()}</description>\n  </skill>\n"
counts = [len(t.encode(s, add_special_tokens=False).ids) for s in (listing, body.strip())]
```

These are counts of text. I did not run inference or measure a provider request. [OpenCode exposes skill descriptions](https://opencode.ai/docs/skills/) and loads instructions on demand. Tools, supporting files and their results can add further context. The two columns answer different questions; subtracting one from the other would overstate any saving.

The question that matters is whether an agent recognises the need for the skill, uses it and acts on the result. [How I’d check that](../../research/harness.md#did-the-agent-use-the-skill).
