# Chapter 8 A Survey of Development Frameworks

A framework gets the first demo running quickly. The trouble starts in production: a refund runs twice after a single approval, or the model receives instructions that nobody on the team wrote. Both problems sit beneath the framework’s abstractions, and you can’t trace them without knowing how the framework executes.

One judgment runs through this chapter. **Choose the abstraction that addresses your application’s main difficulty, and know what the framework does on your behalf.** The chapter first sorts frameworks into categories. It then covers workflow orchestration, data retrieval, multi-agent collaboration, and enterprise integration, compares what platforms host for you, and ends with how to measure framework overhead.

## Chapter Map

- [8.1 The Framework Ecosystem and How to Choose a Framework](8.1_ecosystem.md): Six categories of frameworks, and when to do without one
- [8.2 From Chains to Graphs: The Evolution of Workflow Orchestration](8.2_langchain.md): Loops, human review, and fault tolerance with LangChain and LangGraph
- [8.3 Data-Driven RAG Frameworks](8.3_llamaindex.md): Indexes, query engines, and how to give an agent retrieval tools
- [8.4 Multi-Agent Collaboration: Multi-Agent Frameworks in Practice](8.4_multi_agent.md): Conversation orchestration and role-based task orchestration
- [8.5 Enterprise Integration: Working with Existing Systems](8.5_enterprise.md): Wrapping existing business interfaces and requiring approval for writes
- [8.6 Platform Offerings: API Primitives and Managed Runtimes](8.6_platforms.md): Interaction APIs, agent runtimes, and platform suites
- [8.7 Benchmarking Framework Performance](8.7_performance.md): Measuring latency, memory, and token overhead, and reading other people’s benchmarks

---

**Next section**: [8.1 The Framework Ecosystem and How to Choose a Framework](8.1_ecosystem.md)
