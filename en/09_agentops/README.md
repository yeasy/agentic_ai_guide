# Chapter 9 AgentOps and Production Deployment

In February 2026, a single `terraform destroy` command deleted the production database of the DataTalks.Club course platform along with its automated snapshots. A coding agent proposed and ran the command. Its reasoning sounded logical, and nobody stopped it (see 9.6.5). A failed demo can be repeated. In production, permissions, approvals, and backups have to contain the damage, and a well-written prompt cannot take their place.

This chapter explains how to keep agents running in production. It starts with choosing an architecture and constraining execution with a harness, then covers tracing runs, accounting for costs, and recovering from failures. It ends with an earlier question: does the task need an agent at all?

## Chapter Roadmap

- [9.1 Design Patterns: From Workflows to Agents](9.1_design_patterns.md): Compares code-driven and model-driven orchestration, along with practices for tasks that span several sessions
- [9.2 Harness Architecture: The Execution and Governance Layer for Agents](9.2_harness.md): Describes the software outside the model that handles tool execution, state, permissions, and lifecycle
- [9.3 Observability and Debugging](9.3_observability.md): Records execution with traces and spans, connects evaluation to the release process, and classifies failures
- [9.4 Performance Optimization and Cost Control](9.4_optimization.md): Analyzes where tokens go and covers caching, model routing, faster inference, and estimates of total cost of ownership
- [9.5 Enterprise Agent Platforms: Architecture, Security, and Governance](9.5_enterprise.md): Addresses tenant isolation, sandboxes and credential proxies, auditing, compliance, and protection of personal data
- [9.6 Failure Modes and Resilient Design](9.6_failures.md): Uses four cases to explain how to detect, contain, recover from, and review failures
- [9.7 Architectural Pitfalls and Antipatterns](9.7_pitfalls_antipatterns.md): Analyzes seven design decisions that make failures recur, with alternatives
- [9.8 From Experimentation to Production: A Decision Roadmap and Checklist](9.8_experiment_to_production.md): Sets out requirements for experimentation, prototyping, and production, the conditions for moving between them, and a deployment checklist
- [9.9 Empirical Analysis and Monitoring of Agent Autonomy](9.9_autonomy_metrics.md): Uses real usage data to discuss how to grant authority by impact, monitor it, and adjust it
- [9.10 Agent or Automation? Choosing the Simplest Approach That Meets Your Needs](9.10_agent_or_automation.md): Helps decide whether a task calls for a script, a workflow, or an agent

---

**Next section**: [9.1 Design Patterns: From Workflows to Agents](9.1_design_patterns.md)
