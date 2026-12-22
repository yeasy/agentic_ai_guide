## Chapter Summary

**The model only requests operations. The host application is responsible for validating, authorizing, and executing them and for verifying the results.**

- **Tool design (4.1)**: Each tool serves one task goal, and its description, parameters, and error messages must make sense to the model. Operations with side effects need an idempotency key to be retried safely.
- **Tool calls (4.2)**: Every call needs a result. Arguments that match the schema may still be wrong, and when an outcome is unknown, check the status first.
- **Connection protocols (4.3)**: MCP lets hosts discover tools at runtime but does not make those tools trustworthy. Both sides must enforce access control in code.
- **Agent skills (4.4)**: Skills package the steps for completing a task. Only evaluation on tasks shows whether they work.
- **Operating interfaces (4.5)**: Use an API when one is available. Web content is untrusted, so isolate the environment, restrict domains, and confirm high-risk operations before they run.
- **Multimodal capabilities (4.6)**: Images and speech can be misread, so verify important figures and operations. Longer contexts cost more and take longer.
- **User experience (4.7)**: The interface should reflect actual progress, show the arguments awaiting approval, and let users edit or cancel.

---

**Next chapter**: [Chapter 5: Multi-Agent Collaboration Patterns](../05_collaboration/README.md)
