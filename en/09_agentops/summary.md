## Chapter Summary

A production agent needs an architecture suited to the task, limits on what it can do, and a way to recover when something goes wrong. Tracing and evaluation help teams verify quality, control cost and latency, and decide how much autonomy to allow.

### Key Concepts

* **Architectural patterns**: Selecting and combining routing, orchestrator-workers, evaluator-optimizer, ReAct, and planning and execution
* **Defensive programming**: Time budgets and iteration limits
* **Error recovery**: Structured validation and automatic repair mechanisms
* **State management**: Isolation, compression, and snapshot rollback to prevent state contamination
* **Sandboxing**: Isolating code execution in containers
* **Cost control**: Prompt caching, semantic caching, plan caching, model distillation, and hybrid routing
* **Latency optimization**: Disaggregated architectures and speculative decoding
* **Structured output**: Constrained decoding for high reliability
* **Observability**: Unified tracing with OTel, outcome and trajectory evaluation, and replay for troubleshooting
* **Choosing the right approach**: Ask whether to build an agent first. Most requests for agents call for deterministic automation. Choose the simplest approach that fits task variability and technological maturity, and minimize the decision space to improve production reliability.

### Next Steps

The next chapter examines agentic coding, in which agents help coordinate the work of building software as well as writing code.

---

**Next chapter**: [Chapter 10: Agentic Coding in Practice](../10_agentic_coding/README.md)
