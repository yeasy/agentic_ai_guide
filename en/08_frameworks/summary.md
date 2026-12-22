## Chapter Summary

**Frameworks take over routine work and hide execution details. Identify the application’s main difficulty before choosing an abstraction, and keep prompts, control flow, and approvals in your own hands.**

- **The ecosystem (8.1)**: Try calling the model API directly first. Adopt a framework when you have a real need for state, retrieval, collaboration, or governance.
- **Workflow orchestration (8.2)**: Graphs support loops, checkpoints, and human review. A resumed node runs again from the beginning, so place side effects after every interrupt and make them idempotent.
- **Data and RAG frameworks (8.3)**: Wrap query engines as tools. Filter by document before comparing or summarizing, and enforce access rights in code.
- **Multi-agent collaboration (8.4)**: Conversation orchestration suits repeated revision, and role-based task orchestration suits deliverables with clear steps. Reaching the round limit does not mean the work passed review.
- **Enterprise integration (8.5)**: Reuse existing business interfaces. Let reads through, approve writes one call at a time, and tie each approval to specific arguments.
- **Platform offerings (8.6)**: Interaction APIs, agent runtimes, and platform suites solve problems at different levels. Decide first who holds the state and who provides the execution environment.
- **Benchmarking (8.7)**: Hold the model, tools, and prompts constant and change only the framework. Measure latency and memory separately, and report failed runs on their own.

---

**Next chapter**: [Chapter 9 AgentOps and Production Deployment](../09_agentops/README.md)
