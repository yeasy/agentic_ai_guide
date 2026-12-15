# Chapter 4 Tool Use and Interaction with the Environment

Tools let an agent look up information, perform calculations, and change the state of external systems. This chapter covers tool design, function calling, the Model Context Protocol (MCP), code execution, computer use, and multimodal interaction.

## Learning Objectives

By the end of this chapter, you should be able to

1. **Explain** the core mechanisms and design principles of tool use
2. **Connect** an agent to tools through function calls and standard protocols
3. **Set up** secure environments for code execution and computer use
4. **Combine** text, image, and audio inputs

## Chapter Map

The sections trace a tool call from its definition to the way a user sees and controls its effects.

- `4.1` introduces tool categories and criteria for deciding whether to implement a capability as a tool
- `4.2` explains how function calling works, how to validate arguments, and how to report errors back to the model
- `4.3` uses MCP to illustrate how tool connection protocols enable a shift from static integration to dynamic discovery
- `4.4` explains how the Skill specification packages domain knowledge into reusable capabilities that agents can load incrementally
- `4.5` covers ways to interact directly with the environment, including browser automation and Computer Use
- `4.6` explains how multimodal input and output expand what agents can perceive and express
- `4.7` covers how agents present tool results to people and how to design that interaction

---

**Next Section**: [4.1 Tool Use: Overview and Classification](4.1_overview.md)
