<!--
  README TEMPLATE — reference structure for the readme-builder skill.

  This is a superset. Not every project needs every section. Keep the ones the
  evidence supports and drop the rest — an honest, shorter README beats a padded
  one with empty headings. Ordering below reflects the common shape across the
  freeCodeCamp, dev.to, and Utrecht University guides: identity first, then how
  to run it, then how to go deeper, then the legal/social footer.

  Sections are tagged [core] (almost always include) or [optional] (include only
  when the repo gives you real content for it). Replace every {{placeholder}}.
  Delete these HTML comments from the final file.
-->

# {{Project Title}}

<!-- [core] One sentence: what this project is and who it's for. This is the
     "front door" — a reader decides in seconds whether the project is relevant. -->
> {{One-line description of what the project does.}}

<!-- [optional] Badges — build status, coverage, version, license, downloads.
     Only add badges that reflect real infrastructure (a CI workflow, a package
     registry). Don't invent badges for services the repo doesn't use. 3–6 max. -->
{{badges}}

<!-- [optional] A "hook": screenshot, GIF, or diagram for visual/UI projects.
     Reference an image that actually exists in the repo (e.g. docs/demo.png). -->

## Table of Contents
<!-- [optional] Include only for a long README. Skip it for short ones. -->
- [About](#about)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Tests](#tests)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgments](#acknowledgments)

## About
<!-- [core] The what, why, and how. What problem does it solve, why does it
     exist, and at a high level how does it work? Name the tech stack / main
     dependencies you inferred. A few sentences to a short paragraph. -->
{{Longer description: the problem it solves, the approach, and the main stack.}}

## Features
<!-- [optional] High-level capabilities as a short bulleted list. Ground each
     bullet in something actually present in the code, not aspiration. -->
- {{Feature 1}}
- {{Feature 2}}

## Installation
<!-- [core] Copy-pasteable, ready-to-run steps to get a working setup. Include
     prerequisites (language/runtime versions), how to fetch dependencies, and
     any build step. Derive the exact commands from the project's manifest
     (package.json, pyproject.toml, Cargo.toml, go.mod, etc.). -->
```bash
{{clone + install commands}}
```

## Usage
<!-- [core] The smallest example that shows the project doing its job — a run
     command, a minimal code snippet, or an API call. Prefer one real, working
     example over an exhaustive tour. -->
```bash
{{how to run it}}
```

## Configuration
<!-- [optional] Environment variables, config files, or flags — include only if
     the repo actually has them (e.g. a .env.example, a config schema). List
     each key, what it does, and its default. -->
{{configuration details}}

## Tests
<!-- [optional] How to run the test suite, if the repo has one. -->
```bash
{{test command}}
```

## Project Structure
<!-- [optional] A brief tree of the top-level directories with one line each.
     Useful for larger repos; skip for small ones. -->
```
{{annotated top-level layout}}
```

## Contributing
<!-- [optional] How to propose changes. If a CONTRIBUTING file exists, link it
     rather than duplicating it. -->
{{contribution guidelines or link}}

## License
<!-- [core when a LICENSE exists] State the license and link to the LICENSE file.
     Report the license as found in the repo; do not assert a license the repo
     doesn't declare — say it's unspecified instead. -->
{{License name}} — see [LICENSE](LICENSE).

## Acknowledgments
<!-- [optional] Credits, inspirations, contributors, third-party resources. -->
{{credits}}
