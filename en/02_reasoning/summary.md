## Chapter Summary

**Match the reasoning method to the task. If one line of reasoning is enough, do not search. If information is missing, act to get it. Reflect only when failure can be verified reliably.**

- **Chain of thought (2.1)**: The model works through intermediate steps before answering. Reasoning models already do this internally, so their prompts need only state the goal, constraints, and acceptance criteria.
- **Task decomposition (2.2)**: Least-to-Most and Plan-and-Solve follow one path. ToT and GoT spend more calls to compare, backtrack, and merge. SoT shortens generation time through parallelism.
- **ReAct (2.3)**: Reasoning alternates with tool calls, and each observation shapes the next step. Code must limit steps, repeated actions, and budget.
- **Reflection (2.4)**: Reflexion carries lessons from failures into the next trial, Self-Refine revises from the model's own feedback, and CRITIC relies on external tools for verification.
- **Prompt engineering (2.5)**: Put stable content first and changing content last, and treat external content as data. Enforce hard limits with permissions, sandboxes, and approvals.

---

**Next chapter**: [Chapter 3: Memory Systems and Context Engineering](../03_memory/README.md)
