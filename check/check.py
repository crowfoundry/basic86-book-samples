#!/usr/bin/env python3
"""Runs every example and answer and compares what it prints with the book:
the output box under each example, and the EXPECT lines of each task.
Programs that panic on purpose must stop with exit code 101. Every program
in mistakes/ must be refused by rustc. Task starters are not checked: they
are unfinished on purpose.

Usage, after `cargo build --all-targets`: python3 check/check.py
"""
import json, pathlib, subprocess, sys, tempfile

here = pathlib.Path(__file__).resolve().parents[1]
exe = ".exe" if sys.platform == "win32" else ""
data = json.loads((here / "check/programs.json").read_text(encoding="utf-8"))
programs = data["programs"]
problems = []

for p in programs:
    folder = "examples" if p["kind"] == "example" else ""
    binary = here / "target/debug" / folder / (p["name"] + exe)
    stdin = (here / p["stdin"]).read_text(encoding="utf-8") if p["stdin"] else ""
    try:
        r = subprocess.run([binary], input=stdin, capture_output=True, text=True, encoding="utf-8", timeout=30)
    except subprocess.TimeoutExpired:
        problems.append(f"{p['name']}: still running after 30 s")
        continue
    if r.returncode != p["exit"]:
        problems.append(f"{p['name']}: exit code {r.returncode}, expected {p['exit']}\n{r.stderr.strip()[:300]}")
    if p["expected"] is None:
        continue
    got = [line.rstrip() for line in r.stdout.rstrip("\n").split("\n")]
    want = [line.rstrip() for line in p["expected"].split("\n")]
    if got != want:
        problems.append(f"{p['name']} ({p['where']}): output differs\n  book: {want!r}\n  got:  {got!r}")

mistakes = sorted((here / "mistakes").glob("*.rs"))
with tempfile.TemporaryDirectory() as tmp:
    for m in mistakes:
        r = subprocess.run(["rustc", "--edition", "2024", "--emit=metadata", "--out-dir", tmp, m],
                           capture_output=True, text=True)
        if (r.returncode == 0) != (m.stem in data["rustc_accepts"]):
            problems.append(f"mistakes/{m.name}: rustc {'accepts' if r.returncode == 0 else 'refuses'} it")

for p in problems:
    print("PROBLEM:", p)
print(f"{len(programs)} programs run, {len(mistakes)} mistakes checked, {len(problems)} problems")
sys.exit(1 if problems else 0)
