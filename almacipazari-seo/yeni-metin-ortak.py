# Yeni ürün metinleri için ortak yardımcı (2026-12-01). CLAUDE.md "Ürün metni yazma" kurallarını uygular.
# Her grup dosyası T (handle -> o.urun(...)) ve KAYNAK (handle -> [kaynak satırları]) sözlüğü üretir.
import importlib.util, pathlib, re
d = pathlib.Path(__file__).parent

def yukle(dosya):
    s = importlib.util.spec_from_file_location(dosya.replace("-", "_").replace(".py", ""), d / dosya)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

o = yukle("derin-metin-ortak.py")
urun = o.urun
PEYNIR_YASAK = ("köy", "doğal", "geleneksel", "çiftlik")

def kontrol(T, KAYNAK):
    sorun = []
    for h, u in T.items():
        tum = u["_p"] + u["_u"]
        duz = " ".join(tum)
        if re.search(r"[—–]", duz): sorun.append((h, "tire"))
        if ("peynir" in h or "kasar" in h) and any(w in duz.lower() for w in PEYNIR_YASAK): sorun.append((h, "peynir yasak kelime"))
        if not all(x.rstrip().endswith("?") for x in tum if x.startswith("### ")): sorun.append((h, "H3 soru değil"))
        if u["uyari"]: sorun.append((h, u["uyari"]))
        if not KAYNAK.get(h): sorun.append((h, "kaynak yok"))
        if duz.count("**") > 4: sorun.append((h, "fazla kalın"))
        if "benmari" in duz.lower(): sorun.append((h, "benmari"))
    return sorun

def ng(t, n=4):
    w = re.sub(r"[^\wçğıöşüâî ]", " ", t.lower()).split()
    return {tuple(w[i:i+n]) for i in range(len(w)-n+1)}

def benzerlik(T, esik=0.08):
    ks = list(T); g = {k: ng(" ".join(T[k]["_p"][1:] + T[k]["_u"][1:])) for k in ks}
    out = []
    for i in range(len(ks)):
        for j in range(i+1, len(ks)):
            a, b = g[ks[i]], g[ks[j]]
            if a and b:
                s = len(a & b) / len(a | b)
                if s >= esik: out.append((round(s, 2), ks[i], ks[j]))
    return sorted(out, reverse=True)

def md(T, KAYNAK, baslik):
    satir = [f"# {baslik}", "", "Durum: onay bekliyor. Shopify'a yüklenmedi.", ""]
    for h, u in T.items():
        satir += [f"## {u['ad']} (`{h}`)", f"Nasıl Hazırlanır: {u['pw']} kelime · Nerede Kullanılır: {u['uw']} kelime", ""]
        for x in u["_p"] + [""] + u["_u"]:
            satir += [("#" + x) if x.startswith("#") else x, ""]
        satir += ["**Kaynaklar** (sayfada görünmez):", ""] + [f"- {k}" for k in KAYNAK[h]] + ["", "---", ""]
    return "\n".join(satir)
