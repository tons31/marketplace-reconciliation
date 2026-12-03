import json
from pathlib import Path
from src.reconcile import reconcile

ROOT = Path(__file__).resolve().parent / "datasets"


def read(name):
    return [json.loads(l) for l in (ROOT / name).read_text(encoding="utf-8").splitlines()]


def run():
    variants, cases = read("variants.jsonl"), read("benchmark.jsonl")
    correct = sum(reconcile(c["record"], variants) == c["expected"] for c in cases)
    return {"exact_decisions": correct, "synthetic_cases": len(cases)}


if __name__ == "__main__":
    print(json.dumps(run()))
