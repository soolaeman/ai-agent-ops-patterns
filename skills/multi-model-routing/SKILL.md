---
name: multi-model-routing
description: Guides AI system builders to apply "Code = Muscle, Model = Voice"—moving repeatable workflows into deterministic scripts, separating cheap vs. frontier LLM tiers, and wiring 429/503 cross-provider fallbacks with SQLite telemetry.
metadata:
  author: Ahmad Sulaeman
  version: "1.0.0"
---

# Cost-Controlled Multi-Model Routing & Script-First Ops

Use this skill when designing or auditing an AI automation system that suffers from high token burn, multi-agent rework, or fragile single-provider outages (`HTTP 429` / `503`).

## Core Rules

1. **Code = Muscle, Model = Voice:**
   - Move deterministic, repeatable work (scheduled reports, spreadsheet syncs, price parsing, deduplication, status checks) out of LLM loops into plain tested scripts.
   - Reserve LLMs strictly for unstructured intent, drafting, and exception handling.
2. **Avoid Premature Multi-Agent Swarms:**
   - Consolidate overlapping specialist agents into 1 lean orchestrator with scoped tools when handoff rework exceeds 20%.
3. **Tiered Model Routing:**
   - **Fast / Low-Cost Tier:** formatting, classification, extraction, daily summaries.
   - **Frontier Tier:** architecture reviews, complex debugging, nuanced strategy.
4. **Cross-Provider Fallback & Telemetry:**
   - Configure ordered fallback routes on retryable statuses (`408`, `429`, `500`, `502`, `503`, `504`).
   - Log `route_name`, `model_id`, `status_code`, `latency_ms`, and token usage to a local SQLite telemetry DB so cost spikes are caught early.
   - Reference implementation: see `examples/model_router.py` and `patterns/multi-model-fallback.yaml`.
5. **Graceful Degradation:**
   - Ensure core business jobs still produce useful output (or clean fallback alerts) even when every LLM provider is down.
