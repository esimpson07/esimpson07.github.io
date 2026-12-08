"""Build bank.json + checklist.json (adds the catalog-topic pseudo-lecture 40)."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qb_core import BANK
import u1, u2, u3, u4, u5, u6, u7  # noqa: F401  (registers questions)
import fixes
fixes.apply(BANK)
import re
_neg = re.compile(r"(^|[\s(=×+/])-(?=\d)")
def _m(t): return _neg.sub(lambda m: m.group(1) + "−", t)
for q in BANK:
    q["q"] = _m(q["q"]); q["explain"] = _m(q["explain"])
    if "choices" in q: q["choices"] = [_m(c) for c in q["choices"]]
    for p in q.get("parts", []):
        p["q"] = _m(p["q"])
        if "choices" in p: p["choices"] = [_m(c) for c in p["choices"]]

root = os.path.join(os.path.dirname(__file__), "..")
cl = json.load(open(os.path.join(root, "data/checklist.json"), encoding="utf-8"))
cl = [L for L in cl if L["n"] != "40"]
cl.append({"n": "40", "title": "Additional catalog topics (placement uncertain)", "status": "CATALOG",
           "note": "Purdue's catalog lists these, but the supplied slides do not confirm a Fall 2026 unit on each.",
           "reconstructed": True, "items": [
    {"id": "40.01", "pages": "", "text": "Oxidation–reduction: assign oxidation numbers, trace electron loss and gain, and identify the oxidized and reduced species and the oxidizing and reducing agents."},
    {"id": "40.02", "pages": "", "text": "Electrochemical and membrane potentials: connect a potential difference with charge separation and ion gradients."},
    {"id": "40.03", "pages": "", "text": "Coordination chemistry: identify a central metal ion, ligands and a complex ion (e.g. Cu²⁺ with four NH₃)."},
    {"id": "40.04", "pages": "", "text": "Colligative properties beyond osmosis: particle counting, osmotic pressure Π = iMRT, freezing-point depression and boiling-point elevation."}]})
json.dump(cl, open(os.path.join(root, "data/checklist.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(BANK, open(os.path.join(root, "data/bank.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(BANK), "questions")
