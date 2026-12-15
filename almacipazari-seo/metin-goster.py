# Ürün metinlerini düz metin olarak göster. argv1 JSON, argv2.. başlık parçaları
import json, sys, re
P = json.load(open(sys.argv[1], encoding="utf-8"))["data"]["products"]["nodes"]
def txt(n, out, lvl=0):
    if isinstance(n, dict):
        t = n.get("type")
        if t == "heading": out.append("#"*n.get("level",2)+" "+"".join(c.get("value","") for c in n.get("children",[]))); return out
        if t == "paragraph": out.append("".join(c.get("value","") for c in n.get("children",[]))); return out
        if t == "list-item": out.append("- "+"".join(c.get("value","") for c in n.get("children",[]))); return out
        for c in n.get("children", []): txt(c, out)
    return out
for p in P:
    if any(k.lower() in p["title"].lower() for k in sys.argv[2:]):
        print("=====", p["title"], p["handle"])
        print(re.sub(r"<[^>]+>", " ", p["descriptionHtml"]))
        for k in ("prod","use"):
            if p.get(k): print("\n".join(txt(json.loads(p[k]["value"]), [])))
