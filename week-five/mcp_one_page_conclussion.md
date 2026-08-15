# Week five - MCP, skills, and subagents conclusion

This document is the "one-pager" for the fifth week of learning courses, it includes a short conclusion of what is the difference that I (Fede) understand for MCP, skills, and subagents. Today the study day consisted in exploring the official MCP (modelcontextprotocol.io) documentation.

# Single line definitions

## Model Context Protocol (MCP)

MCP is a standard for connecting AI applications to local/remote servers that enhances and improves them with additional features like tools, resources, documentation, and scripts.

### A real example

The Figma MCP allows an AI application, such as Cursor/VSC, to Figma, a design and UX/UI application for creating user interfaces, and directly generate the UI components in multiple frameworks from the design. I used this MCP multiple times when developing websites.

### When it's the right choice?

"Does my team needs to share a set of tools and documents for our agentic environments?" If that question's answer is yes, then, creating a local or remote MCP is the right choice.

## Skills

Skills is a standard that allows giving a role with specific habilities and capabilities to an AI agent. It is a package of acknowledgement to allow reusing context. It can include different files and scripts to give the agent those capabilities.

### A real example

The Lark Expert skill is a skill bundle that allows giving the context and capabilities to an AI agent to answer or guide in any Lark field, whether related to instructions to use a feature, documentation, answering a question or doubt, or guiding in a Lark implementation. It is a package that includes a set of files and instructions that I worked on, improved, and tested with real cases.

### When it's the right choice?

"Does this prompt/context/workflow repeats in most of my working sessions?" If the answer is Yes, then it may need to be packaged into a skill.


## Subagents

Subagents allows an agent to execute multiple tasks in separated contexts and environments by triggering different execution threads, that can work in parallel, sequential like a pipeline, or in a dependency order, being orchestrated by the parent agent.

### A real example

Recently, while working in the GEB Organizational documentation and databases, I used three subagents with three different roles: a cartographer, a writer, and a reconstructor. They had different tasks to do on the documentation of the repository, such as mapping the current state, files, and the next steps for the next agent; writing new documentation, databases, and scripts; and reconstructing them from an "offline-capsule" respectively.

### When it's the right choice?

"Should I work on multiple steps for a task and fuse the results?", "How can I work with parallel workflows using the context in the most efficient way?" The answer to both of these questions is the subagents approach.

# How the three are related

An AI agent may trigger differenet subagents to work in parallel on multiple objectives when working in a task or mission. Each one of those subagents have a separated context and may use different skills for they own goals. Those skills can consume MCP to access tools, documentation, and support prompts to achieve the results in the best way.