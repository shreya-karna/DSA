"""Execute the embedded examples in all 50 standalone solution files."""
from pathlib import Path
import runpy
import sys

root = Path(__file__).resolve().parents[1]
solutions = sorted((root / "solutions").glob("*.py"))
failures = []
for path in solutions:
    try:
        runpy.run_path(str(path), run_name="__main__")
    except Exception as exc:
        failures.append((path.name, repr(exc)))
if failures:
    print("\nFailures:")
    for name, error in failures:
        print(f"{name}: {error}")
    sys.exit(1)
print(f"\nAll {len(solutions)} solution examples passed.")
