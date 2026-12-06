import os

ENTRY = (
    "My codebase is held together by a comment from 2021 that says 'temporary', "
    "and deleting that line would take down production."
)
assert 1 <= len(ENTRY) <= 199, "entry must fit the gate"
assert ENTRY.strip(), "entry must not be only white space"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
