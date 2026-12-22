## Chapter Summary

**An agent can improve only as far as its feedback is reliable. Make sure the evaluation can be trusted, then decide whether to change the prompt, change the workflow, or train the model.**

- **Learning from feedback (7.1)**: RLHF and RLAIF differ in where the feedback comes from. Process supervision shows which step went wrong. The results of an agent’s actions can often be checked by a program, so tests and API responses are also important training signals.
- **Evaluation (7.2)**: If a program can check the final state, don’t use a model judge. Calibrate model judges against human experts before relying on them. Public benchmarks contain errors and degrade over time, so base release decisions on your own evaluation set and audit it regularly.
- **Trajectory analysis (7.3)**: To locate a failed step, record every decision, tool call, and result. An agent’s explanation of its own decision is only a clue. Verify it with replays and counterfactual experiments.
- **Continual learning (7.4)**: Reuse experience first, then adjust prompts and workflows. Update weights only for problems that are frequent and stable. Keep the original trajectories when you consolidate memory.
- **Reasoning (7.5)**: The benefit of extra reasoning varies by task, and too much can cause timeouts. Concentrate the budget on steps where mistakes are costly and results can be verified.

Together, these practices form a loop. Failures in production enter the evaluation set, and the evaluation set tests every change. The next chapter compares development frameworks for putting them into practice.

---

**Next chapter**: [Chapter 8 A Survey of Development Frameworks](../08_frameworks/README.md)
