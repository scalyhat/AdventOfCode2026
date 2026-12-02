import sys
import importlib

day = int(sys.argv[1])
chapter = int(sys.argv[2])
if len(sys.argv) > 3:
    override = sys.argv[3]
else:
    override = False

DO_PRIMARY = chapter == 1
assert DO_PRIMARY or chapter == 2, "select a real part"

solution = importlib.import_module(f"solution.{day}")

if override:
    source = override
else:
    source = f"./data/{day}"
with open(source) as data:
    print(solution.solve(data, DO_PRIMARY))
