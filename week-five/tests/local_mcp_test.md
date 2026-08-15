# Local MCP (Filesystem) executed test

This file is for documenting the input and output of the Local MCP test corresponding to the fifth week of courses, which treats MCP.

## Prompt

_Describe the folder structure of the current directory using filesystem tools_

## Output/Result

Here's the folder structure of skills-study. It's organized as a weekly journal for a "DeepLearning Agent Skills" course, one directory per week:

skills-study/
├── .claude/                         # Claude Code project config
│
├── week-one/                        # Course L5–L7 lessons + first custom skills
│   ├── course-resources/
│   │   ├── L5/  (custom_skills: analyzing-time-series, generating-practice-questions;
│   │   │         data, lecture_notes, sample_outputs)
│   │   ├── L6/  (a Python task-CLI project: src/, tests/, .venv, .claude/skills:
│   │   │         adding-cli-command, generating-cli-tests, reviewing-cli-command)
│   │   └── L7/  (.claude/skills/learning-a-tool, prompts)
│   ├── docs/
│   ├── outputs/
│   └── skills/craftedwell-brand/    # assets/logos, references
│
├── week-two/                        # handover-builder skill + evals
│   ├── handover-builder/            # the skill (evals, resources)
│   ├── handover-builder-workspace/  # eval runs
│   │   └── iteration-1/eval-{0,1,2}/{with_skill,without_skill}/run-1/outputs
│   └── evidence/
│
├── week-three/                      # Repeat of L6 (task-CLI) and L7 lessons
│   ├── L6/  (src/, tests/, .claude/skills: adding-cli-command, …)
│   └── L7/  (.claude/skills/learning-a-tool, prompts)
│
├── week-four/                       # readme-builder skill
│   ├── readme-builder/  (evals, resources)  ← SKILL.md modified in working tree
│   └── readme-builder.zip
│
└── week-five/                       # (present, currently empty of tracked content)

Notable patterns:

Each skill follows the standard Anthropic layout: a SKILL.md plus resources/, references/, assets/, and often an evals/ folder.
week-two contains a full eval harness — a with_skill vs without_skill A/B comparison across three eval cases.
week-one/L6 and week-three/L6 are the same Python task-CLI project (the L6 copy in week-one includes a .venv, .pytest_cache, and __pycache__ — which is why the raw recursive tree ballooned past the size limit).

Note: week-five/ exists but appears to hold no tracked files yet, and week-four/readme-builder/SKILL.md currently has uncommitted changes.

Want me to drill into any particular week or skill?