# Fiyat listesi (Excel, 2026-12-06) + canlı yedek -> hedef durum. Shopify'a yazmaz.
import json, openpyxl, pathlib
d = pathlib.Path(__file__).parent
P = {p["handle"]: p for p in json.load(open(d/"yedek-aktif-etme-oncesi-2026-12-06.json", encoding="utf-8"))["data"]["products"]["nodes"]}
byt = {}
for p in P.values(): byt.setdefault(p["title"], []).append(p["handle"])
ws = openpyxl.load_workbook(d/"fiyat-stok-dolu-2026-12-06.xlsx").active
NORM = {"100 gr": "100 Gr", "1 ip": "1 İp"}
X = {}
for r in ws.iter_rows(min_row=7, values_only=True):
    if not r[1]: continue
    t, v = str(r[1]).strip(), NORM.get(str(r[2]).strip(), str(r[2]).strip())
    f = r[3] if isinstance(r[3], (int, float)) and r[3] > 0 else None
    X.setdefault(t, []).append({"v": v, "fiyat": f, "stok": r[4] if isinstance(r[4], (int, float)) else None})
# kullanıcı kararları
X["Kinoa"] = [{"v": "1 Kg", "fiyat": 500, "stok": 100}, {"v": "500 Gr", "fiyat": 250, "stok": 100}, {"v": "250 Gr", "fiyat": 125, "stok": 100}]
X["Antep Usulü Nar Ekşili Soğanlı Lahmacun"] = [{"v": "Tekli Paket (15 Adet) / Acılı", "fiyat": 2300, "stok": 92}, {"v": "Tekli Paket (15 Adet) / Acısız", "fiyat": 2300, "stok": 93}]
X["Lor Böreği"] = [{"v": "Paket (20 Adet) / Acılı", "fiyat": 1750, "stok": 100}, {"v": "Paket (20 Adet) / Acısız", "fiyat": 1750, "stok": 100}]
TASLAK_KALSIN = {"Mor Reyhan Çayı", "Çir Kayısı", "Çemen Otu"}
plan = {}
for t, rows in X.items():
    hs = byt.get(t)
    assert hs and len(hs) == 1, (t, hs)
    p = P[hs[0]]
    canli = {v["title"]: v for v in p["variants"]["nodes"]}
    aktif = t not in TASLAK_KALSIN and any(r["fiyat"] for r in rows)
    plan[p["handle"]] = {"id": p["id"], "title": t, "aktif": aktif,
        "yeni": [r["v"] for r in rows if r["v"] not in canli],
        "silinecek": [k for k in canli if k not in [r["v"] for r in rows]],
        "satir": rows}
json.dump(plan, open(d/"plan-aktif-2026-12-06.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("aktif olacak:", sum(1 for x in plan.values() if x["aktif"]), "/", len(plan))
for h, x in plan.items():
    if x["yeni"] or x["silinecek"]: print(h, "YENİ", x["yeni"], "SİL", x["silinecek"])
print("taslak kalacak:", [x["title"] for x in plan.values() if not x["aktif"]])
