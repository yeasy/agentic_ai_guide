# Chapter 2 Reasoning, Planning, and Prompt Engineering

Given a goal, an agent must decide how to break it down, what to do next, and what to change after a failure. The methods in this chapter all answer these three questions. They differ in how many reasoning paths they follow, whether they use external feedback, and whether lessons carry over to the next attempt. They can be combined. A problem that one line of reasoning can solve needs no search, missing information calls for action, and reflection pays off only when failure can be verified.

Reasoning models now handle part of this work internally. Prompts and orchestration still decide how tools are connected, when to stop, and what to keep after a failure.

## Chapter Map

- [2.1 Chain of Thought and Linear Reasoning](2.1_cot.md): Work through intermediate steps along one path, and adapt prompts to reasoning models
- [2.2 Task Decomposition and Planning Algorithms](2.2_decomposition.md): Split a problem into subproblems, then search, prune, and merge multiple paths
- [2.3 ReAct: Integrating Reasoning and Action](2.3_react.md): Connect reasoning and tool calls in a loop, with guardrails that make it stop
- [2.4 Reflection and Self-Correction](2.4_reflexion.md): Extract lessons from failures and carry them into the next attempt
- [2.5 Prompt Engineering for Agents](2.5_prompt_engineering.md): Specify identity, constraints, and tools, with caching and prompt injection in mind

---

**Next section**: [2.1 Chain of Thought and Linear Reasoning](2.1_cot.md)
