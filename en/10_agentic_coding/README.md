# Chapter 10 Agentic Coding in Practice

A coding agent can carry out a chain of development actions on its own: find code, edit files, run tests, and revise based on the results. Developers spend more of their effort stating requirements clearly and judging whether the results can be trusted. One PR on the Claude Code team went through more than 50 rounds of automated review and fixes overnight. The agents kept working, but the change did not converge (see 10.5.2.4).

This chapter asks one question throughout: once developers hand execution to an agent, how do they keep the results correct, the process under control, and the lessons learned?

## Chapter Roadmap

- [10.1 The Shift in Programming Paradigms](10.1_paradigm.md): Compares vibe coding with agentic coding and explains how developers’ work changes and which skills remain essential
- [10.2 How Agentic Coding Works](10.2_loop.md): Uses runnable code to explain the agent loop, including tool calls, stop reasons, failure handling, and context management
- [10.3 Common Tools](10.3_tools.md): Compares where major coding agents run, their instruction files, and their permission controls
- [10.4 Development Methodology](10.4_workflow.md): Organizes a task from planning and decomposition through execution and review, combined with spec-driven and test-driven development
- [10.5 Engineering Practices](10.5_best_practices.md): Manages context, scales review by risk, configures permissions and hooks, and turns lessons into tests, rules, and skills

> 💡 For how coding agents fit into the full software life cycle, from requirements through verification, evaluation, and release, see [*Software Engineering in the Age of AI*](https://baohua.ai/books/ai_software_engineering_guide/en/).

---

**Next section**: [10.1 The Shift in Programming Paradigms](10.1_paradigm.md)
