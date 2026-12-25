# Does the harness matter as much as the model?

## Did the agent use the skill?

25 December · The [cost of listing a skill](../results/2026-12-17/skill-cost.md) is easy to estimate. Its value depends on a chain of decisions. Was the skill available? Did the agent choose it without prompting? Did the check run? Did the result change the work?

I’d start inside OpenCode. Give the agent a fictional assignment with a late correction. Include a nearby change that has no authority to alter the result. Compare an ordinary request with one that explicitly asks for verification. Use fresh sessions, alternate the order and check the finished files against the same independent key.

Count missed corrections, unnecessary changes and time spent checking or repairing each result. Keep failed attempts. A missing instruction, a poor choice and an ignored warning call for different fixes. The broader comparison below remains in reserve.

## Earlier proposal

13–14 December 2026 · Documentation review and local configuration inventory. **No DSH trial yet.** The initial comparison characterised OpenCode as static. That misses features of the installed OpenCode V2.5.1. The more useful distinction is between extending the client and replacing parts of the agent loop.

**14 December update:** [OpenCode tests and practical workflow](../results/2026-12-14/README.md). The project now contains an original, explicitly tested QA skill. The owner prefers OpenCode; defer the five-way comparison until a repeatable quality problem warrants it.

## What we have and what to reuse

The inspected setup had a working local Splash provider, three advisor profiles and an advisor command. We found no custom project skills, plugins, references or MCP servers in the inspected configuration. This describes that checkout, not every installation. Keep the existing provider routing; select local Splash explicitly for local trials.

* **Already demonstrated:** [AI Signal](../results/2026-12-13/README.md#ai-signal) used shell, files and tests, then browser snapshots, clicks and request inspection through Code Mode. Capturing an image did not establish pixel input. Check [attachment support](https://opencode.ai/docs/attachments/) at both client and server.
* **First extension:** use [skills](https://opencode.ai/docs/skills/) for on-demand scripts, templates and review criteria; [commands](https://opencode.ai/docs/commands/) for repeatable workflows; [references](https://opencode.ai/docs/references/) to identify approved source folders. References do not rank evidence. Compare search tools separately. Start with dashboard and presentation production, visual review, evidence verification, repository investigation and benchmark reporting.
* **Specialisation:** compare one agent with sequential researcher, analyst, author, designer, verifier and critic roles using [named agents](https://opencode.ai/docs/agents/). Measure handoff loss and extra tokens. Do not silently delegate local work to a remote provider.
* **Instrumentation:** start with [API](https://opencode.ai/docs/build/api/) exports and Splash status before writing a plugin. Keep aggregate timings, tool outcomes, retries, compactions, cache counts, pressure and provider IDs. Consider a [GUI panel](https://opencode.ai/docs/build/plugins/gui/) for performance, citations or rendered slide review only after the data is reliable. [Server plugins](https://opencode.ai/docs/build/plugins/server/) support hooks, transforms and cleanup; [watched local plugins](https://opencode.ai/docs/plugins/) can reload.

## What DeepSeek Harness adds

[DSH source snapshot](https://github.com/deepseek-ai/deepseek-harness/tree/bb6cdc38265d7e445b9ae6e18ff025cc918a9b87) · MIT, developer preview. Pin the actual tested build. The following are upstream capabilities, not verified integrations on this Mac.

* Cordis exposes [replaceable services](https://github.com/deepseek-ai/deepseek-harness/blob/bb6cdc38265d7e445b9ae6e18ff025cc918a9b87/docs/capability-seams.md) including the loop, persistence and subprocess execution. JSONL is an alternative persistence provider. The [E2B experiment was removed](https://github.com/deepseek-ai/deepseek-harness/blob/bb6cdc38265d7e445b9ae6e18ff025cc918a9b87/.agents/notes/implemented/simplification/2026-09-11-remove-e2b-providers.md).
* [Session events](https://github.com/deepseek-ai/deepseek-harness/blob/bb6cdc38265d7e445b9ae6e18ff025cc918a9b87/docs/subsystems/session.md) form an append-only source from which model requests are constructed. Reconstructing a request does not guarantee identical output or external state. [Subagents](https://github.com/deepseek-ai/deepseek-harness/blob/bb6cdc38265d7e445b9ae6e18ff025cc918a9b87/docs/subsystems/subagent.md) include Claude Code, Codex and ACP bridges. OpenCode also has a [Claude Agent provider](https://opencode.ai/docs/providers/).
* [Creator and Standard modes](https://github.com/deepseek-ai/deepseek-harness/blob/bb6cdc38265d7e445b9ae6e18ff025cc918a9b87/.agents/notes/implemented/architecture/2026-09-16-creator-persistent-plugin-management.md) can manage persistent bundles under permission controls. Test a disposable profile, not live modification of the benchmark control.
* The optional [computer-use MCP profile](https://github.com/deepseek-ai/deepseek-harness/blob/bb6cdc38265d7e445b9ae6e18ff025cc918a9b87/packages/experimental/cua-mcp/README.md) exposes native windows, accessibility and screenshots over stdio without a second model. [OpenCode supports local MCP](https://opencode.ai/docs/mcp-servers/), but DSH documents an interactive consent incompatibility with MCP revision `2026-07-28`. First test negotiation, approval and denial with a disposable app. Stop if consent cannot be enforced. Only then consider PowerPoint with a fictional deck. Compare native interaction against ordinary file generation plus rendering.

## Matched experiment

First verify [custom provider](https://github.com/deepseek-ai/deepseek-harness/blob/bb6cdc38265d7e445b9ae6e18ff025cc918a9b87/docs/user/guide/providers.md) compatibility with loopback Splash: plain response, tool arguments, tool result, follow-up, offline operation and no fallback. Compare **A** stock OpenCode, **B** OpenCode + skill, **C** B + tools, **D** stock DSH, **E** DSH with equivalent skill and tools. A/D compare defaults; C/E compare equivalent capabilities. Record unavoidable differences in prompts, permissions, available tools and compaction.

Use fresh sessions, frozen public tasks, one server, alternating repeated runs and the same grading key, effort and limits. Score verified completion, defects missed or introduced, tool retries, human interventions, context, elapsed time and memory. Try a replacement loop only after identifying a specific failure. No reason yet to change the everyday client.
