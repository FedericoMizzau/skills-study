---
name: readme-builder
version: 1.1.0
description: >-
  Generate, review, or edit a repository's README.md by analyzing the actual repository content and
  filling a best-practice template. Use this whenever the user wants a README written from their
  repo, or an existing README reviewed or improved — e.g. "generate a README for my repository",
  "create a README based on my repository content", "write a readme from the code", "review my
  README", "suggest changes for my repository README", "improve/update my README" — even if they
  don't say "skill" or name a file. The skill first confirms the working directory is a Git
  repository and stops if it isn't. In review mode it reports suggested changes and only rewrites the
  file after the user approves. Do NOT use this skill to initialize/create a new Git repository
  (that's a broader task), to delete or remove a README, or for non-README docs like API references,
  CONTRIBUTING, or changelogs.
---

# README Builder

Write a README that reflects what the repository *actually is*. The value is accuracy: every claim —
the install command, the run command, the license, the stack — must come from evidence found in the
repo, not from a plausible-sounding guess. When the evidence is missing, say so or ask, rather than
inventing a command that won't run. A README's job is to be the project's front door: one honest,
shorter README beats a padded one full of empty headings.

## 0. Precondition: must be inside a Git repository

This skill only makes sense inside a repo. Before anything else, confirm it:

```bash
git rev-parse --is-inside-work-tree 2>/dev/null
```

If that does not print `true`, **stop** and tell the user plainly, e.g.: "The current directory isn't
a Git repository, so there's no repository content to build a README from. Run this from inside your
repo (or `git init` / clone it first), and I'll pick it up." Do not proceed, and do not create a
repo yourself — initializing a repository is out of scope for this skill.

## Mode: generate or review

Detect from the prompt:

- **generate** (default): no usable README exists, or the user asks to create/generate one → follow
  steps 1–4.
- **review**: the user asks to review, check, improve, or suggest changes for an existing README →
  follow "Reviewing an existing README" at the end. Review is **read-only by default**: it reports
  suggestions and asks before rewriting the file.

If a README already exists and the user's intent is ambiguous, ask whether they want it reviewed or
regenerated rather than overwriting it silently.

## 1. Decide the output location

Default to `README.md` in the **repository root** (find it with `git rev-parse --show-toplevel`). If
the user named a different location, honor it — but it must be **inside the repository**; if they
point outside the repo, say so and confirm before writing. If a README already exists at the target
in generate mode, treat it as review/regenerate input rather than blindly overwriting — surface it
and confirm.

## 2. Explore the repository efficiently

The goal is maximum understanding for minimum reading. Don't read every file — read the *signal*
files and sample the rest. Work in tiers, cheapest first:

**Tier 1 — the map (no file contents).** List the repository's files — both committed and
new-but-uncommitted — while still honoring `.gitignore`:

```bash
git ls-files --cached --others --exclude-standard
```

The flags matter. `--cached` covers tracked files, `--others` adds untracked ones, and
`--exclude-standard` keeps `.gitignore` / `.git/info/exclude` respected (so you still skip
`node_modules`, build output, and secrets). Plain `git ls-files` shows *only committed* files, so a
repo that was just `git init`ed, or one with new files not yet `git add`ed, would come back empty or
half-empty — and you'd build the README for a repo that isn't the one the user actually has. Always
use the full flags.

Reuse that same listing to capture the shape — from this alone you infer the primary language(s) and
the project's layout:

```bash
# top-level entries → layout
git ls-files --cached --others --exclude-standard | awk -F/ '{print $1}' | sort -u
# rough size
git ls-files --cached --others --exclude-standard | wc -l
# dominant extensions → language(s)
git ls-files --cached --others --exclude-standard | sed 's/.*\.//' | sort | uniq -c | sort -rn | head
```

**Tier 2 — the high-signal files (read in full).** These carry the most meaning per byte. Read the
ones that exist:

- **Manifests / build files** — the source of truth for name, version, dependencies, scripts, and
  run/build commands: `package.json`, `pyproject.toml`, `setup.py`, `requirements.txt`, `Cargo.toml`,
  `go.mod`, `pom.xml`, `build.gradle`, `Gemfile`, `composer.json`, `*.csproj`, `Makefile`, etc.
- **Existing docs** — a current `README*`, `docs/`, `CONTRIBUTING*`, `CHANGELOG*`.
- **License** — `LICENSE*` / `COPYING*` (identify the license; don't assert one that isn't there).
- **Entry points & config** — `main.*`, `index.*`, `app.*`, `cli.*`, `src/` entry files, `.env.example`,
  `docker-compose.yml`, `Dockerfile`, CI configs (`.github/workflows/*`, `.gitlab-ci.yml`).

**Tier 3 — targeted sampling (skim, don't exhaust).** If Tiers 1–2 leave gaps, sample a few
representative source files from the main directories to confirm what the code does and how it's
invoked. Prefer reading a directory's entry file over reading all of its files. Stop as soon as the
picture is clear — reading more files rarely changes the README.

This tiered order (map → manifests → targeted samples) is deliberately breadth-first: the manifest
usually answers install/run/deps outright, so a handful of reads covers most repos regardless of size.

## 3. Infer the README content

From the evidence, establish each of these — and note where each came from so you don't fabricate:

- **Name & one-line purpose** — from the manifest name/description, then the code.
- **Longer description (what / why / how)** — the problem it solves and the high-level approach.
- **Tech stack** — from manifests, extensions, and lockfiles.
- **Install steps** — the real commands for this ecosystem (e.g. `npm install`, `pip install -e .`,
  `cargo build`, `go mod download`), including prerequisite runtime/versions if declared.
- **Usage** — the smallest real run/usage example: a script from `package.json`, a CLI entry point, a
  documented command.
- **Configuration** — only if there's a `.env.example` / config file to ground it.
- **Tests** — the actual test command, if a suite/config exists.
- **License** — as declared; if none is declared, say it's unspecified rather than picking one.

If something a core section needs is genuinely undeterminable (e.g. no run command anywhere), leave a
clearly-marked `{{TODO: ...}}` placeholder and list it for the user instead of guessing.

## 4. Write the README and report

Read `resources/readme-template.md` and fill it from your inferences. Keep the sections the evidence
supports and **drop the ones it doesn't** — remove the template's guidance comments and any section
you'd only be padding. Match conventions you observed in the repo (heading style, tone).

Write the file to the location from step 1. Then report concisely: where you wrote it, which sections
you included vs. omitted and why, the key evidence you drew on (which manifest, which license), and
any `{{TODO}}` placeholders or open questions you left for the user to fill.

## Reviewing an existing README

When the user wants to review, check, or suggest changes for an existing README, **do not edit it
yet**. Read the README, then run the Tier 1–2 exploration from step 2 so your feedback is grounded in
the current repo, not just the prose. Compare the two and check:

1. **Accuracy** — do the install/run/test commands, dependencies, and license match what the repo
   actually contains? Stale or wrong commands are the most important findings.
2. **Structure & completeness** — measure against the template: are the core sections (title,
   description, installation, usage, license) present? Flag missing core sections and empty ones.
3. **Clarity** — plain language, a clear one-line purpose up top, working/copy-pasteable commands, no
   unexplained jargon.
4. **Drift** — features or scripts in the code that the README omits, or README claims with no basis
   in the repo.

By default **make no changes** — this report *is* the deliverable. End by asking whether to apply the
fixes, and only edit the README after the user says yes.

### Review output format

Report your findings using **exactly** this structure. A fixed shape (rather than free prose) is what
keeps the output stable across runs — the same repo should yield the same report, not a differently
organized one each time.

```markdown
# Review results

## Metadata

- **Executed at:** mm/dd/yyyy-hh:mm:ss
- **Repository:** <repo name — the basename of `git rev-parse --show-toplevel`>
- **User:** <who ran it; if not given, fall back to `git config user.name`, then the OS user>
- **Skill version:** <the `version` field from this SKILL.md's frontmatter>

## Summary

<3 lines or fewer synthesizing the overall state of the README and the headline finding.>

## Detailed observations

| Observation | Description | Recommended fix |
| --- | --- | --- |
| <short title> | <what's wrong and where> | <the concrete change to make> |
```

Fill the metadata from real values: the timestamp is the actual run time (get it with `date
"+%m/%d/%Y-%H:%M:%S"`), and the user comes from the prompt, else `git config user.name`, else the
device user (`whoami`) — don't invent a name. One table row per observation, ordered most to least
important (accuracy problems above cosmetic ones). If the README is in good shape, say so in the
Summary and leave the table with a single row noting nothing significant was found, rather than
padding it with trivia.

**Worked example** (abbreviated — a real report has one row per finding):

```markdown
# Review results

## Metadata

- **Executed at:** 08/14/2026-15:42:07
- **Repository:** astro-website-example
- **User:** federicomizzau
- **Skill version:** 1.1.0

## Summary

The README is still the stock "Astro Starter Kit: Minimal" boilerplate — the commands are accurate,
but the title and structure don't describe this actual site. 3 changes suggested.

## Detailed observations

| Observation | Description | Recommended fix |
| --- | --- | --- |
| Generic boilerplate title | Title is "Astro Starter Kit: Minimal" with no description of what this site is | Replace with the project name and a one-line purpose drawn from the pages/components |
| Stale project structure | The tree omits `src/pages/join.astro` and `src/components/Navbar.astro` that exist in the repo | Update the tree to reflect the real `src/` layout |
| Leftover starter note | The "Delete this file. Have fun!" line signals the README was never customized | Remove it |
```
