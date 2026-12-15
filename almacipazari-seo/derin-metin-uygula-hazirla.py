# A+B+C metinlerini birleştirir, canlı taslak verisiyle eşleştirir, yedek ve gönderim dosyası üretir (2026-11-30).
import json, pathlib, importlib.util, sys
d = pathlib.Path(__file__).parent
def yukle(f):
    s = importlib.util.spec_from_file_location(f, d / f); mo = importlib.util.module_from_spec(s); s.loader.exec_module(mo); return mo
T = {}
for f, k in (("derin-metin-a-baharat.py", "A"), ("derin-metin-b-cay-kuruyemis.py", "B"), ("derin-metin-c-diger.py", "C")):
    T.update(getattr(yukle(f), k))
P = {p["handle"]: p for p in json.load(open(d / "taslak-metin-denetim-ham-2026-11-30.json", encoding="utf-8"))["data"]["products"]["nodes"]}
SKIP = {"aci-biber-salcasi","cig-yer-fistigi","pul-biber-paketi","uzum-cekirdeksiz-xxxl","antep-fistik-ici-kirmizi","lahmacun-narli-soganli"}
BEKLE = {"menengic-kahvesi-toz","yaprak-helva","leblebili-yaprak-helva"}
eksik = sorted(set(P) - SKIP - BEKLE - set(T)); fazla = sorted(set(T) - set(P))
print("metin:", len(T), "| eksik:", eksik, "| eşleşmeyen:", fazla)
yedek = {h: {"id": P[h]["id"], "production": (P[h]["prod"] or {}).get("value"), "usage": (P[h]["use"] or {}).get("value")} for h in T}
json.dump(yedek, open(d / "yedek-derin-metin-oncesi-2026-11-30.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ms = []
for h, v in T.items():
    for key in ("production", "usage"):
        ms.append({"ownerId": P[h]["id"], "namespace": "custom", "key": key, "type": "rich_text_field", "value": v[key]})
parti = [ms[i:i+25] for i in range(0, len(ms), 25)]
for i, p in enumerate(parti):
    (d / f"derin-gonder-{i+1}.json").write_text(json.dumps({"m": p}, ensure_ascii=False), encoding="utf-8")
print("metafield:", len(ms), "parti:", len(parti))
# Onay için okunabilir taslak
md = ["# Derinleştirilmiş ürün metinleri (30.11.2026)", "", f"{len(T)} ürün. Nasıl hazırlanır ve nerede kullanılır bölümleri aktif ürünlerin yapısına göre yeniden yazıldı.", ""]
for h, v in sorted(T.items(), key=lambda x: x[1]["ad"]):
    md += [f"## {v['ad']}", ""] + [("**" + x[3:] + "**" if x.startswith("## ") else "*" + x[4:] + "*" if x.startswith("### ") else x) + "  " for x in v["_p"] + v["_u"]] + [""]
(d / "derin-metinler-taslak-2026-11-30.md").write_text("\n".join(md), encoding="utf-8")
