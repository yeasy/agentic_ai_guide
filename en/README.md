# Agentic AI Guide

Learn to develop, evaluate, and govern agents, from single-agent design to multi-agent collaboration.

**[Read online](https://baohua.ai/books/agentic_ai_guide/en/)** · [Chinese edition](https://baohua.ai/books/agentic_ai_guide/) · [GitBook (Chinese)](https://yeasy.gitbook.io/agentic_ai_guide/di-yi-bu-fen-dan-ti-zhi-neng-jia-gou/01_paradigm)

[Contents on GitHub](https://github.com/yeasy/agentic_ai_guide/blob/main/en/SUMMARY.md) · [Download PDF](https://github.com/yeasy/agentic_ai_guide/releases/download/preview-pdf/agentic_ai_guide-en.pdf)

<a href="https://baohua.ai/"><img src="cover.png" width="210" alt="Agentic AI Guide cover"></a>

## About This Book

A conversational model answers questions. An agent takes on a task: it plans the steps, calls tools, and adjusts as results arrive. That raises new engineering questions: how to break work down, how to manage memory and permissions, how to tell whether a result can be trusted, and how to recover from failure.

This book covers how agents work, how several agents collaborate, the main frameworks, and how to evaluate, operate, and govern agents in production.

## Where to Start

- **New to agents** · Start with [Chapter 1, The Agent Paradigm](01_paradigm/README.md) to learn how an agent plans a task, calls tools, and uses the results to decide what to do next.
- **Building an agent** · Read [ReAct](02_reasoning/2.3_react.md) and [How Tool Use Works](04_tools/4.2_tool_use.md) first. Use a familiar language model API to connect a tool for a query task, then inspect each call and its return value. To practice offline first, run `python3 -m unittest discover -s tests -p test_offline_smoke.py -v` from the repository root. The [tool loop test cases](https://github.com/yeasy/agentic_ai_guide/blob/main/tests/test_offline_smoke.py) show how the loop records the result of an addition call and what error it reports when the termination action is missing.
- **Selecting technologies and reviewing production readiness** · Use the [Framework Selection Guide](08_frameworks/8.1_ecosystem.md) to compare candidate architectures, then use the [Production Readiness Checklist](09_agentops/9.8_experiment_to_production.md) to determine whether a pilot is ready for deployment.
- **Evaluating pilot investments and governance** · Read [Autonomy and Monitoring](09_agentops/9.9_autonomy_metrics.md) first to define the scope of authorization and the conditions for human intervention. Then establish cost and benefit baselines, assign governance responsibilities, and check whether users can undo actions before assessing the risks of expanding the pilot.

This book assumes a basic understanding of AI and large language models. For a grounding in the fundamentals, read [*AI for Beginners*](https://baohua.ai/books/ai_beginner_guide/en/). To practice designing prompts, see the [*Prompt Engineering Guide*](https://baohua.ai/books/prompt_engineering_guide/en/).

<details>

<summary>Reading Path for Executive Decision-Makers</summary>

1. [Define acceptable levels of autonomy and thresholds for escalation](09_agentops/9.9_autonomy_metrics.md). Establish authorization levels, points for human intervention, and success metrics.
2. [Establish cost, performance, and ROI baselines](09_agentops/9.4_optimization.md). Assess unit economics using samples from actual operations.
3. [Assign responsibility for enterprise governance and operations](09_agentops/9.5_enterprise.md). Designate owners for permissions, auditing, compliance, and incident response.
4. [Design interactions that users can understand and undo](04_tools/4.7_agentic_ux.md). Verify that users can understand the system’s behavior, reverse actions, and take over safely.
5. [Review alignment and long-term externalities](11_future/11.2_alignment.md). Reassess goal drift, misuse, and systemic risks before expanding autonomy.

</details>

<details>

<summary>Book Structure and Reading Paths by Role</summary>

- **Single-Agent Architecture (Chapters 1–4)** · Explore perception, reasoning, planning, memory, and tool calling. Learn common patterns such as ReAct and Plan-and-Execute.
- **Collective Intelligence and Evolution (Chapters 5–7)** · Study multi-agent collaboration, communication protocols, social simulation, and methods for learning from feedback, evaluating agents, and improving them continuously.
- **Engineering Practices and Deployment (Chapters 8–10)** · Compare frameworks for chain-based and graph-based workflows, data-driven RAG, and multi-agent orchestration. Learn AgentOps and agent programming practices.
- **Future Directions (Chapter 11)** · Understand the limits of safety, ethics, and value alignment, and explore technical paths toward artificial general intelligence.
- **Appendix (Chapter 12)** · Look up terminology, research papers, the AGENTS.md specification, case study templates, and checklists.

| Reader | Reading Order | Focus |
| --- | --- | --- |
| **AI engineers** | Chapters 1–4 → Chapters 8–10 | How individual agents work, frameworks, and AgentOps |
| **Technical leads** | Chapters 1–2 → Chapters 5–6 → Chapter 8 | Multi-agent collaboration architectures and framework selection |
| **Product managers** | Chapters 1–2 → Chapter 5 → Chapter 11 | Evaluating product designs based on capability limits and collaboration patterns |
| **Researchers and students** | Chapters 1–7 → Chapter 11 | Principles of agent architecture, evaluation methods, and research directions |

For information that changes frequently, such as model availability, APIs, protocols, and benchmarks, see the [Verification Table for Changing Facts](12_appendix/12.5_volatile_facts.md). Entries are reviewed on a 30-day validity cycle. If the main text differs from the table, consult the linked official sources and the conflict status listed in the table.

</details>

## Further Reading

<details>

<summary>Related Books in the Series</summary>

- [*Context Engineering Guide*](https://baohua.ai/books/context_engineering_guide/en/) · Explore context management and memory architectures for agents in depth.
- [*Claude Technical Guide*](https://baohua.ai/books/claude_guide/en/) · Practice tool calling, MCP, and agent programming with Claude.
- [*AI Security Guide*](https://baohua.ai/books/ai_security_guide/en/) · Learn about secure agent system design and offensive and defensive security practices.
- [*OpenClaw Guide*](https://baohua.ai/books/openclaw_guide/en/) · Use OpenClaw as a case study to understand how to implement and use open-source agents.
- [*LLM Internals*](https://baohua.ai/books/llm_internals/en/) · Explore the principles and architectures of the large language models behind agents.
- [*Harness Engineering Guide*](https://baohua.ai/books/harness_engineering_guide/en/) · Study the infrastructure that supports agent execution, observability, and governance in depth.
- [*Software Engineering in the Age of AI*](https://baohua.ai/books/ai_software_engineering_guide/en/) · Deliver reliable software with coding agents.

</details>

## Feedback and Contributions

Report errors or suggest improvements through [GitHub Issues](https://github.com/yeasy/agentic_ai_guide/issues), [submit a pull request](https://github.com/yeasy/agentic_ai_guide/pulls) to improve the content, or star the book’s [GitHub repository](https://github.com/yeasy/agentic_ai_guide).

<details>

<summary>Local Reading and PDF Preview</summary>

After installing [mdPress](https://github.com/yeasy/mdpress), start the local preview from the repository root, then open `http://localhost:9000`.

```bash
brew install --cask yeasy/tap/mdpress-cli
mdpress-cli serve
```

The [PDF preview of the default branch](https://github.com/yeasy/agentic_ai_guide/releases/download/preview-pdf/agentic_ai_guide-en.pdf) updates as changes land on the main branch. Official editions are available on the releases page.

</details>

## License

This book is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

You may share and adapt the work as long as you give credit, use it only for noncommercial purposes, and distribute adaptations under the same license.
