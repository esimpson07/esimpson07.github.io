"""Audit checks over bank.json against checklist.json."""
import json, re, os, collections

root = os.path.join(os.path.dirname(__file__), "..")
bank = json.load(open(os.path.join(root, "data/bank.json"), encoding="utf-8"))
cl = json.load(open(os.path.join(root, "data/checklist.json"), encoding="utf-8"))
items = {it["id"]: L["n"] for L in cl for it in L["items"]}
problems = []

# coverage
cov = collections.Counter(i for q in bank for i in q["items"])
missing = [i for i in items if i not in cov]
unknown = [i for i in cov if i not in items]
print(f"{len(bank)} questions | {len(items)} checklist items | covered {len(items)-len(missing)}")
if missing: problems.append(f"UNCOVERED items: {missing}")
if unknown: problems.append(f"Unknown item ids: {unknown}")

# per-lecture counts
per = collections.Counter(q["lec"] for q in bank)
print("per lecture:", " ".join(f"{k}:{per[k]}" for k in sorted(per)))
print("types:", collections.Counter(q["type"] for q in bank))

# duplicates (normalized stem)
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
seen = {}
for q in bank:
    k = norm(q["q"])
    if k in seen: problems.append(f"DUPLICATE stem {q['id']} ~ {seen[k]}")
    seen[k] = q["id"]

ids = collections.Counter(q["id"] for q in bank)
for k, v in ids.items():
    if v > 1: problems.append(f"duplicate id {k}")

def check_choices(qid, ch):
    if any(c != c.strip() for c in ch): problems.append(f"{qid}: whitespace in choice")
    if len(set(ch)) != len(ch): problems.append(f"{qid}: repeated choice")
    L = [len(c) for c in ch]
    others = L[1:]
    # correct answer conspicuously longest
    if L[0] > 1.6 * max(others) and L[0] - max(others) > 25:
        problems.append(f"{qid}: correct choice conspicuously longest ({L[0]} vs {max(others)})")

for q in bank:
    for fld in ("q", "explain"):
        if not q.get(fld): problems.append(f"{q['id']}: empty {fld}")
        if "  " in q.get(fld, ""): problems.append(f"{q['id']}: double space in {fld}")
        if "nan" in q.get(fld, "").split() or "inf" in q.get(fld, "").split(): problems.append(f"{q['id']}: nan/inf text")
    if q["type"] == "mc":
        check_choices(q["id"], q["choices"])
    if q["type"] == "frq":
        for j, p in enumerate(q["parts"]):
            if p["type"] == "mc": check_choices(f"{q['id']}.{j}", p["choices"])
    if q["type"] == "num" and q.get("tol", 1) == 0 and q["answer"] != int(q["answer"]):
        problems.append(f"{q['id']}: exact tolerance on non-integer")
    if q["lec"] != q["items"][0][:2]: problems.append(f"{q['id']}: lec mismatch")

print("\n".join(problems) if problems else "ALL CHECKS PASSED")
