## Chapter Summary

Vibe coding emphasizes rapid experiments. Agentic coding gives an agent responsibility for a sequence of development tasks while the developer sets requirements and verifies the result.

### Comparing the Two Approaches

| Paradigm | Core Idea | Use Cases | Limitations |
|------|---------|---------|--------|
| **Vibe Coding** | Generate code from natural language | Prototyping, learning | Technical debt, maintainability issues |
| **Agentic Coding** | Work with AI as an autonomous development partner | Production-grade development | Requires disciplined engineering practices |

**Key shifts in perspective**:

1. From “I write code” to “I guide AI as it writes code”
2. From mastering syntax to expressing intent clearly
3. From debugging manually to designing verification workflows
4. From individual skills to the efficiency of human–AI collaboration

### Core Concepts of the Agent Loop

| Concept | Key Point |
|------|---------|
| **Agent Loop** | A repeating cycle of thought → action → observation |
| **Stop Sequences** | Make the model pause and wait for tool results |
| **Hidden State** | The substantial amount of information in the context that users cannot see |
| **Agent Harness** | A combination of instructions, tools, and messages |
| **Context Management** | Optimization of the agent’s working memory |

**Key insights**:
1. An agent is a state machine whose behavior can be explained without invoking magic.
2. The context window is a scarce resource that requires careful management.
3. When an agent seems “dumb,” check its hidden state first.
4. Resetting the conversation is the simplest and most effective debugging technique.

### Workflow Essentials

| Workflow Stage | Key Practice |
|-----------|---------|
| Task decomposition | Use the DECOMPOSE framework. |
| Planning | Start in Plan Mode. Prefer reverting to patching. |
| Context | Let the agent find what it needs. Start a new conversation when appropriate. |
| Parallel development | Use Git worktrees to develop in parallel. |
| Testing | Guide the agent with a test-driven development (TDD) workflow. |
| Architecture | Draw diagrams before writing code. |
| Review | Use a checklist for self-review, independently verify evidence of actual behavior, and decide whether human approval is necessary based on the risk of the change. |
| Debugging | Use Debug Mode to test hypotheses. |

### Best Practices at a Glance

| Best Practice | Key Points |
|---------|---------|
| **Prompting** | Use the CLEAR framework, proceed step by step, and request tests along with the code. |
| **Supervision** | Vary the level of supervision and establish checkpoints. |
| **Skills System** | Package domain knowledge and load it on demand. |
| **Hooks System** | Automate lifecycle events and support long-running agents. |
| **Compound Engineering** | Use every mistake as an opportunity to improve the system. |
| **Deliberate Practice** | Build muscle memory and keep improving. |
| **Security Boundaries** | Apply the principle of least privilege and use denylists. |

### Key Concept Checklist

* **Vibe Coding**: An immersive programming style driven by natural language that disregards code details.
* **Agentic Coding**: An approach in which AI acts as an autonomous agent capable of completing the full cycle of understanding, planning, execution, and verification.
* **Agent Loop**: A state machine that cycles through `thought -> tool call -> environmental feedback -> thought`.
* **Stop Sequences**: A key mechanism that forces the model to stop generating output and return control to the host.
* **Agent Harness**: A combination of instructions, tools, and user messages.
* **Context Engineering**: Managing context through rules, skills, and file references. This is a core skill in Agentic Coding.
* **Plan Mode**: Plan before executing. Prefer reverting to patching.
* **DECOMPOSE Framework**: A nine-step method for breaking down tasks.
* **CLEAR Framework**: A five-part structure for designing prompts.
* **Compound Engineering**: Make tacit knowledge explicit so that every mistake helps improve the system.

### Practical Takeaways

* **Tool selection**: Choose tools primarily by the type of task, such as editing multiple files in an IDE, batch processing in a terminal, automating platform workflows, or deploying locally.
* **Workflow improvements**: Shift your focus from syntax and APIs to breaking down requirements, preparing context, and reviewing results against acceptance criteria.
* **Context management**: Avoid loading all files at once. Use `@` to reference specific files or let the agent retrieve them on its own.
* **Automation**: Integrate AI code review tools with CI/CD to make AI part of the review process.

### Common Misconceptions

* **The first attempt should be perfect.** An agent typically revises its work in response to feedback and test results.
* **Another message will fix the code.** When a conversation contains conflicting assumptions, a fresh session or a return to a known checkpoint can be faster. Preserve any changes you need before resetting a working tree.
* **Prompts no longer matter.** Even a capable model needs a clear goal, relevant context, and explicit constraints.

Regular practice helps developers judge when to delegate, when to intervene, and how to verify the work.

**Next chapter**: [Chapter 11: Security, Ethics, and the Future](../11_future/README.md)
