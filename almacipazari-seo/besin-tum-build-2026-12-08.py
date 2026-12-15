# Tüm ürünler için nutritional_info üretimi: TürKomp + USDA + genel kaynak (2026-12-08). Shopify'a yazmaz.
# Girdi: besin-turkomp-eslesme (ES), besin-ek-eslesme (EK), turkomp-veri, usda-aday, off-aday, genel-deger.
# Çıktı: besin-tum-gonder-2026-12-08.json, besin-tum-ozet-2026-12-08.txt
import json, sys, pathlib, importlib.util, html, re, urllib.request, http.cookiejar
sys.stdout.reconfigure(encoding='utf-8')
d = pathlib.Path(__file__).parent

def mod(f):
    s = importlib.util.spec_from_file_location(f, d / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

ES = mod("besin-turkomp-eslesme-2026-12-08.py").ES
EK = mod("besin-ek-eslesme-2026-12-08.py").EK
B = mod("besin-turkomp-build-2026-12-08.py")  # TürKomp önbelleğini de günceller; satirlar(), fmt()
TK = json.loads((d / "turkomp-veri-2026-12-08.json").read_text(encoding="utf-8"))
US = json.loads((d / "usda-aday-2026-12-08.json").read_text(encoding="utf-8"))["aday"]
OFF = json.loads((d / "off-aday-2026-12-08.json").read_text(encoding="utf-8")) if (d / "off-aday-2026-12-08.json").exists() else {}
GEN = json.loads((d / "genel-deger-2026-12-08.json").read_text(encoding="utf-8")) if (d / "genel-deger-2026-12-08.json").exists() else {}
fmt = B.fmt

# TürKomp kaydı eksikse indir (EK'deki yeni numaralar)
eksik = sorted({r for k, r, *_ in EK.values() if k == "TK" and str(r) not in TK})
if eksik:
    slug = json.loads((d / "turkomp-slug-2026-12-08.json").read_text(encoding="utf-8"))
    for i in eksik:
        t = B.get(f"{B.BASE}/{slug[str(i)]}")
        ad = re.search(r"<title>\s*Veri Bankası - (.*?) - Türkomp", t); kod = re.search(r"\d{2}\.\d{2}\.\d{4}", t)
        v = {}
        for row in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
            c = B.cells(row)
            if len(c) >= 3 and c[2] and c[0] != "Bileşen":
                v.setdefault(f"{c[0]}|{c[1]}", c[2])
        TK[str(i)] = {"url": f"{B.BASE}/{slug[str(i)]}", "ad": html.unescape(ad.group(1)).strip(), "kod": kod.group(0), "v": v}
    (d / "turkomp-veri-2026-12-08.json").write_text(json.dumps(TK, ensure_ascii=False, indent=1), encoding="utf-8")

usda_by_id = {}
for lst in US.values():
    for c in lst:
        usda_by_id[c["fdcId"]] = c

def usda_satir(c):
    n = {k: v[0] for k, v in c["n"].items()}
    g = lambda k: n.get(k)
    r = []
    if g("208") is not None:
        kj = g("268") if g("268") is not None else g("208") * 4.184  # kJ yoksa kcal'den çevrilir
        r.append(("Enerji", f"{int(round(g('208')))} kcal / {int(round(kj))} kJ"))
    if g("204") is not None: r.append(("Yağ", f"{fmt(g('204'), 1)} g"))
    if g("606") is not None: r.append(("Doymuş yağ", f"{fmt(g('606'), 1)} g"))
    if g("205") is not None:
        kh = g("205") - (g("291") or 0)  # USDA karbonhidratı lifi içerir; TR etiketinde lif ayrı
        r.append(("Karbonhidrat", f"{fmt(max(kh, 0), 1)} g"))
    if g("269") is not None: r.append(("Şekerler", f"{fmt(g('269'), 1)} g"))
    if g("291") is not None: r.append(("Lif", f"{fmt(g('291'), 1)} g"))
    if g("203") is not None: r.append(("Protein", f"{fmt(g('203'), 1)} g"))
    if g("307") is not None: r.append(("Tuz", f"{fmt(g('307') * 2.5 / 1000, 2)} g"))
    for k, ad, nd in [("306", "Potasyum", 0), ("301", "Kalsiyum", 0), ("305", "Fosfor", 0), ("304", "Magnezyum", 0),
                      ("303", "Demir", 1), ("309", "Çinko", 1), ("401", "C vitamini", 1), ("404", "B1 vitamini (tiamin)", 2),
                      ("406", "B3 vitamini (niasin)", 1)]:
        x = g(k)
        if x and round(x, nd) > 0:
            r.append((ad, f"{fmt(x, nd)} mg"))
    return r

def off_satir(m):
    r = []
    if "kcal" in m: r.append(("Enerji", f"{int(round(m['kcal']))} kcal / {int(round(m.get('kj', m['kcal'] * 4.184)))} kJ"))
    for k, ad in [("yag", "Yağ"), ("doymus", "Doymuş yağ"), ("kh", "Karbonhidrat"), ("seker", "Şekerler"),
                  ("lif", "Lif"), ("protein", "Protein")]:
        if k in m: r.append((ad, f"{fmt(m[k], 1)} g"))
    if "tuz" in m: r.append(("Tuz", f"{fmt(m['tuz'], 2)} g"))
    return r

# Demlenmiş değerler için hazırlama ölçüsü (Gıda Etiketleme Yön. md.36(2)). Kaynaklar: demleme-arastirma-2026-12-09.md
HAZIRLAMA = {
    "limonlu-melisa-1": "150 ml kaynar suya 1,5-4,5 g kurutulmuş melisa",  # EMA Melissa officinalis folium, final
    "mate-cayi": "150 ml kaynar suya 2,5 g mate, 15 dakika demleme",  # EMA Ilex paraguariensis folium, taslak 2009
}
# Güvenilir hazırlama ölçüsü bulunamadı: tablo yazılmaz, mevcut nutritional_info silinecek (yedekten sonra)
BOS = {"sinameki", "deve-gozu", "kiraz-sapi"}

NOT_TK = "TürKomp (Ulusal Gıda Kompozisyon Veri Tabanı) ortalamalarından alınmıştır"
def not_yaz(kaynak, birim, kayit, h=None):
    b = f"100 ml demlenmiş çay ({HAZIRLAMA[h]})" if birim == "100ml" else "100 g"
    if kaynak == "TK":
        return f"Değerler {b} içindir ve {NOT_TK}; ürünün kendi analizi değildir. Karbonhidrata lif dahil değildir. TürKomp kaydı: {kayit}."
    if kaynak == "USDA":
        return (f"Değerler {b} içindir ve ABD Tarım Bakanlığı FoodData Central verisinden alınmıştır; ürünün kendi analizi değildir. "
                f"Karbonhidrata lif dahil değildir. Kayıt: {kayit}.")
    if kaynak == "OFF" and "benzer ürün etiketi" in kayit:
        return f"Değerler {b} içindir ve benzer bir ürünün etiketinden alınmıştır; ürünün kendi analizi değildir. Kaynak: {kayit}."
    if kaynak == "OFF":
        return (f"Değerler {b} içindir ve benzer ürünlerin etiket değerlerinin ortancasıdır; ürünün kendi analizi değildir. "
                f"Kaynak: {kayit}.")
    return f"Değerler {b} içindir ve hesapla tahmin edilmiştir; ürünün kendi analizi değildir. Dayanak: {kayit}."

def rich(rows, notu):
    kids = []
    for i, (k, v) in enumerate(rows):
        kids.append({"type": "text", "value": k, "bold": True})
        kids.append({"type": "text", "value": f", {v}" + ("\n\n" if i < len(rows) - 1 else "")})
    return json.dumps({"type": "root", "children": [{"type": "paragraph", "children": kids},
        {"type": "paragraph", "children": [{"type": "text", "value": notu, "italic": True}]}]}, ensure_ascii=False)

# Etiket karbonhidratı lifi içeriyor (enerji ancak lif çıkarılınca tutuyor): firik etiketi 77 g kh, 13 g lif, 346 kcal
OFF_LIF_DAHIL = {"firik"}
# Şüpheli TürKomp satırları (taslakta önerildi): çıkarılır
CIKAR = {163: {"Demir"}, 202: {"Demir"}, 688: {"Tuz"}, 233: {"Tuz"}}  # 233: sarımsak turşusu, salamura tuzu kayıtta yok

# Birleşik eşleşme: ES'teki N'ler EK'te varsa EK geçerli
TUM = {}
for h, (t, i, n) in ES.items():
    if t != "N":
        TUM[h] = ("TK", i, t, n, "100g")
for h, v in EK.items():
    TUM[h] = v
for h, v in GEN.get("_eslesme", {}).items():
    TUM[h] = tuple(v)

out, ozet, sil = [], [], []
for h, (kaynak, ref, tur, notu, birim) in TUM.items():
    if h in BOS:
        sil.append(h); continue
    if birim == "100ml" and h not in HAZIRLAMA:
        raise SystemExit(f"hazırlama ölçüsü yok: {h}")
    if kaynak == "TK":
        k = TK[str(ref)]; rows = B.satirlar(k["v"]); kayit = f"{k['ad']}, {k['kod']}"; url = k["url"]
        rows = [r for r in rows if r[0] not in CIKAR.get(ref, set())]
    elif kaynak == "USDA":
        c = usda_by_id[ref]; rows = usda_satir(c); kayit = f"{c['desc']}, FDC {ref}"
        url = f"https://fdc.nal.usda.gov/food-details/{ref}/nutrients"
    elif kaynak == "OFF":
        o = OFF[ref]
        m = o["ortanca"] if o["n"] >= 2 else {k: float(x) for k, x in o["urunler"][0].items() if k not in ("code", "ad", "marka") and x not in (None, "")}
        if ref in OFF_LIF_DAHIL and "lif" in m: m = {**m, "kh": m["kh"] - m["lif"]}
        rows = off_satir(m)
        kodlar = [p["code"] for p in o["urunler"]]
        kayit = f"Open Food Facts, {len(kodlar)} ürün ({o['q']})" if len(kodlar) > 1 else f"Open Food Facts, benzer ürün etiketi ({o['urunler'][0]['ad']})"; url = "https://world.openfoodfacts.org/product/" + ",".join(kodlar)
    else:  # GENEL: genel-deger dosyasındaki hesap
        gd = GEN[ref]; rows = off_satir(gd["deger"]); kayit = gd["kaynak"]; url = gd.get("url", "")
    if not rows:
        print("BOŞ", h); continue
    out.append({"handle": h, "_kaynak": kaynak, "_tur": tur, "_not": notu, "_kayit": kayit, "_url": url, "_birim": birim,
                "namespace": "custom", "key": "nutritional_info", "type": "rich_text_field",
                "value": rich(rows, not_yaz(kaynak, birim, kayit, h))})
    ozet.append(f"{kaynak:4} {tur} {h} <- {kayit} [{birim}] | " + "; ".join(f"{a} {b}" for a, b in rows))
(d / "besin-tum-gonder-2026-12-08.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(d / "besin-tum-sil-2026-12-08.json").write_text(json.dumps(sorted(sil), ensure_ascii=False), encoding="utf-8")
(d / "besin-tum-ozet-2026-12-08.txt").write_text("\n".join(ozet), encoding="utf-8")
from collections import Counter
print("ürün:", len(out), "boş:", sorted(sil), Counter(o["_kaynak"] for o in out), Counter(o["_tur"] for o in out))
