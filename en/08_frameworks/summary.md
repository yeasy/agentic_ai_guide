## Chapter Summary

Workflow orchestration, multi-agent collaboration, data-driven RAG, enterprise SDKs, and platform APIs solve different problems. To choose among them, assess the complexity of control flow, the range of tools, the main data challenges, and the need for observability.

### Key Concepts

* **Workflow orchestration**: Fine-grained control and detailed tracing for production workflows
* **Multi-agent collaboration**: Division of labor and handoffs for tasks that can be decomposed
* **Data/RAG-driven frameworks**: Indexing and retrieval for knowledge-intensive applications
* **Enterprise SDKs**: Access control and auditing for integration with existing systems
* **Platform APIs**: Managed services for rapid validation
* **Selection decision tree**: Degree of control over execution → tool complexity → data challenges → observability requirements

### Framework Selection Guide

| Use case | Recommended approach | Rationale |
|:---|:---|:---|
| Core enterprise workflows | Graph orchestration or state machines | Explicit state control, human review, and fault tolerance |
| Code generation and data analysis | Generate-and-execute loop | Teams can run, verify, and correct the output. |
| Content creation and rapid prototyping | Role-based task orchestration | Teams can start quickly with clearly defined deliverables. |
| Data retrieval and RAG | Data-driven RAG frameworks | Indexing and retrieval across multiple formats |
| Integration with existing enterprise systems | Enterprise SDKs and connectors | Mature access controls, auditing, and connector support |

### Next Steps

The next chapter examines how to keep agents running reliably in production, with particular attention to system architecture, resilience, cost, and performance.

---

**Next chapter**: [Chapter 9 AgentOps and Production Deployment](../09_agentops/README.md)
