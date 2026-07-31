# Handover HND-DEMO-001

## Metadata

| Field | Value |
|-------|-------|
| Handover ID | HND-DEMO-001 |
| To | Toya |
| From | federicomizzau <federicomizzau.77@gmail.com> |
| Date | 2026-07-31 |
| World | geb |
| Company ID | geb |
| Repository | handover-fixtures/staged-1 |
| Branch | main |
| Commit state | No commits yet — work is staged but not committed |

## Summary

A small parser utility is being introduced. This handover covers the currently
staged (not yet committed) work in the repository: an initial project README and
the first source file containing a `parse` function. Nothing has been committed
yet, so the entire change set lives in the git staging area (index).

## Repository state

- Branch: `main`
- HEAD: none (repository has no commits yet)
- Remote: none configured
- All work is **staged/uncommitted**. To make it permanent, the recipient must
  create the initial commit.

## Changed files

Two new files are staged, adding 5 lines total.

| Status | File | Lines added |
|--------|------|-------------|
| Added (new file) | `README.md` | 3 |
| Added (new file) | `src/parser.py` | 2 |

### `README.md` (new)

Project readme introducing the repository as a small parser utility.

```markdown
# Demo

A small parser utility.
```

### `src/parser.py` (new)

Defines a single function `parse(x)` that strips surrounding whitespace from its
input and lowercases it.

```python
def parse(x):
    return x.strip().lower()
```

## Full staged diff

```diff
diff --git a/README.md b/README.md
new file mode 100644
index 0000000..1a2245b
--- /dev/null
+++ b/README.md
@@ -0,0 +1,3 @@
+# Demo
+
+A small parser utility.
diff --git a/src/parser.py b/src/parser.py
new file mode 100644
index 0000000..046aaed
--- /dev/null
+++ b/src/parser.py
@@ -0,0 +1,2 @@
+def parse(x):
+    return x.strip().lower()
```

## How to pick up this work

1. Open the repository at `handover-fixtures/staged-1`.
2. Confirm the staged content with `git status` and `git diff --cached`.
3. Create the initial commit, e.g. `git commit -m "Add parser utility and README"`.

## Notes and open items

- `parse(x)` assumes `x` is a string (relies on `.strip()` / `.lower()`); no
  type checking or error handling is present.
- There are no tests and no packaging/module metadata (e.g. no `__init__.py`,
  no `pyproject.toml`/`setup.py`).
- The repository has no commit history and no remote configured yet.
