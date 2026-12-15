# TürKomp'tan nutritional_info üretimi, tüm set (2026-12-08). Shopify'a yazmaz.
# 1) TürKomp sayfalarını indirir, Ort. değerlerini turkomp-veri-2026-12-08.json'a yazar (önbellek).
# 2) besin-turkomp-eslesme-2026-12-08.py'deki D/Y ürünler için rich_text değerini üretir.
# 3) Çıktı: besin-turkomp-gonder-2026-12-08.json {"set": [...], "sil": [...]}, ekrana özet.
# Kurallar: 0 olan mineral ve vitamin satırı yazılmaz (TürKomp'ta çoğu ölçülmemiş anlamında). % GD yok.
import json, re, sys, pathlib, html, urllib.request, importlib.util
sys.stdout.reconfigure(encoding='utf-8')
d = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("e", d / "besin-turkomp-eslesme-2026-12-08.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
BASE = "https://turkomp.tarimorman.gov.tr"
CACHE = d / "turkomp-veri-2026-12-08.json"

import http.cookiejar
OPENER = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return OPENER.open(req, timeout=60).read().decode("utf-8")

def cells(row):
    return [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", c))).strip()
            for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]

ids = sorted({v[1] for v in E.ES.values() if v[1]})
veri = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
if any(str(i) not in veri for i in ids):
    slug = json.loads((d / "turkomp-slug-2026-12-08.json").read_text(encoding="utf-8"))  # tarayıcıda liste sayfasından alındı
    for i in ids:
        if str(i) in veri:
            continue
        t = get(f"{BASE}/{slug[str(i)]}")
        ad = re.search(r"<title>\s*Veri Bankası - (.*?) - Türkomp", t)
        kod = re.search(r"\d{2}\.\d{2}\.\d{4}", t)
        v = {}
        for row in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
            c = cells(row)
            if len(c) >= 3 and c[2] and c[0] != "Bileşen":
                v.setdefault(f"{c[0]}|{c[1]}", c[2])
        veri[str(i)] = {"url": f"{BASE}/{slug[str(i)]}", "ad": html.unescape(ad.group(1)).strip() if ad else "", "kod": kod.group(0) if kod else "", "v": v}
    CACHE.write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")

def num(s):
    return float(s.replace(",", "."))

def fmt(x, nd):
    s = f"{x:.{nd}f}".replace(".", ",")
    return s

def satirlar(v):
    g = lambda k: num(v[k]) if k in v and v[k] not in ("", "-") else None
    r = []
    kcal, kj = g("Enerji|kcal"), g("Enerji|kJ")
    if kcal is not None:
        r.append(("Enerji", f"{int(kcal)} kcal / {int(kj)} kJ" if kj is not None else f"{int(kcal)} kcal"))
    y = g("Yağ, toplam|g")
    if y is not None: r.append(("Yağ", f"{fmt(y, 1)} g"))
    dy = g("Yağ asitleri, toplam doymuş|g")
    if dy is not None: r.append(("Doymuş yağ", f"{fmt(dy, 1)} g"))
    k = g("Karbonhidrat|g")
    if k is not None: r.append(("Karbonhidrat", f"{fmt(k, 1)} g"))
    sk = [g(f"{n}|g") for n in ("Sakaroz", "Glukoz", "Fruktoz", "Laktoz", "Maltoz")]
    if any(x is not None for x in sk):
        r.append(("Şekerler", f"{fmt(sum(x or 0 for x in sk), 1)} g"))
    l = g("Lif, toplam diyet|g")
    if l is not None: r.append(("Lif", f"{fmt(l, 1)} g"))
    p = g("Protein|g")
    if p is not None: r.append(("Protein", f"{fmt(p, 1)} g"))
    t = g("Tuz|mg")
    if t: r.append(("Tuz", f"{fmt(t / 1000, 2)} g"))
    for key, ad, nd in [("Potasyum, K|mg", "Potasyum", 0), ("Kalsiyum, Ca|mg", "Kalsiyum", 0), ("Fosfor, P|mg", "Fosfor", 0),
                        ("Magnezyum, Mg|mg", "Magnezyum", 0), ("Demir, Fe|mg", "Demir", 1), ("Çinko, Zn|mg", "Çinko", 1),
                        ("C vitamini|mg", "C vitamini", 1), ("Tiamin|mg", "B1 vitamini (tiamin)", 2), ("Niasin|mg", "B3 vitamini (niasin)", 1)]:
        x = g(key)
        if x and round(x, nd) > 0:
            r.append((ad, f"{fmt(x, nd)} mg"))
    return r

NOT = ("Değerler 100 g içindir ve TürKomp (Ulusal Gıda Kompozisyon Veri Tabanı) ortalamalarından alınmıştır; "
       "ürünün kendi analizi değildir. Karbonhidrata lif dahil değildir.")

def rich(rows, kayit):
    kids = []
    for i, (k, v) in enumerate(rows):
        kids.append({"type": "text", "value": k, "bold": True})
        kids.append({"type": "text", "value": f", {v}" + ("\n\n" if i < len(rows) - 1 else "")})
    return json.dumps({"type": "root", "children": [
        {"type": "paragraph", "children": kids},
        {"type": "paragraph", "children": [{"type": "text", "value": f"{NOT} TürKomp kaydı: {kayit}.", "italic": True}]}]},
        ensure_ascii=False)

out = {"set": [], "sil": []}
for h, (tur, i, notu) in E.ES.items():
    if tur == "N":
        out["sil"].append({"handle": h, "_not": notu})
        continue
    k = veri[str(i)]
    rows = satirlar(k["v"])
    out["set"].append({"handle": h, "_tur": tur, "_not": notu, "_kayit": f"{k['ad']}, {k['kod']}", "_url": k["url"],
                       "namespace": "custom", "key": "nutritional_info", "type": "rich_text_field",
                       "value": rich(rows, f"{k['ad']}, {k['kod']}"), "_satir": "; ".join(f"{a} {b}" for a, b in rows)})
(d / "besin-turkomp-gonder-2026-12-08.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("set:", len(out["set"]), "| açık sil:", len(out["sil"]))
for s in out["set"]:
    print(f"{s['_tur']} {s['handle']} <- {s['_kayit']} | {s['_satir']}")
