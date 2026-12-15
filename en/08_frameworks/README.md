# Chapter 8 A Survey of Development Frameworks

Agent development frameworks address different engineering problems. This chapter compares workflow orchestration with graphs and state machines, multi-agent collaboration, data retrieval and retrieval-augmented generation (RAG), enterprise SDKs, and platform APIs. The right choice depends on which problem dominates the application.

## Learning Objectives

After completing this chapter, you will be able to:

1. **Understand** the design principles and trade-offs of different types of frameworks.
2. **Choose** a framework and architecture suited to your use case.
3. **Implement** common patterns such as workflow orchestration, multi-agent collaboration, and RAG-based workflows.
4. **Compare** the trade-offs between open-source and platform-based solutions.

## Quick Selection Guide

| Use case | Recommended approach | Rationale |
|:---|:---|:---|
| Core enterprise workflows | Graph orchestration or state machines | Explicit state control, human review, and fault tolerance |
| Code generation and data analysis | Generate-and-execute loop | Teams can run, verify, and correct the output. |
| Content creation and rapid prototyping | Role-based task orchestration | Teams can start quickly with clearly defined deliverables. |
| Data retrieval and RAG | Data-driven RAG frameworks | Indexing and retrieval across multiple formats |
| Integration with existing enterprise systems | Enterprise SDKs and connectors | Mature access controls, auditing, and connector support |

## Chapter Roadmap

The chapter surveys the available approaches, examines each in practice, and concludes with performance measurement and framework selection.

- `8.1` surveys the framework ecosystem and outlines the main selection criteria.
- `8.2` traces the evolution from chains to graph orchestration and state machines, and explains why production control flow requires graphs.
- `8.3` examines data-driven and RAG-based frameworks.
- `8.4` shows how to organize multi-agent collaboration in practice.
- `8.5` explains how enterprise SDKs integrate with existing systems, access controls, and auditing.
- `8.6` covers the API primitives and managed runtimes that platforms provide.
- `8.7` explains how to benchmark performance and interpret benchmark results published by others.

---

**Next section**: [8.1 The Framework Ecosystem and How to Choose a Framework](8.1_ecosystem.md)
