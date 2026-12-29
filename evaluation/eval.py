import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, "..", "backend"))
from rag import retrieve

with open(os.path.join(HERE, "test_question.json"), encoding="utf-8") as f:
    tests = json.load(f)

top1 = top3 = 0
for t in tests:
    expected = t["expected_source"]
    if isinstance(expected, str):
        expected = [expected]
    results = [p["source"] for p in retrieve(t["question"], k=3)]
    in_top1 = results[0] in expected
    in_top3 = any(r in expected for r in results)
    top1 += in_top1
    top3 += in_top3
    print("OK  " if in_top3 else "MISS", "|", t["question"])
    if not in_top3:
        print("       expected:", expected, "| got:", results)

n = len(tests)
print(f"\nTop-1 retrieval accuracy: {top1}/{n} = {top1 / n * 100:.1f}%")
print(f"Top-3 retrieval accuracy: {top3}/{n} = {top3 / n * 100:.1f}%")