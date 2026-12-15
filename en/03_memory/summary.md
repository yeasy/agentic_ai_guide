## Chapter Summary

An agent must decide **what to remember, how to store it, and when to retrieve it**. Working memory holds what the model needs now. Long-term memory retains facts and experiences across sessions. Retrieval methods and graphs help the agent find the right records and avoid misleading matches. Context engineering brings those records together with instructions, tools, and safety constraints.

### Key Concepts

* **Cognitive models**: Parametric and nonparametric memory, and a layered framework for sensory, working, and long-term memory
* **Working memory management**: A longer context window is not always better. What matters is how the agent budgets space, orders and compresses information, and decides what to keep
* **Long-term memory infrastructure**: Vector databases are important, but they handle only part of storage and retrieval. A complete memory system requires more
* **Retrieval and graph structures**: RAG retrieves information. Knowledge graphs represent relationships, temporal order, and structure
* **Context engineering**: Organizing memory, tools, prompts, and safety constraints into a unified execution environment
* **Case studies**: OpenAI Dreaming and Claude Code’s autoDream, which has yet to appear in the official documentation, along with illustrative implementations based on publicly described mechanisms. These examples show how background memory consolidation helps keep information current, maintain continuity, and improve relevance

### Next Steps

Chapter 4 examines how agents use tools to act on what they know and interact with their environment.

---

**Next Chapter**: [Chapter 4: Tool Use and Interaction with the Environment](../04_tools/README.md)
