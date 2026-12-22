# Chapter 3 Memory Systems and Context Engineering

Three months ago a user said, “I live in New York.” Last week the same user said, “I just moved to San Francisco.” The agent stored both statements in a vector database. Asked for the user’s address, it retrieves both and has no basis for deciding which still holds.

One judgment runs through this chapter. **A vector database handles storage and retrieval. The system must still decide what to remember, when to recall it, and when an old fact expires.** The chapter first separates memory inside the model from memory outside it. It then covers the context window, long-term storage, retrieval, and graphs, and ends with how to combine them with tools and safety constraints into the context for a single model call.

## Chapter Map

- [3.1 Cognitive Models of Memory](3.1_memory_models.md): Parametric and nonparametric memory, and the sensory, working, and long-term layers
- [3.2 Short-Term Memory Management](3.2_short_term_memory.md): Budgeting, trimming, and summarizing the context window
- [3.3 Long-Term Memory and Vector Databases](3.3_vector_databases.md): Choosing a vector database, working with its interface, and knowing its limits
- [3.4 Designing RAG Systems for Agents](3.4_rag_advanced.md): When to retrieve, how to cite evidence, and how to evaluate the result
- [3.5 Graph Memory and Knowledge Graphs](3.5_graph_memory.md): Representing relationships, validity periods, and updates to facts
- [3.6 Context Engineering](3.6_context_engineering.md): Assembling context and governing memory security, authorization, and background consolidation

---

**Next section**: [3.1 Cognitive Models of Memory](3.1_memory_models.md)
