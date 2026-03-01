# MAUI Orchestrator - Governance & Routing

- Purpose: route tasks to the correct agent, enforce capital firewall, log decisions, and enable scalable multi-agent expansion.
- Flow: Input -> MAUI routes -> per-agent execution -> aggregation -> final decision -> execution/audit
- Routing policy: primary OpenRouter; fallback OpenAI direct; emergency GPT-3.5-turbo
- Dry-run gating: default dry-run for new domains; validate before live
- Data governance: namespace isolation per agent; governance logs
