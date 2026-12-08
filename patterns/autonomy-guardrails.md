# Tiered Autonomy Guardrails (L0–L4) for Business AI Agents

To prevent silent errors, accidental messages, or broken production configs, every agent action is assigned an explicit autonomy level:

| Level | Scope | Execution Policy |
|---|---|---|
| **L0 — Observe** | Read-only logs, metrics, databases, files | Automatic (no approval needed) |
| **L1 — Draft** | Generate summaries, proposals, SQL queries, staging files | Automatic (saved to draft/staging only) |
| **L2 — Internal Write** | Update internal sheets, task trackers, non-destructive state | Logged + reversible; approval required for schema changes |
| **L3 — Production / External** | Send client/group messages, deploy configs, modify DNS/DB | **Mandatory explicit human approval** with target, risk, verification & rollback |
| **L4 — Restricted** | Credentials, billing, irreversible deletes, private personal records | Blocked from autonomous execution |

## Operational Rule
Every L3 action must present a concise **Execution Draft** before running:
1. Exact target resource/file
2. Risk & blast radius
3. Verification step
4. Rollback command/procedure
