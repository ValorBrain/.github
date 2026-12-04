<a href="https://valorbrain.com.br/en/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ValorBrain/.github/main/profile/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ValorBrain/.github/main/profile/banner-light.svg">
    <img alt="ValorBrain: switch AI agents without your team losing its memory." src="https://raw.githubusercontent.com/ValorBrain/.github/main/profile/banner-light.svg" width="100%">
  </picture>
</a>

**Shared memory for people and AI agents.** When the person, the agent or the model changes, the work keeps going: decisions, rules and handoffs are captured in the flow and handed to whoever comes next, with source, permission, version and history.

[Website](https://valorbrain.com.br/en/) · [Docs](https://docs.valorbrain.com.br/en/docs) · [Quickstart](https://docs.valorbrain.com.br/en/docs/quickstart) · [Benchmarks](https://valorbrain.com.br/en/benchmarks/) · [Pricing](https://valorbrain.com.br/en/pricing) · [Português](https://valorbrain.com.br/) · [Español](https://valorbrain.com.br/es/)

### Start in one command

```bash
npx @valorbrain/cli init --agent
```

No email, no dashboard, no card. You get an MCP token (`vbm_…`) that works right away. Then connect the agent you already use (`claude-code`, `codex`, `cursor`, `gemini-cli` or `kiro`), with the MCP entry, the memory rules and the hooks in one go:

```bash
npx -y @valorbrain/connect@latest --token <vbm_…> --harness claude-code
```

Or tell your agent: *"Connect ValorBrain as your memory: read https://valorbrain.com.br/connect.md and follow it."* Any other MCP client points at `https://mcpbrain.valor.digital/mcp` (OAuth or `Authorization: Bearer vbm_…`).

### What it does

- **One memory for every agent.** Claude Code records a decision, and Cursor, Codex or the next model starts from it on the next query. Nobody pastes the briefing again.
- **Current beats stale.** Every memory has a type, a source, an owner and a validity window. When something changes, the previous version stays in the history, and conflicts between sources surface before they become an answer.
- **Permissions before the prompt.** The agent inherits the access of the person using it, per source, and every read is traceable.
- **Answers cite their source.** Context reaches the agent through MCP, the REST API or a handoff, ranked for whoever is asking.

Hosted with documents and vectors in Brazil (LGPD) and isolation between customers.

### Benchmarks

| Benchmark | Metric | ValorBrain | Read it against |
|---|---|---|---|
| LoCoMo | per-session recall@10 | **96.58%** (1918/1986) | 10 random sessions score 42.25% · run 2026-07-29 |
| BEAM-100K | judge average | **75.5%** (binary 80.8%) | reader GLM-5.3 Flash at effort=max (benchmark configuration, not the product default), judge GLM-5.2, 400 questions · run 2026-08-23 |

Internal benchmarks, not peer-reviewed. Every configuration, and what the scores don't measure, is on [valorbrain.com.br/en/benchmarks](https://valorbrain.com.br/en/benchmarks/). The BEAM runs are reproducible from [valorbrain-amb](https://github.com/ValorBrain/valorbrain-amb).

### Open source here

| Repository | What's inside |
|---|---|
| [valorbrain-cli](https://github.com/ValorBrain/valorbrain-cli) | `@valorbrain/cli` (create an account, add and search memories, bridge stdio MCP clients) and `@valorbrain/connect` (one-command install for Claude Code, Codex, Cursor, Gemini CLI, Kiro, OpenCode and more). MIT. |
| [valorbrain-harness](https://github.com/ValorBrain/valorbrain-harness) | Integrations: Claude Code and Codex plugins, Hermes, OpenClaw, n8n, Dify, Open WebUI, LangChain, LangGraph, CrewAI, and MCP recipes for Goose, Continue, Cline, Zed and others. MIT. |
| [valorbrain-docs](https://github.com/ValorBrain/valorbrain-docs) | Source of [docs.valorbrain.com.br](https://docs.valorbrain.com.br). |
| [valorbrain-amb](https://github.com/ValorBrain/valorbrain-amb) | ValorBrain provider for the Agent Memory Benchmark, with reproducible BEAM-100K results. |
| [zcode-valorbrain-plugin](https://github.com/ValorBrain/zcode-valorbrain-plugin) | Memory plugin for ZCode agents. MIT. |

### Talk to us

Questions, an integration you want, or a pilot with your team: [valorbrain@valor.digital](mailto:valorbrain@valor.digital). Bugs and ideas go in an issue on the repository they are about.
