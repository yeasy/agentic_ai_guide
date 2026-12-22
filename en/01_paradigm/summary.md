## Chapter Summary

**An agent perceives, decides, and acts in a loop directed at a goal. The model proposes actions, and code decides whether to execute them.**

- **From language models to agents (1.1)**: Agents add goals, state, and a loop. Both their capability and their risk come from uncertain model judgments, so code must handle permissions, validation, and stopping conditions.
- **Theoretical foundations (1.2)**: An agent observes only part of its environment. It uses context and memory to maintain an estimate of the world, then chooses the action with the best expected result.
- **Core components (1.3)**: The brain, perception, action, and memory work together. A policy gateway and sandbox outside the model block unauthorized actions.
- **Cognitive levels (1.4)**: L1 through L5 are a teaching aid. Choose a level that is sufficient for the task.
- **Agentic workflows (1.5)**: Plan-and-execute, ReAct, reflect-and-refine, and hierarchical collaboration suit different tasks. All of them need explicit state, stopping conditions, and points of human intervention.

---

**Next chapter**: [Chapter 2: Reasoning, Planning, and Prompt Engineering](../02_reasoning/README.md)
