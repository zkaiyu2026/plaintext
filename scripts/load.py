import gzip, json, sys
from pathlib import Path
DATA = Path(__file__).resolve().parent.parent / "data"
def load(grade=None):
    if grade:
        p = DATA / f"{grade}.json.gz"
        with gzip.open(p, "rt", encoding="utf-8") as f:
            return json.load(f)
    all_q = []
    for p in sorted(DATA.glob("*.json.gz")):
        if p.name == "sample.json.gz": continue
        with gzip.open(p, "rt", encoding="utf-8") as f:
            all_q.extend(json.load(f))
    return all_q
if __name__ == "__main__":
    grade = sys.argv[1] if len(sys.argv) > 1 else None
    qs = load(grade)
    print(f"题目数: {len(qs)}")
    for q in qs[:3]:
        print(q["年级"], q["知识点"], "|", q["题干"][:60], "| 答案:", q["答案"])
