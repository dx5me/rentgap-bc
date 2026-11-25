"""
check_ready.py  -  THE INSPECTION BAY.

Car analogy: before a car leaves the factory, it goes through inspection.
This script inspects one notebook and tells you if it's ready to merge.

How to use (in the VS Code terminal, with (.venv) showing):
    python check_ready.py task1.ipynb
    python check_ready.py task2.ipynb

It does a COLD START: runs every code cell from top to bottom, in order,
exactly like "Restart + Run All". Then it checks:
  1. No cell crashes
  2. The key numbers match the known right answers
  3. The charts were saved in the outputs/ folder
  4. The written answer is filled in (no ___ blanks left)

Green "READY TO MERGE" = text DX5. Anything red = fix that first.
"""

import json
import os
import sys

import matplotlib
matplotlib.use("Agg")   # draw charts in the background, without opening windows

# What each notebook must produce. Keep these variable names in your notebook!
CHECKS = {
    "task1.ipynb": {
        "values": [("len(high)", 18), ("len(underserved)", 5)],
        "charts": ["outputs/chart_a.png", "outputs/chart_b.png"],
    },
    "task2.ipynb": {
        "values": [("len(groups)", 5)],
        "charts": ["outputs/chart_c.png", "outputs/chart_d.png"],
    },
    "housing.ipynb": {"values": [], "charts": []},
}


def inspect(path):
    name = os.path.basename(path)
    print(f"\n🔍 Inspecting {name}\n")
    if name not in CHECKS:
        print(f"❌ I don't know {name}. Use task1.ipynb, task2.ipynb or housing.ipynb.")
        return False

    notebook = json.load(open(path, encoding="utf-8"))
    cells = notebook["cells"]
    env = {}
    ok = True

    # 1. Cold start: run every code cell in order
    code_cells = [c for c in cells if c["cell_type"] == "code"]
    for number, cell in enumerate(code_cells, start=1):
        lines = [l for l in "".join(cell["source"]).splitlines() if not l.strip().startswith(("%", "!"))]
        try:
            exec("\n".join(lines), env)
        except Exception as error:
            print(f"❌ Code cell {number} crashed: {type(error).__name__}: {error}")
            print("   Fix that cell, then run this check again.")
            return False
    print(f"✅ All {len(code_cells)} code cells ran from top to bottom")

    # 2. Key numbers
    for expression, expected in CHECKS[name]["values"]:
        try:
            got = eval(expression, env)
        except Exception:
            print(f"❌ Couldn't find {expression}. Did you rename a variable?")
            ok = False
            continue
        if got == expected:
            print(f"✅ {expression} = {got}")
        else:
            print(f"❌ {expression} = {got}, but it should be {expected}")
            ok = False

    # 3. Charts saved
    for chart in CHECKS[name]["charts"]:
        if os.path.exists(chart):
            print(f"✅ Chart saved: {chart}")
        else:
            print(f"❌ Missing chart: {chart}")
            ok = False

    # 4. Written answer filled in
    blanks = [c for c in cells if c["cell_type"] == "markdown" and "___" in "".join(c["source"])]
    if blanks:
        print("❌ The written answer still has ___ blanks. Fill them in.")
        ok = False
    elif name != "housing.ipynb":
        print("✅ Written answer filled in")

    print("\n🟢 READY TO MERGE. Commit, push, and text DX5." if ok else "\n🔴 NOT READY YET. Fix the ❌ lines above.")
    return ok


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python check_ready.py task1.ipynb")
        sys.exit(1)
    sys.exit(0 if inspect(sys.argv[1]) else 1)
