## Chapter Summary

**To run in production over the long term, an agent should take the simplest form that is good enough, have its limits enforced by code rather than prompts, leave a complete record, and be able to stop and recover when something goes wrong.**

- **Design patterns (9.1)**: Use static orchestration when the steps can be written down in advance. Let the model orchestrate only when the execution path cannot be determined beforehand.
- **Harness (9.2)**: Software outside the model manages tool execution, state, permissions, and lifecycle. After a model upgrade, test each component and remove those that no longer help.
- **Observability (9.3)**: Record every step with traces and spans, and evaluate both outcomes and trajectories. Start troubleshooting from the first anomaly, and feed production failures back into the offline evaluation set.
- **Performance and cost (9.4)**: Sample complete traces to see where tokens go, then reduce cost through context trimming, caching, and model routing. Set hard limits in addition to budget alerts.
- **Enterprise platforms (9.5)**: Isolate compute, network, and data by tenant, and restrict the execution environment with sandboxes and sidecar proxies. Audit logs should show who ran what and on whose authority.
- **Failures and resilience (9.6)**: Stop when steps, cost, time, or repeated failures reach a limit. Preview irreversible operations before approving them, and store backups separately.
- **Antipatterns (9.7)**: Do not add agents without a baseline, launch without evaluation, or grant write access without guardrails. Measure cost per successful task.
- **From experimentation to production (9.8)**: Set the thresholds for each stage before testing. Look at success rate and cost only after all prerequisites are met.
- **Autonomy (9.9)**: Grant authority by impact. Monitor actions that can be undone, and require approval before those that cannot. Tightening can be automatic, but loosening needs human approval.
- **Choosing an approach (9.10)**: Start with the simplest form that is good enough. Consider an agent only when a fixed process cannot handle the variation in requirements, and revisit the choice regularly.

---

**Next chapter**: [Chapter 10: Agentic Coding in Practice](../10_agentic_coding/README.md)
