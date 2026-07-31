---
name: handover-builder
description: >-
  Generate a handover — a typed receipt and evidence-of-work record — from the work just done (git
  staged changes, or named commits) plus context from the prompt. Fills a handover template with the
  delta, the object handed over and its content hash, the checks performed, the source commit, and,
  if named, the receiver. Use this whenever the user wants to generate a handover, a work receipt, a
  hand-off, or an evidence-of-work record — e.g. "generate a handover", "make a receipt for this
  work", "hand this off to Toya", "issue the day's handover", "create a work receipt for what we just
  did" — even if they don't name the template or say "skill". Also use it to review, check, or
  validate an existing handover against the template format, or to edit one — trigger on "review this
  handover", "check my handover against the format", "is this handover valid/compliant", or "fix this
  handover". In review mode it reports the adjustments needed and does not change the file unless the
  user approves.
---

# Handover Builder

Produce a handover: a typed object recording what work was done, the object it hands over (with a
content hash), what was checked, and who it goes to — a receipt and evidence artifact.

The value is faithful evidence. The delta, checks, and hashes must reflect what actually changed
(read it from git), not a summary invented from the prompt. Name any gap as an open question; never
fabricate a check, a hash, or a file that wasn't touched.

## Mode: create or review

Detect which from the prompt:

- **create** (default): build a new handover from the work done → follow steps 1–4 below.
- **review**: check an existing handover file against the template format → follow "Reviewing an
  existing handover" at the end. Review is **read-only by default**: it lists the adjustments and
  asks before changing anything.

## 1. Gather inputs

Establish these, then batch anything you must ask into one short list (don't ask one at a time):

- **work done** — from the prompt and your own context of this session. If you can't describe the
  work concretely, ask the user for a short description of what was accomplished.
- **evidence source** — one of:
  - **staged** (default if there are staged changes): `git diff --staged --stat` and
    `git status --porcelain` to enumerate the changed files; `git diff --staged` for detail.
  - **committed**: ask the user which commit(s), then `git show --stat <commit>` and
    `git log --format='%H %s' <range>` to enumerate the changes and capture the source commit hash(es).
  Use the real file list and real commit hashes — do not guess them.
- **receiver** — only if the handover is *for* someone: take that someone from the prompt. If none is
  named, leave the receiver null (a handover without a named receiver is valid).
- **world** and **company_id** — if the repo/prompt doesn't make them obvious, ask the user.
- **handover name/id** — if the user wants a specific name, take it from the prompt; otherwise ask
  whether they want one. If they don't, generate an id (e.g. `HND-<slug-of-work>-<YYYYMMDD>`).

## 2. Analyze the work

From the git evidence build:

- **delta** — one line per change: the files/areas touched and what each accomplished, grounded in
  the staged diff or the commit(s).
- **object_ref** — the thing handed over: an `id`, a `version`, and a `content_hash` when it's a
  concrete file (hash its bytes, or its canonical JSON form if it's a structured object). If there's
  no single hashable object, describe the deliverable and set `content_hash` null with a note. Any
  hash is a bare lowercase 64-char hex string (no `sha256:` prefix) — see step 3.
- **checks_performed** — the verification actually run (tests, validators, builds) with results. If
  nothing was run, say so plainly — do not invent a passing check.
- **source** — the canonical source path plus the commit hash(es) the user gave, or "staged (uncommitted)".

## 3. Fill the template

Read `resources/handover-template.json` and fill every field: identity (`world`, `company_id`,
`handover_id`, `state: "issued"`, `issued_at` = now), `sender`, `receiver` (only if named),
`object_ref`, `delta`, `checks_performed`, `source`, `unresolved_questions`, `known_failures`, and
`receiver_acceptance_test` (how the receiver would verify it, or null).

- `must_not_cross` must always include `private_reasoning` plus secrets and credentials — those never
  belong in a handover. Reference any secret by name only; never inline a value.
- Compute `content_hash` **last**, over the whole object with `content_hash` excluded, using the
  canonical rule: `sha256(json.dumps(obj, sort_keys=True, separators=(",",":"), ensure_ascii=False))`.
  Recompute it after any edit so the hash always matches the content.
- **Hash format:** write every hash — this field and `object_ref.content_hash` — as a **bare
  lowercase 64-character hex string**, with no `sha256:` prefix and no uppercase, matching the
  convention of the handovers already in use.

## 4. Write and report

Write the file as `<handover-id>.handover.json` into the repo's existing handover/receipts directory
if there is one, else the current directory — and say where. Then report: the handover id, the object
and its hash, the receiver (or that there's none), the file list the delta was built from, the source
commit(s), and any open questions you left for the user to resolve.

## Reviewing an existing handover

When the user wants to review, check, validate, or edit an existing handover, read the file and the
template `resources/handover-template.json`, then check compliance. **Do not edit the file during
review.** Check:

1. **Parses** as JSON (report the parse error if not).
2. **Fields** — every template field is present; flag missing fields and unexpected extra ones.
3. **Values** — `state` is a known value; `world` and `company_id` are set (flag nulls unless the
   handover intentionally leaves them as open questions); `must_not_cross` includes `private_reasoning`
   plus secrets/credentials; no secret or credential **value** is inlined anywhere.
4. **Hash format** — `content_hash` and `object_ref.content_hash` are bare lowercase 64-char hex (or
   null), with no `sha256:` prefix.
5. **Hash integrity** — recompute `content_hash` over the object with `content_hash` excluded
   (`sha256(json.dumps(obj, sort_keys=True, separators=(",",":"), ensure_ascii=False))`) and confirm
   it matches the stored value. A mismatch means the content changed after the hash was set — flag it.
6. **Evidence sanity** — `delta` and `checks_performed` are present and specific; a check claiming a
   pass with no evidence, or a delta with no source/commit, is a finding.

Then **report a compliance list**: one line per issue with the field, what's wrong, and the fix, plus
an overall verdict (compliant / N adjustments needed). By default **make no changes** — end by asking
the user whether to apply the fixes. Only edit the handover after they say yes; if you do, recompute
`content_hash` last so it matches the edited content.
