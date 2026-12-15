# 70 taslak ürünün yeni metinlerini birleştirir, set geneli kontrol yapar, onay dosyası ve yükleme paketlerini üretir (2026-12-01).
# Shopify'a YAZMAZ. Yükleme ayrı adımdır ve kullanıcı onayı ister.
import importlib.util, pathlib, json, re
d = pathlib.Path(__file__).parent
def yukle(f):
    s = importlib.util.spec_from_file_location(f.replace("-", "_")[:-3], d / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
y = yukle("yeni-metin-ortak.py")
gruplar = [("Örnek (4)", yukle("ornek-metin-2026-12-01.py")), ("A: Baharat", yukle("yeni-metin-a-baharat.py")),
           ("B: Çay ve kuruyemiş", yukle("yeni-metin-b-cay-kuruyemis.py")), ("C: Diğer", yukle("yeni-metin-c-diger.py"))]
T, K = {}, {}
for _, m in gruplar:
    for h in m.T:
        assert h not in T, h
    T.update(m.T); K.update(m.KAYNAK)

# Kapsam: eski derin metin setiyle aynı 70 ürün
eski = json.load(open(d / "yedek-derin-metin-oncesi-2026-11-30.json", encoding="utf-8"))
eski_h = {x["handle"] for x in eski} if isinstance(eski, list) else set(eski)
print("ürün:", len(T), "| eksik:", sorted(eski_h - set(T)), "| fazla:", sorted(set(T) - eski_h))

sorun = y.kontrol(T, K)
print("SORUN:", sorun or "yok")
print("BENZER (>=0.08):", y.benzerlik(T) or "yok")
pw = [v["pw"] for v in T.values()]; uw = [v["uw"] for v in T.values()]
print(f"kelime ort. üretim {sum(pw)/len(pw):.0f}, kullanım {sum(uw)/len(uw):.0f}; min {min(pw)}/{min(uw)}")

# Tekrarlanan cümleler (3+ üründe birebir aynı cümle)
say = {}
for h, v in T.items():
    for x in v["_p"] + v["_u"]:
        for c in re.split(r"(?<=[.?])\s+", x.replace("**", "")):
            if len(c.split()) >= 6 and not c.startswith("#"): say.setdefault(c, set()).add(h)
tekrar = {c: sorted(hs) for c, hs in say.items() if len(hs) >= 3}
print("3+ üründe aynı cümle:", len(tekrar)); [print("  ", len(v), c) for c, v in sorted(tekrar.items(), key=lambda x: -len(x[1]))[:8]]

# Onay dosyası
bolum = ["# Yeni ürün metinleri (70 ürün), 2026-12-01", "",
         "Durum: onay bekliyor. Shopify'a yüklenmedi.", "",
         "Kurallar: ilk paragraf doğrudan cevap, alt başlıklar soru biçiminde, her bilgi satıcı verisi ya da kaynaklı, kapanış tekrarı yok, tire yok.",
         "Salçalar kullanıcı kararıyla 'buharda yoğunlaştırılır' olarak yazıldı.", ""]
for ad, m in gruplar:
    bolum += [y.md(m.T, m.KAYNAK, ad).replace("Durum: onay bekliyor. Shopify'a yüklenmedi.\n\n", ""), ""]
(d / "yeni-metinler-onay-2026-12-01.md").write_text("\n".join(bolum).replace("\n# ", "\n# ", 1), encoding="utf-8")

# Yükleme paketleri (metafieldsSet, 25'lik). Ürün id'leri taslak ham dosyasından.
ham = json.load(open(d / "taslak-metin-denetim-ham-2026-11-30.json", encoding="utf-8"))
ham = ham.get("data", ham)["products"]; ham = ham.get("nodes", ham)
gid = {p["handle"]: p["id"] for p in ham}
mf = []
for h, v in T.items():
    for key, val in (("production", v["production"]), ("usage", v["usage"])):
        mf.append({"ownerId": gid[h], "namespace": "custom", "key": key, "type": "rich_text_field",
                   "value": val if isinstance(val, str) else json.dumps(val, ensure_ascii=False)})
for i in range(0, len(mf), 25):
    (d / f"yeni-gonder-{i//25+1}.json").write_text(json.dumps({"metafields": mf[i:i+25]}, ensure_ascii=False), encoding="utf-8")
print("metafield:", len(mf), "paket:", (len(mf)+24)//25)
