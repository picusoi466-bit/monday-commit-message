# The Monday Morning Commit Message (u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
# Writes the one-sentence entry to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
# Gate: 1 to 200 UTF-8 characters, not only whitespace.
import os

TEXT = "fix(prod): revert Friday's 5pm hotfix, which fixed nothing, broke everything, and kept quiet about it all weekend"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
