"""Parse the CHM 129 checklist text into structured JSON (lectures + items)."""
import json, re, sys

src = open(sys.argv[1], encoding="utf-8").read().splitlines()
out = sys.argv[2]

lectures = []
cur = None
item = None
i = 0
hdr = re.compile(r"^LECTURE (\d\d)\s+\|\s+(.*)$")
itm = re.compile(r"^\[ \] (\d\d\.\d\d)\s+(.*)$")
stop = re.compile(r"^(─{10,}|ADDITIONAL COURSE-CATALOG)")


def close_item():
    global item
    if item and cur is not None:
        t = re.sub(r"\s+", " ", item["text"]).strip()
        m = re.search(r"\s*\[(p\.[^\]]*|video)\]\s*$", t)
        item["pages"] = m.group(1) if m else ""
        if m:
            t = t[: m.start()].strip()
        item["text"] = t
        cur["items"].append(item)
    item = None


for line in src:
    m = hdr.match(line)
    if m:
        close_item()
        cur = {"n": m.group(1), "title": m.group(2).strip(), "status": "", "note": "", "items": []}
        lectures.append(cur)
        continue
    if cur is None:
        continue
    if stop.match(line):
        close_item()
        if line.startswith("ADDITIONAL"):
            cur = None
        continue
    m = itm.match(line)
    if m:
        close_item()
        item = {"id": m.group(1), "text": m.group(2)}
        continue
    if item is not None:
        item["text"] += " " + line.strip()
        continue
    s = line.strip()
    if not s:
        continue
    if not cur["status"]:
        cur["status"] = s
    else:
        cur["note"] = (cur["note"] + " " + s).strip()
close_item()

for L in lectures:
    st = L["status"].upper()
    L["reconstructed"] = st.startswith("MISSING") or "INFERRED" in st

n = sum(len(L["items"]) for L in lectures)
print(len(lectures), "lectures", n, "items",
      sum(len(L["items"]) for L in lectures if L["reconstructed"]), "reconstructed")
json.dump(lectures, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
