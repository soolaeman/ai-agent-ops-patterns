# Case Study: Why We Consolidated 9 AI Agents Down to 1 Orchestrator

## The Initial Setup (v1)
When first automating e-commerce and community operations, we built a **9-agent multi-role setup** (separate agents for intake, categorization, pricing, reporting, QA, messaging, etc.) governed by an L0–L4 autonomy policy.

## What Actually Happened in Production
After measuring real runs in a local telemetry SQLite database, we found:
- **30% to 50% of multi-agent runs resulted in rework, handoff drift, or cancelled outputs.**
- Context passed between agents degraded at each hop, causing repeated tool calls and high token burn.
- Debugging a failed run required tracing across multiple agent transcripts instead of one deterministic log.

## The Architecture That Actually Worked (v2)
We applied one strict rule: **"Code = Muscle, Model = Voice."**

1. **Move repeatable logic to deterministic Python scripts:**
   - Daily reporting, Google Sheets two-way sync, price validation, and cron jobs run as plain tested scripts—zero LLM cost, zero hallucination.
2. **Keep 1 lean orchestrator with scoped tools:**
   - The LLM only handles unstructured user intent, drafting, and exception handling.
3. **Separate cheap vs. frontier models:**
   - Fast/cheap models handle routine formatting & extraction; frontier models are reserved for architecture & complex debugging.
4. **Survive AI downtime:**
   - Core business operations and scheduled reports keep running even if every LLM provider returns `503`.
