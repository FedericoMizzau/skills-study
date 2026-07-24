# Fede Course Notes

# Week 1 \- Agent Skills with Anthropic course \- 24/07

**Skills**  
Skills are folder of instructions that specializes and agent in a standardized way. Skills are composed by a main [SKILL.md](http://SKILL.md) file and additional support files that it may refers to.  
Skills work with **progressive disclosure,** that is, the agent doesn’t load all the skill content into his agent, instead, it only knows what is called i’s Frontmatter, a short description of the skill, and loads the complete content until it discovers that the skill is useful for the task that it was requested to work on.  
They are a lightweight open format for extending agent capabilities, that can be used across all AI compatible agents from every providers.

**Why use skills**  
Packaging  information and instructions that are repeatedly running into prompts, that involves different steps, rules, and document references.  
A skill allows to pack the acknowledgement into a folder that the agents loads and uses only when necessary without needing the user to give the same prompt and orders every time.  
A general-purpose agent, that is a one which code is the universal interface, can be provided with skills to make them have the domain expertise available to them, providing them with the procedural knowledge and company, team, or user-specific context, loaded on demand.  
We provide them with new capabilities with minimal context usage. With a skill we can make the agent perform the tasks in the way that we want, and that’s what differs it from a general prompt.

[**Skill.MD**](http://Skill.MD) **structure and package structure**

A skill is composed by a YAML frontmatter that contains mainly two mandatory fields:

- **Name:** name of the skill.  
- **Description:** description of the skill, tools it access, and when it should be loaded.

Then, in markdown format, the rules and instructions.

A skill folder may also contain a /references folder that contains all supplementary documentation for the main skill file.  
They can also include scripts, assets, and other content for allowing the agent to perform a specific task, knowing how to call and use every external resource.

*Runned a test with the anthropic-skills:analyzing-marketing-campaign skill, loading a CSV file, to see in a practical way how the skill loaded and the work was done correctly without needing to send all the context and instructions.*  
*Then requested an Excel spreadsheet with the test results, activating the /anthropic-skills:xslx skill.*

**Skills are composable**  
We can combine skills to build a complex workflow in which an agent uses multiple skills to deliver an output or perform any task.

**How the skill work**  
The main idea is the *progressive disclosure*: this consist that when the skills are loaded into the agent’s content, it only loads the name and description from the frontmatter, and depending on the task that is requested to the agent, it checks the skills that it has, and then loads the complete skill, also loading in the same way the references and scripts of the skills only if it is necessary, to the context window.

**How the skills fits into the Agentic Ecosystem:**

- **Skills vs MCP**

The MCP connects our system with external systems and data via APIs; the skills can leverage those data and tools provided by the MCP to teach the agent what to do with it and introduce them into our repeatable workflows.

- **Skills vs Tools**

The tools provide agents with essential capabilities to accomplish their tasks. The tools are used under the hood to load the skills and execute the inner orders: the instructions of the skills are executed with tools that the agent uses on demand. 

- **Skills vs Subagents**

The concept of creating children agents that responds to a main agent provides the value of having a fine-grained context and execute parallel tasks with those subagents. The skills here can provide the expertise knowledge to the main agents or any of the subagents, that means, we don’t need to load every skill on the main agent, but instead using and loading it into a single subagent.

**Anthropic’s pre-built skills**  
Claude already comes with a pre-built set of skills to be used at [github.com/anthropics/skills](http://github.com/anthropics/skills)

**Skill creator skill**  
One of the most useful skills provided by the pre-built set of anthropic is the skill creator skill, which basically allows to generalize a repeatable prompt along with it’s context to a reusable skill. It also allows to take an existent skill and modify it.  
In terms of it content, it ensures to use the best practices to create or edit our files, so then the standards are always followed the best way. 

*Tested the skill creator following the example provided in the lesson: creating a brand guidelines skill for marketing purposes, using the mock data and assets provided in the course itself.*  
*Tested the new skill by generating a pptx presentation out of the report made in the first test.*

**Skill structure and best practices**

- **Frontmatter**: YAML, required with name and description.  
  Both fields are required, the description should describe both what the skill does and when to use it, and including specific keywords for the agent.  
  The specifications also allows to include optional fields such as license, compatibility, metadata, and the allowed tools.  
- **Body** **content**: includes input, references, and instructions. Here, there is no underlying format description, but the recommended sections are:  
  - Step by step instructions  
  - Input, output format, examples  
  - Edge cases and reasons to skip  
    

**Best practices:**

- Keeping it under 500 lines.  
- Move detailed reference material to separate files, show only basic content and link to those referenced docs.  
- Keep references one level deep from the [SKILL.md](http://SKILL.md), avoiding nested file references.  
- Keep it clear, concise, and with consistent terminology.  
- Use forward slashes in file paths.  
- If scripts are used, list explicitly all the dependencies.

**Degrees of freedom for the skill**

- **High freedom.** General text based directions with multiple approaches.  
- **Medium freedom.** Instructions with custom pseudocode.  
- **Low freedom.**

**Optional directories for the skills**  
ONLY LOADED when necessary. Allows to include different type of content to be loaded during the progressive disclosure. Helps to keep context efficient.

- **/scripts.**  
- **/references**  
- **/assets**

*Tested the skill-creator skill by requesting an agent (Claude code) to run two sub agents and evaluate two skills provided by the course.*

**Skills Unit Tests**  
The evaluation of the skills is done in a similar way that is done with the software. We can create unit tests for a skill. These tests must be ensured to get human feedback and to re-test with all the models in use. The tests are structured as following:

*{*  
  *"skills": \["generating-practice-questions"\],*  
  *"queries": \[*  
    *"Generate practice questions from this lecture note and save it to output.md",*  
    *"Generate practice questions from this lecture note and save it to output.tex",*  
    *"Generate practice questions from this lecture note and save it to output.pdf"*  
  *\],*  
  *"files": \["test-files/notes.pdf", "test-files/notes.tex", "test-files/notes.pdf"\],*  
  *"expected\_behavior": \[*  
    *"Successfully reads and extracts the input file. For pdf input, uses pdfplumber.",*  
    *"Successfully extracts all the learning objectives.",*  
    *"Generates the 4 types of questions.",*  
    *"Follows the guidelines for each question.",*  
    *"Uses the output structure and the correct output templates.",*  
    *"The latex output successfully compiles.",*  
    *"Saves the generated questions to a file named output."*  
  *\]*  
*}*

**Claude Messages API**  
In order to skills to work, Claude must be equipped with the abilities to generate PDF, access the file system, and code execution. This can be configured in the Settings \> Capabilities option.  
When working with Claude API, it runs on an virtual environment system, and it uses the skills in a different way (the skills doesn’t change).

The **Code Execution Tool** provides the Claude Messages API with a Sandbox in which the code can be executed: run bash commands, and CRUD [files](http://files.It). This environment doesn’t have access to internet, it has pre-installed python libraries, and has different directories that allow upload or download the files from it with the Files API storage. Then, we can upload our skills library to a /skills directory to enable the skills there.

*Tested the Claude Messages API by interacting and using a .ipynb workbook: the first one interacts with the mentioned API to create a skill file in the sandbox environment, then using the same tool, I tested the skill evaluation. The second part of the workbook was a test using the time series analysis skill, uploading an input file, sending the request to the API (using the skill), generating a file with the content as a docx, and then downloading it from the sandbox.*  
   
**Skills with Claude Code**  
The skills can be configured and enabled in a project’s scope by adding the folders in the .claude/skills/ folder. That folder is the PROJECT SCOPED Claude directory, which means running Claude Code in other directory, with a different .claude folder, will not enable the skills until they are also added in the mentioned folder.

*Tested a ToDo list  python application provided by the course, installing its dependencies and then testing three skills related to adding, reviewing, and generating tests for CLI commands. Used the skill to edit a task.*

**Skills with subagents**  
Subagents are a way to efficiently use the context and tokens of an agent. They allow to distribute tasks to parallel run them, and also support the skills specification  
The advantage is that we can give the subagents they own context, not being shared with the other ones neither the parent one.

Subagents and agents with specific roles and objectives  can be created within the .claude/agents/ folder, creating a .md file, and detailing its name, description, available tools, what model it should use, and the skills that it has access to.

*Tested the subagents by running two agents provided by the course: code-reviewer and test-generator-runner, seeing the parallel run and how both agents behave: the first one was used to review the code of the previously created [edit.py](http://edit.py) script for the tasks application, and the second one for generating the mentioned script’s tasks. Then, I tested both subagents again to generate a summary of a [clean.py](http://clean.py) script (provided by the course), identifying the code practices that weren’t followed in it, and executing tests with it to confirm the identified issues.*

**Claude Agents SDK**  
It is a way to create agentic applications using the same harness that Claude does. 

*Worked on  the last lesson’s content: configured and tested a research application composed by 4 different agents: docs researcher, main agent, repository analyzer, web researcher. Configured the learning-a-tool skill provided by the course. Provided the agent with the correct tools. and then configured  the connection with a Notion MCP, testing it  to populate a file with content from the executed app.*

## Anthropic skills reviews:

1. **docx ([https://github.com/anthropics/skills/blob/main/skills/docx](https://github.com/anthropics/skills/blob/main/skills/docx)):**

**When does it trigger:** it triggers when the user includes in a prompt any menton of word documentation, or .docx files, requesting to produce them, or to directly produce formatted documents.  
The skill also intends to be triggered when the user request to edit, find information , comment, or reorganize information from a Word document.   
**What does it loads when running:** when running, initially it loads the main [SKILL.md](http://SKILL.md) file. The other type of content that the skill includes is a /script folder, with scripts to address all the type of tasks that the skill is intended to by manipulating the word documents at a low level at his .XML files, . The main skill file has its instructions divided by the type of task: verifying the output, edit existing documents, creating with docx-js, and addressing comments. The scripts are loaded as required when they are mentioned in the relevant section, i.e. the “Comments” instructions specify to use the helper directory and run the scripts/[comment.py](http://comment.py) script.

2. **slack-gif-creator ([https://github.com/anthropics/skills/blob/main/skills/slack-gif-creator](https://github.com/anthropics/skills/blob/main/skills/slack-gif-creator)):**

**When does it trigger:** the skill is intended to be used for a very specific task, which is creating GIFs for Slack, then, the skill fires when the prompt has a request to create a GIF of X content for Slack.   
**What does it loads when running:** as always, the skill loads first the main [SKILL.md](http://SKILL.md) content, that includes first the slack requirements for the GIF, and then start specifying to execute certain code for the skill core, for drawing graphics working with user images or drawing them from zero, enhancing the generated visuals to achieve better quality in terms of contrast, colors, composition, etc. Then, the skill lists all the available utilities in the skill, which are the scripts available in the /core folder that comes within it, having utilities to build the gif, validate the requirements of the asset, adding smooth motions, and other convenience functions. This is the most important section because all the utilities that are referenced across the first described instructions are loaded when required from the /core folder.

## Final progressive disclosure notes

The progressive disclosure is the mechanism in which an agent discovers its skills and progressively (sequentially) introduces and loads them into his context. The agent firstly reads every frontmatter name and description of his available skills, and then based on the user prompt, it searches for the one that most useful is for achieving his objective and working on his task. Then, the complete [SKILL.md](http://SKILL.md) file of the selected one is loaded, and while reading its instructions, any referenced resource that comes in the folder is loaded.