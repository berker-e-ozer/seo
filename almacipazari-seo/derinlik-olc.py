# Taslak ürünlerin metin derinliği ölçümü (2026-11-30). Girdi: argv1 canlı sorgu JSON.
import json, sys, re
P = json.load(open(sys.argv[1], encoding="utf-8"))["data"]["products"]["nodes"]
def walk(n, out):
    if isinstance(n, dict):
        if n.get("type") == "heading": out["h"].append((n.get("level"), "".join(c.get("value","") for c in n.get("children",[]))))
        if n.get("type") == "text": out["w"] += len(n.get("value","").split())
        for c in n.get("children", []): walk(c, out)
    return out
SKIP = {"aci-biber-salcasi","cig-yer-fistigi","pul-biber-paketi","uzum-cekirdeksiz-xxxl","antep-fistik-ici-kirmizi"}
rows = []
for p in P:
    if p["handle"] in SKIP: continue
    pr = walk(json.loads(p["prod"]["value"]), {"h":[], "w":0}) if p["prod"] else {"h":[],"w":0}
    us = walk(json.loads(p["use"]["value"]), {"h":[], "w":0}) if p["use"] else {"h":[],"w":0}
    dw = len(re.sub(r"<[^>]+>", " ", p["descriptionHtml"] or "").split())
    rows.append((pr["w"], len([h for h in pr["h"] if h[0]==3]), us["w"], len([h for h in us["h"] if h[0]==3]), dw, p["title"], p["handle"]))
rows.sort()
print("prodW prodH3 useW useH3 descW title")
for r in rows: print(*r[:6], sep=" | ")
print(len(rows))
