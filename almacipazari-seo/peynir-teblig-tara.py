# Peynir Tebliği 2026/24 md.17(1)(e) taraması (2026-12-01). Girdi: argv1 canlı sorgu JSON.
import json, sys, re, html
P = json.load(open(sys.argv[1], encoding="utf-8"))["data"]["products"]["nodes"]
PAT = re.compile(r"(doğal|dogal|geleneksel|köy|koy\b|çiftlik|ciftlik|yöresel|ev yapımı|katkısız|organik|şifa|sağlık)", re.I)
def rt(v):
    out=[]
    def w(n, path):
        if isinstance(n, dict):
            if n.get("type")=="text": out.append(n.get("value",""))
            for c in n.get("children",[]): w(c, path)
            if n.get("type") in ("paragraph","heading","list-item"): out.append("\n")
    w(json.loads(v), ""); return "".join(out)
def sents(t):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", t) if s.strip()]
for p in P:
    print("=====", p["handle"], "|", p["title"], "|", p.get("status"), "|", p.get("updatedAt"), "|", p.get("id"))
    fields = {
      "desc": html.unescape(re.sub(r"<[^>]+>", "\n", p["descriptionHtml"] or "")),
      "prod": rt(p["prod"]["value"]) if p["prod"] else "",
      "use": rt(p["use"]["value"]) if p["use"] else "",
      "seo.title": (p["seo"] or {}).get("title") or "",
      "seo.desc": (p["seo"] or {}).get("description") or "",
    }
    for k,t in fields.items():
        for s in sents(t):
            if PAT.search(s): print(f"  [{k}] {s}")
