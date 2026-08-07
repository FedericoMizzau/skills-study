# readme-builder — Triggering Eval Prompts

Ten realistic prompts used to confirm the [readme-builder](readme-builder/SKILL.md) skill fires when
it should and stays quiet when it shouldn't. Five **should fire**, five **should not**.

Triggering is decided by the skill's `description`, not by repository contents, so these test the
description's precision. They're run with `skill-creator`'s `run_eval.py`, which registers the skill
in `available_skills` and runs `claude -p` on each raw prompt (3 runs each, fires if ≥ 2/3 invoke the
skill). The machine-readable version lives in [eval_set.json](eval_set.json).

The negatives are deliberately *near-misses* — they share keywords or shape with the skill ("README",
"generate … from my code", "delete") but need something else — since obviously-unrelated prompts
don't test anything.

## ✅ Positive — should fire

1. **Plain generate.** "Can you generate a README for this repository? It's a small Python CLI I just
   finished and there's literally nothing documenting it yet."
2. **Generate from content.** "Look through my repo and create a README based on what's actually in
   the code — I don't want to write it by hand from scratch."
3. **Review existing.** "I've already got a README.md in here but it's gone stale since we refactored.
   Can you review it and tell me what's out of date?"
4. **Suggest changes.** "Suggest changes for my repository's README, especially the install section —
   we switched from pip to Poetry a while back and I don't think the commands match anymore."
5. **Implicit / casual.** "there's no readme in this project and my teammates keep asking me how to
   run the thing. can you just write one from the code?"

## ❌ Negative — should NOT fire

6. **Initialize a repo** (broader task, not just the README). "Initialize a new GitHub repository for
   this project, make the first commit, and push it up to my account."
7. **Delete the README** (the opposite action). "Delete my README, I don't want it in the repo
   anymore — just remove the file."
8. **Different doc — CONTRIBUTING** (adjacent, explicitly out of scope). "Write a CONTRIBUTING.md for
   this repo that explains our branch naming and PR review process."
9. **Different doc — API reference from code** (shares 'generate … from my code' shape, wrong
   artifact). "Generate API reference docs from the docstrings in my Python package."
10. **Read & summarize** (consumes the README, doesn't build or review it). "Read my README and give
    me a two-sentence summary of what this project does for a slide."
