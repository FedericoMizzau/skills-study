#!/usr/bin/env python3
"""Correct triggering harness for CC 2.1.x.

Unlike skill-creator's run_eval.py (which registers a .claude/commands slash
command the model never auto-invokes), this relies on the skill being installed
as a REAL skill at .claude/skills/readme-builder. For each prompt we run
`claude -p` and check whether the model's action is to invoke the readme-builder
skill via the Skill tool (or Read its SKILL.md). Realistic toolset is allowed so
choosing the skill is a genuine choice, capped at 1 turn = the initial decision.
"""
import json, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor, as_completed

PROJECT = "/Users/development/projects/skills-study"
MODEL = "claude-opus-4-8"
RUNS = 3

def one_run(query):
    cmd = [
        "claude", "-p", query,
        "--output-format", "stream-json", "--verbose",
        "--model", MODEL, "--max-turns", "1",
        "--allowedTools", "Skill,Bash,Read,Glob,Grep",
    ]
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    try:
        p = subprocess.run(cmd, cwd=PROJECT, env=env, capture_output=True,
                           text=True, timeout=90)
    except subprocess.TimeoutExpired:
        return False
    for line in p.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        if e.get("type") == "assistant":
            for c in e.get("message", {}).get("content", []):
                if c.get("type") != "tool_use":
                    continue
                name = c.get("name", "")
                inp = json.dumps(c.get("input", {}))
                if name == "Skill" and "readme-builder" in inp:
                    return True
                if name == "Read" and "readme-builder/SKILL.md" in inp:
                    return True
    return False

def main():
    evalset = json.load(open(sys.argv[1]))
    jobs = []
    with ProcessPoolExecutor(max_workers=10) as ex:
        fut = {}
        for item in evalset:
            for _ in range(RUNS):
                fut[ex.submit(one_run, item["query"])] = item["query"]
        res = {}
        for f in as_completed(fut):
            res.setdefault(fut[f], []).append(f.result())
    out = []
    for item in evalset:
        trig = res[item["query"]]
        rate = sum(trig) / len(trig)
        exp = item["should_trigger"]
        passed = (rate >= 0.5) if exp else (rate < 0.5)
        out.append({"query": item["query"], "should_trigger": exp,
                    "triggers": sum(trig), "runs": len(trig), "pass": passed})
    p = sum(1 for r in out if r["pass"])
    print(json.dumps({"passed": p, "total": len(out), "results": out}, indent=2))

if __name__ == "__main__":
    main()
