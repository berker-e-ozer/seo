# Taslak ürünlerin son durum listesi (2026-11-30). Girdi: canlı sorgu çıktısı (argv1), 61 ürün ID listesi (argv2)
import json, sys, re, pathlib
ROOT = pathlib.Path(__file__).parent
P = json.load(open(sys.argv[1], encoding="utf-8"))["data"]["products"]["nodes"]
EDIT = set(json.load(open(sys.argv[2], encoding="utf-8")))
SKIP_COL = {"baharat", "bakliyat", "cerez", "kuruluk", "yemekler"}  # etiketle dolanlar da sayılır
rows, probs = [], []
for p in P:
    v = p["variants"]["nodes"]
    prices = {x["price"] for x in v}
    stock = {x["inventoryQuantity"] for x in v}
    tracked = all(x["inventoryItem"]["tracked"] for x in v)
    imgs = p["media"]["nodes"]
    alt_ok = sum(1 for m in imgs if m.get("alt"))
    mf = {(m["namespace"], m["key"]) for m in p["metafields"]["nodes"]}
    cols = [c["handle"] for c in p["collections"]["nodes"]]
    seo = p["seo"] or {}
    txt = re.sub("<[^>]+>", " ", p["descriptionHtml"] or "")
    words = len(txt.split())
    e = []
    if p["status"] != "DRAFT": e.append("DURUM " + p["status"])
    if prices != {"0.00"}: e.append("fiyat " + ",".join(sorted(prices)))
    if stock != {0}: e.append("stok " + ",".join(map(str, sorted(stock))))
    if not tracked: e.append("stok takibi kapalı")
    if p["id"] in EDIT:
        # seo.title boşsa Shopify ürün adını kullanır (aynı gönderilenler boş saklanır)
        if not seo.get("description"): e.append("SEO açıklama yok")
        if words < 15: e.append(f"açıklama kısa ({words} kelime)")
        for k in ("production", "usage"):
            if ("custom", k) not in mf: e.append(f"{k} yok")
        if not p["category"]: e.append("kategori yok")
        if not cols: e.append("koleksiyon yok")
        if imgs and alt_ok < len(imgs): e.append(f"alt metin {alt_ok}/{len(imgs)}")
        if not imgs: e.append("görsel yok")
    grup = "Düzenlendi" if p["id"] in EDIT else "Yalnız fiyat/stok sıfırlandı"
    rows.append((grup, p["title"], p["handle"], " / ".join(f"{o['name']}: {', '.join(o['values'])}" for o in p["options"]),
                 ", ".join(cols) or "-", "; ".join(e) or "tamam"))
    if e: probs.append((p["title"], e))
rows.sort()
out = ["# Taslak ürünler son durum (2026-11-30)", "",
       f"Canlıdan okunan taslak sayısı: {len(P)}. Düzenlenen: {sum(1 for p in P if p['id'] in EDIT)}. "
       f"Hiçbiri aktif değil: {all(p['status'] == 'DRAFT' for p in P)}.", "",
       "| Grup | Ürün | Handle | Seçenekler | Koleksiyonlar | Kontrol |", "|---|---|---|---|---|---|"]
out += [f"| {' | '.join(r)} |" for r in rows]
(ROOT / "taslak-urunler-durum-2026-11-30.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("taslak:", len(P), "düzenlenen:", sum(1 for p in P if p["id"] in EDIT), "eksik ID:", len(EDIT - {p["id"] for p in P}))
print("sorunlu:", len(probs))
for t, e in probs:
    print(" -", t, "→", "; ".join(e))
