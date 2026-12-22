## Chapter Summary

**Predictable collaboration comes from explicit messages, states, and incentive rules, not from hoping that good behavior will emerge.**

- **Communication protocols (6.1)**: Use structured messages for anything a program must process. Message IDs, sequence numbers, and timeouts handle duplicates, reordering, and deadlocks. Versioned writes keep agents from overwriting one another’s changes to shared state.
- **Social simulation (6.2)**: Memory retrieval, reflection, and planning can support believable social behavior, but the results are uneven. Of the 12 agents invited to the party, only 5 came.
- **Games and mechanisms (6.3)**: An equilibrium is stable but may not be best for the group. To get honest behavior, design the rules first and check the assumptions behind them.
- **Emergence (6.4)**: Group behavior depends on positive feedback, negative feedback, random fluctuations, and repeated interaction. It is hard to reproduce and trace, so business systems should constrain it with state machines, assertions, and tracing.
- **Interoperability (6.5)**: Use MCP to connect tools and A2A to delegate to autonomous agents. Verify an Agent Card before sending credentials, and reuse the same message ID when resending a message.

---

**Next chapter**: [Chapter 7 Learning, Evaluation, and Evolution](../07_evolution/README.md)
