# AI Agent Ops & Workflow Patterns (Sanitized)

> **Sanitized operational patterns & installable Agent Skills** learned from running 24/7 AI assistants across e-commerce and community operations—focused on cost control, reliability, multi-model fallback, and human-in-the-loop safety.

## Install as Agent Skills (1-Line CLI)

**Claude Code, Cursor, Codex & other Agent Skills hosts:**
```bash
npx skills add https://github.com/soolaeman/ai-agent-ops-patterns
```

**Antigravity CLI:**
```bash
agy plugin install https://github.com/soolaeman/ai-agent-ops-patterns
```

Includes 2 ready-to-use skills:
- `skills/ai-ops-guardrails` — L0–L4 autonomy policy & mandatory rollback drafts before production writes
- `skills/multi-model-routing` — Script-first ops ("Code = Muscle, Model = Voice") & cross-provider fallback routing

## Core Lesson: "Code = Muscle, Model = Voice"

Early experiments running **9 specialized agents** in parallel showed that **30–50% of runs resulted in rework, looping, or redundant token burn**. Consolidating into **1 well-structured orchestrator** backed by deterministic scripts cut costs dramatically and made daily operations predictable.

## Architecture Overview

```mermaid
flowchart TD
    U["User / Team (Telegram / Web / Mobile)"] --> G["Gateway & Policy Guardrails (L0–L4)"]
    G --> R["Model Router (Primary -> Cheap Fallback -> Backup)"]
    G --> S["Deterministic Scripts (Cron, Sheets Sync, Reporting)"]
    S --> GS["Google Sheets / Workspace API"]
    S --> DB["Local State & Telemetry DB (SQLite)"]
```

## Key Production Patterns Included

1. **Multi-Model Routing & Fallback (`patterns/multi-model-fallback.yaml`):**
   - Route routine tasks (summaries, reminders, structured extraction) to low-cost fast models.
   - Reserve frontier models strictly for complex reasoning/architecture.
   - Automatic cross-provider fallback on HTTP `429` / `503` without breaking scheduled jobs.
2. **Tiered Autonomy Guardrails (`patterns/autonomy-guardrails.md`):**
   - `L0–L1` (Read / Draft): Automatic.
   - `L2–L3` (External messages, production config edits, financial records): Mandatory explicit human approval (`ACC`) with rollback plan.
3. **Resilient Degradation:**
   - Core scheduled reporting, data syncs, and dashboards continue working via deterministic Python scripts even if an LLM provider goes offline.

## Repository Contents

- [`examples/model_router.py`](examples/model_router.py) — Zero-dependency Python multi-model fallback router with SQLite latency & token telemetry
- [`docs/LESSONS-FROM-9-AGENTS.md`](docs/LESSONS-FROM-9-AGENTS.md) — Production case study: why 9 parallel agents caused 30–50% rework and how 1 orchestrator + deterministic scripts fixed it
- [`patterns/multi-model-fallback.yaml`](patterns/multi-model-fallback.yaml) — Cross-provider LLM routing & budget-control template
- [`patterns/autonomy-guardrails.md`](patterns/autonomy-guardrails.md) — L0–L4 human-in-the-loop approval framework for business AI agents

---

*Note: All API keys, bot tokens, chat IDs, and private organizational workflows have been omitted.*
