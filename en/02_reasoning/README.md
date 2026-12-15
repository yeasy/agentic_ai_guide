# Chapter 2 Reasoning, Planning, and Prompt Engineering

An agent must decide what to do, act within its constraints, and learn from the outcome. This chapter covers five techniques for doing so. Chain of thought (CoT) breaks an argument into steps. Tree of Thoughts (ToT) and Graph of Thoughts (GoT) explore alternatives. ReAct links reasoning to action, and Reflexion uses feedback to improve subsequent attempts. Prompt engineering specifies how these techniques work together. The right combination depends on the task and the resources available.

## Learning Objectives

By the end of this chapter, you should be able to

1. **Distinguish** the kinds of problems each reasoning and planning technique can address
2. **Combine** CoT, ToT/GoT, ReAct, and Reflexion to build a complete task execution loop
3. **Write** structured agent prompts that specify roles, constraints, tools, and context
4. **Evaluate** the trade-offs among accuracy, control, and cost for each capability

## Chapter Map

Each section addresses a different part of the same task.

- [2.1 Chain of Thought and Linear Reasoning](2.1_cot.md): Work through individual steps and local reasoning within a single response
- [2.2 Task Decomposition and Planning Algorithms](2.2_decomposition.md): Break complex goals into subproblems that can be searched, ordered, and processed in parallel
- [2.3 ReAct: Integrating Reasoning and Action](2.3_react.md) links reasoning with tool calls and observations.
- [2.4 Reflection and Self-Correction](2.4_reflexion.md): Accumulate reusable lessons from failures, evaluations, and feedback
- [2.5 Prompt Engineering for Agents](2.5_prompt_engineering.md): Organize these capabilities through roles, constraints, tools, examples, and caching strategies

---

**Next Section**: [2.1 Chain of Thought and Linear Reasoning](2.1_cot.md)
