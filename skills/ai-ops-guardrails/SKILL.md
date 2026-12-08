---
name: ai-ops-guardrails
description: Enforces L0-L4 autonomy guardrails, read-before-write verification, and mandatory rollback drafts before any AI agent modifies production configs, databases, DNS, or sends external messages.
metadata:
  author: Ahmad Sulaeman
  version: "1.0.0"
---

# AI Ops Guardrails (L0–L4 Autonomy Policy)

Use this skill when operating an AI agent against live business systems, servers, databases, cloud accounts, or external messaging channels.

## Autonomy Levels

| Level | Scope | Policy |
|---|---|---|
| **L0 — Observe** | Read-only logs, configs, metrics, schemas | Run automatically |
| **L1 — Draft** | Generate summaries, SQL, scripts, staging files | Run automatically; keep isolated from production |
| **L2 — Internal Write** | Non-destructive internal trackers or reversible state | Log every write; verify before & after |
| **L3 — Production / External** | Edit production configs/code, DNS, DB writes, send emails/chats | **STOP and request explicit human approval first** |
| **L4 — Restricted** | Secrets, credentials, billing, irreversible deletes, private records | Never execute autonomously or print secrets |

## Mandatory Pre-Execution Draft (L3 Actions)

Before executing any L3 action, present a concise draft containing:
1. **Exact target** (file path, resource ID, or recipient)
2. **Change summary** (what changes and what stays untouched)
3. **Risk & blast radius**
4. **Verification check** (how success will be proved)
5. **Rollback procedure** (exact command or revert step)

Wait for explicit approval before executing. Never treat stale docs or prior summaries as ground truth—verify live config, code, and recent logs first.
