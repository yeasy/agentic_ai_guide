## Chapter Summary

**A memory system decides what to remember, when to recall it, and when an old fact expires. Storage is only one part of that work.**

- **Cognitive models (3.1)**: Model weights are hard to update promptly, so an agent relies on external memory for new knowledge and manages information in sensory, working, and long-term layers.
- **Short-term memory (3.2)**: The context window is allocated by budget. Trimming and summarization operate on whole turns, and system messages are kept separately.
- **Vector databases (3.3)**: The database handles similarity search. The application handles chronology, fact replacement, and noise.
- **RAG design (3.4)**: Answers must be traceable to evidence, the system abstains or asks for clarification when evidence is insufficient, and the decision to retrieve is itself evaluated.
- **Graph memory (3.5)**: Relationships carry validity periods. A new fact that conflicts with an old one closes the old relationship and leaves the history in place.
- **Context engineering (3.6)**: Persistence, selection, compression, and isolation assemble the context. Every memory written needs a source, a retention period, and, for permissions, a scope.

---

**Next chapter**: [Chapter 4: Tool Use and Interaction with the Environment](../04_tools/README.md)
