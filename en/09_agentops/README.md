# Chapter 9 AgentOps and Production Deployment

A well-written prompt is only the first step. Production agents must handle concurrent requests, meet latency targets, control costs, and recover from failures. This chapter explains how to design systems that meet those demands and give operators a clear view of what each agent does.

## Learning Objectives

After completing this chapter, you will be able to:

1. **Choose** an appropriate architectural pattern (ReAct, orchestration and execution, or reflection)
2. **Trace** agent runs end to end to monitor behavior and diagnose errors
3. **Control** costs and reduce latency
4. **Deploy** enterprise security and compliance controls
5. **Diagnose** failures and design resilient systems

## Chapter Roadmap

The chapter moves from architecture to operations, then returns to the decision that precedes both. Does the task call for an agent?

- `9.1` surveys the spectrum of design patterns from workflows to agents.
- `9.2` introduces harness architecture, the execution and governance layer outside the model. It traces the evolution from prompt engineering through context engineering to harness engineering and describes the four core subsystems of a production-grade harness.
- `9.3` covers observability and debugging, showing how to trace execution through an otherwise opaque system.
- `9.4` covers performance optimization and cost control.
- `9.5` examines enterprise platform architecture, security, and governance.
- `9.6` covers common failure modes and resilient design.
- `9.7` examines architectural pitfalls and antipatterns.
- `9.8` provides a decision roadmap and checklist for moving from experimentation to production.
- `9.9` uses empirical data to explain how to measure and monitor autonomy.
- `9.10` closes with a question to ask at the outset: Should you use an agent for this task at all?

---

**Next section**: [9.1 Design Patterns: From Workflows to Agents](9.1_design_patterns.md)
