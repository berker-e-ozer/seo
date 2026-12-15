# Yayına hazır taslak ürünlerin fiyat/stok listesi (2026-11-30). Girdi: canlı taslak sorgusu (argv1).
import json, sys, pathlib
d = pathlib.Path(__file__).parent
P = json.load(open(sys.argv[1], encoding="utf-8"))["data"]["products"]["nodes"]
BEKLE = {"uzum-cekirdeksiz-xxxl": "kullanıcı: şimdilik kalsın", "antep-fistik-ici-kirmizi": "kullanıcı: kalsın",
         "aci-biber-salcasi": "deneme ürünü", "cig-yer-fistigi": "görsel yok", "pul-biber-paketi": "görsel yok"}
GRUP = [("Baharat ve Tuz", ["Lezzetli Antep Baharatları", "Baharat", "Biber"]), ("Bitki Çayı, Çay ve Kahve", ["Çay, Bitki Çayı ve Kahve", "Bitki Çayları"]),
        ("Kuruyemiş ve Çerez", ["Taze Antep Kuruyemişleri", "Çerez"]), ("Kuru Meyve", ["Antep Kuru Meyve Çeşitleri", "Meyve Kuruları"]),
        ("Bakliyat ve Tahıl", ["Antep Bakliyat Çeşitleri", "Bakliyat"]),
        ("Bal, Şekerleme, Helva", ["Antep Pekmez Çeşitleri", "Şekerleme", "Tahin&Pekmez"]),
        ("Salça, Turşu, Peynir, Zeytin", ["Antep'in Doğal ve Katkısız Salçaları", "Turşu", "Peynir&Zeytin", "Doğal Şarküteri Lezzetleri", "Şarküteri"]),
        ("Yöresel Yemek (VIP kargo)", ["Antep’in Yöresel Yemekleri", "Antep Yemekleri", "Yemekler"]),
        ("Kuruluk", ["Kuruluklar ve Kurutulmuş Sebzeler", "Kuruluk&Dolmalık"])]
def grup(p):
    cols = [c["title"] for c in p["collections"]["nodes"]]
    for g, keys in GRUP:
        if any(k in cols for k in keys): return g
    return "Diğer"
hazir, bekle = {}, []
for p in P:
    if p["handle"] in BEKLE:
        bekle.append((p["title"], BEKLE[p["handle"]])); continue
    hazir.setdefault(grup(p), []).append(p)
out = ["# Yayına hazır taslak ürünler: fiyat ve stok listesi (30.11.2026)", "",
       "Fiyat ve stok sütunlarını doldurman yeterli. Boş bıraktığın ürün taslak kalır.", ""]
n = 0
for g, _ in GRUP + [("Diğer", [])]:
    if g not in hazir: continue
    out += [f"## {g}", "", "| # | Ürün | Seçenek | Fiyat (TL) | Stok |", "|---|---|---|---|---|"]
    for p in sorted(hazir[g], key=lambda x: x["title"]):
        n += 1
        for i, v in enumerate(p["variants"]["nodes"]):
            fiyat = v["price"] if v["price"] != "0.00" else ""
            stok = str(v["inventoryQuantity"]) if v["inventoryQuantity"] else ""
            out.append(f"| {n if i == 0 else ''} | {p['title'] if i == 0 else ''} | {v['title']} | {fiyat} | {stok} |")
    out.append("")
out += ["## Taslakta bekleyenler (listeye alınmadı)", ""] + [f"- {t}: {s}" for t, s in bekle]
(d / "hazir-urunler-fiyat-listesi-2026-11-30.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("hazır ürün:", n, "| bekleyen:", len(bekle), "| gruplar:", {g: len(v) for g, v in hazir.items()})
