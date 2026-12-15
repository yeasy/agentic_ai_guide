# Chapter 3 Memory Systems and Context Engineering

What does a model already know, and what must the application store for it? The answer shapes every decision about an agent’s memory. This chapter examines what to keep in the context window, what to save across sessions, and how to retrieve and update stored information. A case study shows how these decisions fit together in a working system.

## Learning Objectives

By the end of this chapter, you should be able to

1. **Understand** the cognitive models and design principles behind memory systems.
2. **Choose** a vector database solution that meets your project’s needs.
3. **Design** retrieval mechanisms, update strategies, and graph structures for long-term memory.
4. **Balance** the demands of the context window, long-term memory, and safety constraints.

## Chapter Map

Each layer of an agent’s memory places constraints on the others.

- [3.1 Cognitive Models of Memory](3.1_memory_models.md): Begins with the question “What counts as memory?” and introduces parametric memory, nonparametric memory, and multilayer memory architectures.
- [3.2 Short-Term Memory Management](3.2_short_term_memory.md): Focuses on the context window as the working memory layer, covering budgeting, trimming, summarization, and dynamic allocation.
- [3.3 Long-Term Memory and Vector Databases](3.3_vector_databases.md): Examines the storage infrastructure for long-term memory, how to choose a vector database, and what its limits are.
- [3.4 Designing RAG Systems for Agents](3.4_rag_advanced.md): Goes beyond storage to cover retrieval, evaluation, and integration with the task at hand.
- [3.5 Graph Memory and Knowledge Graphs](3.5_graph_memory.md): Covers relationships, temporal order, and structural constraints that vector similarity alone struggles to represent.
- [3.6 Context Engineering](3.6_context_engineering.md): Integrates the context window, memory, tools, and safety requirements into a single system. A case study closes the chapter.

---

**Next Section**: [3.1 Cognitive Models of Memory](3.1_memory_models.md)
