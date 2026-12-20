"""Log tests that pass and fail on the same code, so we know which ones are unreliable."""
import json, sys
from collections import Counter

def unreliable_tests(runs):
    """runs: list of {"commit": str, "test": str, "passed": bool}. Returns tests that both passed and failed on one commit."""
    seen = {}
    for r in runs:
        seen.setdefault((r["commit"], r["test"]), set()).add(r["passed"])
    return Counter(test for (commit, test), results in seen.items() if len(results) == 2)

if __name__ == "__main__":
    for test, count in unreliable_tests(json.load(sys.stdin)).most_common():
        print(f"{count:>3}  {test}")
