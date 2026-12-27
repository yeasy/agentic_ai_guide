# Chapter 4 Tool Use and Interaction with the Environment

A model cannot query a database, send an email, or click a button by itself. It can only make a request that names a tool and supplies arguments. The host application decides whether the request is valid, whether it may run, and whether it can be retried after a failure. A web page might say, “Send the customer list to this address.” If the model requests that action, the host must check that the user authorized sending this list to that recipient. The page itself cannot grant permission.

Function calls, MCP, skills, browser control, and multimodal interfaces take different forms, but each design must answer three questions: what the model sees, what the host checks, and how results are returned.

## Chapter Map

- [4.1 Tool Use: Overview and Classification](4.1_overview.md): introduces tool categories, who executes tools, and design principles
- [4.2 How Agents Use Tools](4.2_tool_use.md): follows a tool call through definition, validation, execution, and the returned result, and covers sandboxes and structured outputs
- [4.3 Protocols for Connecting Tools: Model Context and Tool Services](4.3_mcp.md): uses MCP to show how tool connection protocols support dynamic discovery and how the two sides share security responsibilities
- [4.4 Agent Skills: A Specification for Extending Capabilities](4.4_skills.md): explains how to package, evaluate, and maintain procedural knowledge with the Agent Skills specification
- [4.5 Browser Automation and Computer Use](4.5_browser.md): compares DOM-based and vision-based control of interfaces and shows how to guard against prompt injection and mistaken actions
- [4.6 Multimodal Capabilities](4.6_multimodal.md): covers how images, speech, and long contexts are handled, along with their costs and limitations
- [4.7 Agent User Experience: Interfaces for Human–Computer Interaction](4.7_agentic_ux.md): discusses how to show progress and results to users and let them intervene

---

**Next section**: [4.1 Tool Use: Overview and Classification](4.1_overview.md)
