## Chapter Summary

Agents can improve by learning from human and AI feedback, evaluating performance across several dimensions, and using production experience to correct mistakes. Experience replay, self-correction, and data collected during operation support this cycle. Reasoning models add another choice for each task, from a quick response to extended deliberation.

### Key Concepts

* **RLHF**: Reinforcement learning from human feedback aligns behavior with human intent.
* **RLAIF**: Reinforcement learning from AI feedback reduces manual labeling costs.
* **Process supervision**: Rewards individual reasoning steps as well as the final outcome.
* **Evaluation framework**: Measures multiple dimensions, including success rate, trajectory accuracy, execution efficiency, and hallucination rate.
* **Benchmarks**: Standardized evaluation frameworks such as AgentBench, GAIA, and SWE-bench.
* **LLM-as-a-Judge**: Automates the review of execution trajectories.
* **Lifelong learning**: Enables agents to improve continually through interaction.
* **Data flywheel**: Monitor production → turn failures into tests → use the results to drive improvements.
* **Extended / Adaptive Thinking**: Improves task accuracy by allowing more time for reasoning (test-time compute).
* **Tiered reasoning strategies**: Dynamically adjust reasoning depth to task complexity, balancing cost and quality.
* **Deliberative Alignment**: The model actively consults safety guidelines as it reasons.

### Next Steps

The next chapter puts these techniques into practice with development frameworks for individual agents and multi-agent systems.

---

**Next chapter**: [Chapter 8 A Survey of Development Frameworks](../08_frameworks/README.md)
