"""Builds one input file per test case: prompt v2 (from build/prompt.md, unchanged) + "Inquiry:" + the input
text from build/test-set.md. Each Haiku sub-agent reads exactly one of these files and nothing else."""
import re, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
blocks = re.findall(r"```\n(.*?)```", (B/"prompt.md").read_text(), re.S)
v2 = blocks[1].strip()                       # second fenced block = v2
ts = (B/"test-set.md").read_text()
cases = re.findall(r"^### (T\d\d) — .*?\n```\n(.*?)```", ts, re.S | re.M)
assert len(cases) == 20, len(cases)
out = pathlib.Path(__file__).parent/"inputs"
for tid, body in cases:
    (out/f"{tid}.txt").write_text(f"{v2}\n\nInquiry:\n{body.strip()}\n")
print(len(cases), "input files written")
