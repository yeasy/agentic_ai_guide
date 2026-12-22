# Chapter 5 Multi-Agent Collaboration Patterns

Several agents can process more information in parallel. They can also duplicate work, compete for resources, and overwrite one another’s changes. On one day at Anthropic, thousands of agents sharing a GitHub API quota hit its limit in 23 of 24 hours, and requests to merge code were rejected along with the rest (see 5.2.6). Each call was reasonable on its own. Together, they drained a resource the whole team depended on.

Collaboration works when responsibilities, handoffs, and decision rights are written down. This chapter compares architectures, then covers roles and workflows, team formation by task, and the decisions that should stay with people.

## Chapter Roadmap

- [5.1 Collaboration Architectures: Hierarchical, Flat, and Dynamic](5.1_architectures.md): Compares sequential, hierarchical, flat, and Mixture-of-Agents architectures, with the costs and suitable tasks for each
- [5.2 Role Assignment and SOP Orchestration](5.2_roles_sop.md): Defines roles, handoff standards, and SOPs, and addresses collective failures such as exhausted shared resources and duplicate execution
- [5.3 Dynamic Team Formation and Adaptive Orchestration](5.3_dynamic_teaming.md): Selects team members by the skills a task requires and handles skill gaps and invalid selections
- [5.4 Human–Agent Collaboration](5.4_hitl.md): Designs approval, feedback, real-time observability, and runtime control so people can check actions before execution and correct course during it

---

**Next section**: [5.1 Collaboration Architectures: Hierarchical, Flat, and Dynamic](5.1_architectures.md)
