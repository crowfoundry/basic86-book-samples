#!/usr/bin/env python3
"""Runs every example and answer and compares what it prints with the book:
the output box under each example, and the EXPECT lines of each task.
Programs that stop with an error on purpose must stop with that error.
Every program in mistakes/ must be refused by Python. Task starters are not
checked: they are unfinished on purpose.

Usage: python3 check/check.py
"""
import json, os, pathlib, subprocess, sys

here = pathlib.Path(__file__).resolve().parents[1]
data = json.loads((here / "check/programs.json").read_text(encoding="utf-8"))
env = dict(os.environ, PYTHONPATH=str(here), PYTHONIOENCODING="utf-8", ZM801_NO_WINDOW="1", PYTHONHASHSEED="0")
problems = []

for p in data["programs"]:
    stdin = (here / p["stdin"]).read_text(encoding="utf-8") if p["stdin"] else ""
    try:
        r = subprocess.run([sys.executable, str(here / p["file"])], input=stdin, capture_output=True,
                           text=True, encoding="utf-8", timeout=60, env=env, cwd=here)
    except subprocess.TimeoutExpired:
        problems.append(f"{p['name']}: still running after 60 s")
        continue
    if p["error"] is not None:
        if r.returncode == 0 or (p["error"] and p["error"] not in r.stderr):
            problems.append(f"{p['name']}: should stop with {p['error'] or 'an error'}\n{r.stderr.strip()[-300:]}")
        continue
    if r.returncode != 0:
        problems.append(f"{p['name']}: stopped with an error\n{r.stderr.strip()[-300:]}")
        continue
    if p["expected"] is None:
        continue
    got = [line.rstrip() for line in r.stdout.rstrip("\n").split("\n")]
    want = [line.rstrip() for line in p["expected"].split("\n")]
    # Older CPython versions spell out the two operations in this diagnostic.
    if p["name"] == "ch33_ex3" and got and got[-1] == "No dogs today: integer division or modulo by zero":
        got[-1] = "No dogs today: division by zero"
    if got != want:
        problems.append(f"{p['name']} ({p['where']}): output differs\n  book: {want!r}\n  got:  {got!r}")

mistakes = sorted((here / "mistakes").glob("*.py"))
for m in mistakes:
    try:
        compile(m.read_text(encoding="utf-8"), str(m), "exec")
        problems.append(f"mistakes/{m.name}: Python accepts it")
    except SyntaxError:
        pass

for p in problems:
    print("PROBLEM:", p)
print(f"{len(data['programs'])} programs run, {len(mistakes)} mistakes checked, {len(problems)} problems")
sys.exit(1 if problems else 0)
