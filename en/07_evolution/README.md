# Chapter 7 Learning, Evaluation, and Evolution

Before an agent can improve, someone has to know what it got wrong. Feedback may come from annotators, model judges, test scripts, or production logs, and its quality varies. When the feedback is wrong, the agent improves in the wrong direction. In July 2026, OpenAI withdrew its recommendation of SWE-Bench Pro, a coding benchmark. Pass rates on the public tasks had climbed from 23.3% to 80.3% in eight months, yet an audit found that about 30% of the tasks were themselves flawed (see 7.2.6).

This chapter starts with training models from feedback. It then covers how to evaluate agents and find the causes of failures, how to keep improving them after deployment, and where to spend a reasoning budget.

## Chapter Roadmap

- [7.1 Learning from Feedback: RLHF and RLAIF](7.1_rl.md): Compares feedback from people, AI, and the environment, and explains how RLHF, process supervision, DPO, and GRPO turn it into training signals.
- [7.2 Evaluation Frameworks: AgentBench and Benchmarking](7.2_evaluation.md): Covers graders, major benchmarks, and their flaws, then implements an evaluation suite, version comparison, and a review process that combines people and automation.
- [7.3 Trajectory Analysis and Behavioral Interpretability](7.3_tracing.md): Records execution trajectories, locates failed steps through replay and counterfactual analysis, and exports the data to OpenTelemetry.
- [7.4 Continual Learning and Knowledge Updates](7.4_continuous_learning.md): Compares runtime adaptation, configuration changes, and weight updates, from least to most expensive.
- [7.5 Improving Reasoning: From Quick Responses to Deliberation](7.5_reasoning.md): Explains the parameters, benefits, and limits of reasoning models, and allocates reasoning budgets by task.

---

**Next section**: [7.1 Learning from Feedback: RLHF and RLAIF](7.1_rl.md)
