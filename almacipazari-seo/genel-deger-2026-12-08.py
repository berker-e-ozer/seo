# Genel kaynak ve hesapla üretilen besin değerleri (2026-12-08). Shopify'a yazmaz.
# Çıktı: genel-deger-2026-12-08.json  {anahtar: {deger, kaynak, url}, "_eslesme": {handle: [kaynak, anahtar, tür, not, birim]}}
# 1) Kuru kabak ve kuru acur: TürKomp taze kaydının kuru maddesi %10 neme ölçeklenir.
#    %10 nem: TürKomp kuru sebze kayıtlarının ortalaması (patlıcan 8,61; dolmalık biber 10,33; bamya 10,70 g/100 g).
# 2) Limon tuzu: sitrik asit (E330). Enerji, Gıda Etiketleme ve Tüketicileri Bilgilendirme Yönetmeliği
#    (RG 26.01.2017/29960) md.36(1) ve Ek-10 çevrim faktörü: organik asit 3 kcal/g, 13 kJ/g. Diğer besin öğesi yok.
# 3) Open Food Facts ortancaları: off-aday-2026-12-08.json (off-ara-2026-12-08.py).
import json, sys, pathlib, re, importlib.util
sys.stdout.reconfigure(encoding='utf-8')
d = pathlib.Path(__file__).parent
s = importlib.util.spec_from_file_location("b", d / "besin-turkomp-build-2026-12-08.py")
B = importlib.util.module_from_spec(s); s.loader.exec_module(B)

def tk(slug):
    t = B.get(f"{B.BASE}/{slug}")
    v = {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
        c = B.cells(row)
        if len(c) >= 3 and c[2] and c[0] != "Bileşen":
            v.setdefault(f"{c[0]}|{c[1]}", c[2])
    return v

def kurut(v, nem=10.0):
    n = lambda k: float(v[k].replace(",", ".")) if k in v else None
    su = n("Su|g"); f = (100 - nem) / (100 - su)
    sk = sum(n(f"{x}|g") or 0 for x in ("Sakaroz", "Glukoz", "Fruktoz", "Laktoz", "Maltoz"))
    out = {"kcal": round(n("Enerji|kcal") * f), "kj": round(n("Enerji|kJ") * f), "yag": round(n("Yağ, toplam|g") * f, 1), "kh": round(n("Karbonhidrat|g") * f, 1),
           "lif": round(n("Lif, toplam diyet|g") * f, 1), "protein": round(n("Protein|g") * f, 1)}
    if sk: out["seker"] = round(sk * f, 1)
    if n("Tuz|mg") is not None: out["tuz"] = round(n("Tuz|mg") * f / 1000, 2)
    return out, su, f

G = {"_eslesme": {}}
for anahtar, slug, ad in [("kuru-kabak", "food-kabak-yazlik-sakiz-acik-yesil-198", "Kabak, yazlık, sakız, açık yeşil"),
                          ("kuru-acur", "food-acur-204", "Acur")]:
    v = tk(slug); deger, su, f = kurut(v)
    G[anahtar] = {"deger": deger, "url": f"{B.BASE}/{slug}",
                  "kaynak": f"TürKomp '{ad}' taze kaydından hesap (taze üründe su %{su:.1f}, kuru üründe %10 kabul edildi, katsayı {f:.2f})".replace(".", ",")}
    print(anahtar, deger)
G["limon-tuzu"] = {"deger": {"kcal": 300, "kj": 1300, "yag": 0, "kh": 0, "seker": 0, "lif": 0, "protein": 0, "tuz": 0},
                   "kaynak": "ürün sitrik asittir; enerji Gıda Etiketleme ve Tüketicileri Bilgilendirme Yönetmeliği md.36(1) ve Ek-10 çevrim faktörüyle (asitler 3 kcal/g) hesaplandı", "url": ""}
for h in ["dolmalik-kabak-kosesefer-sakiz", "kabak-kurusu-haylan-kabak-dogranmis", "dolmalik-kabak-haylan"]:
    G["_eslesme"][h] = ["GENEL", "kuru-kabak", "G", "hesap: taze kabak kaydı kurutmaya ölçeklendi", "100g"]
G["_eslesme"]["dolmalik-acur"] = ["GENEL", "kuru-acur", "G", "hesap: taze acur kaydı kurutmaya ölçeklendi", "100g"]
G["_eslesme"]["limon-tuzu"] = ["GENEL", "limon-tuzu", "G", "sitrik asit", "100g"]
G["_eslesme"]["bugday-cerezi-gavurga"] = ["TK", 755, "Y", "kavrulmuş buğday kaydı yok; aşurelik buğday", "100g"]

# 4) Literatür değerleri (kuru ürün, 100 g). Enerji Gıda Etiketleme Yönetmeliği Ek-10 faktörleriyle hesaplanır:
#    yağ 9 kcal/37 kJ, protein ve karbonhidrat 4 kcal/17 kJ, lif 2 kcal/8 kJ.
def enerji(yag, protein, kh, lif=0):
    return round(yag*9 + protein*4 + kh*4 + lif*2), round(yag*37 + protein*17 + kh*17 + lif*8)
LIT = {
 "sumak": ({"yag": 18.74, "protein": 4.69, "kh": 71.21},
           "kurutulmuş sumak meyvesi analizi (Molecules 2022, PMC9414570): yağ %18,74, protein %4,69, karbonhidrat %71,21 (farkla, lif dahil)",
           "https://pmc.ncbi.nlm.nih.gov/articles/PMC9414570/"),
 "mahlep": ({"yag": 31.80, "protein": 27.70, "kh": 32.36},
            "piyasa mahlep çekirdeği analizi (Güven ve ark. 2023): yağ %31,80, protein %27,70, karbonhidrat %32,36 (lif dahil)", ""),
 "bamya-tohumu": ({"yag": 6.91, "protein": 22.69, "kh": 42.74, "lif": 9.17},
                  "üç bamya çeşidinin tohum analizi ortalaması (Olasan ve ark., GRES): yağ %6,91, protein %22,69, lif %9,17, karbonhidrat %42,74",
                  "https://hspublishing.org/GRES/article/download/246/201/304"),
 "pembe-biber": ({"yag": 25.15, "protein": 10.04, "kh": 31.21},
                 "Schinus terebinthifolia meyvesi analizi (PMC11254949): yağ %25,15, protein %10,04, karbonhidrat %31,21",
                 "https://pmc.ncbi.nlm.nih.gov/articles/PMC11254949/"),
 "haspir": ({"yag": 3.9, "protein": 14.9, "kh": 42.7, "lif": 23.5},
            "aspir taç yaprağı analizi (Cafaro ve ark. 2025, Front Plant Sci, PMC12679661): kuru maddede protein %16,2, yağ %4,2, ham lif %25,6, kül %7,6; hava kurusu yaprakta %8 nem kabul edildi, karbonhidrat farkla",
            "https://pmc.ncbi.nlm.nih.gov/articles/PMC12679661/"),
 # Kuru bitki çayları, satışa sunulduğu hâliyle 100 g (Gıda Etiketleme Yönetmeliği md.36(2))
 "papatya-kuru": ({"yag": 5.8, "protein": 12.6, "kh": 74.9},
                  "kurutulmuş papatya çiçeği analizi (Almosawi 2020, Matricaria chamomilla): nem %2,86, protein %12,63, yağ %5,82, kül %3,81; karbonhidrat farkla (lif dahil)",
                  "https://www.cabidigitallibrary.org/doi/pdf/10.5555/20219822560"),
 "misir-puskulu-kuru": ({"yag": 0.3, "protein": 17.6, "kh": 28.6, "lif": 40.0},
                        "mısır püskülü yakın bileşimi (Hasanudin ve ark. 2012, Molecules, PMC6268265): nem %9,65, kül %3,91, yağ %0,29, protein %17,6, ham lif %40; karbonhidrat farkla",
                        "https://pmc.ncbi.nlm.nih.gov/articles/PMC6268265/"),
}
for k, (v, kaynak, url) in LIT.items():
    kc, kj = enerji(v["yag"], v["protein"], v["kh"], v.get("lif", 0))
    G[k] = {"deger": {"kcal": kc, "kj": kj, **{x: round(y, 1) for x, y in v.items()}}, "kaynak": kaynak, "url": url}
    print(k, G[k]["deger"])

# 5) Karışımlar: TürKomp ve USDA kayıtlarının ağırlıklı ortalaması (oran satıcıdan gelmedi; varsayım).
TKV = json.loads((d / "turkomp-veri-2026-12-08.json").read_text(encoding="utf-8"))
USV = {c["fdcId"]: c for l in json.loads((d / "usda-aday-2026-12-08.json").read_text(encoding="utf-8"))["aday"].values() for c in l}
def tkd(i):
    v = TKV[str(i)]["v"]; n = lambda k: float(v[k].replace(",", ".")) if k in v else 0.0
    return {"kcal": n("Enerji|kcal"), "kj": n("Enerji|kJ"), "yag": n("Yağ, toplam|g"), "kh": n("Karbonhidrat|g"),
            "lif": n("Lif, toplam diyet|g"), "protein": n("Protein|g"),
            "seker": sum(n(f"{x}|g") for x in ("Sakaroz", "Glukoz", "Fruktoz", "Laktoz", "Maltoz")), "tuz": n("Tuz|mg") / 1000}
def usd(i):
    m = {k: x[0] for k, x in USV[i]["n"].items()}; g = lambda k: m.get(k) or 0.0
    return {"kcal": g("208"), "kj": g("268"), "yag": g("204"), "kh": g("205") - g("291"), "lif": g("291"), "protein": g("203"),
            "seker": g("269"), "tuz": g("307") * 2.5 / 1000}
def karis(parcalar):
    out = {}
    for x in ("kcal", "kj", "yag", "kh", "lif", "protein", "seker", "tuz"):
        s = sum(w * p[x] for p, w in parcalar)
        out[x] = round(s) if x in ("kcal", "kj") else round(s, 2 if x == "tuz" else 1)
    if not all(p["seker"] for p, w in parcalar): del out["seker"]  # bir bileşende şeker verisi yoksa satır yazılmaz
    return out
# Oranlar satıcıdan (2026-12-08): gizli/oranlar.json dosyasından okunur (repoda yok).
# TürKomp acı ve tatlı biber salçasını ayırmıyor: iki biber payı da 181 nolu kayıttan.
# Menengiç: Özcan 2004, J Sci Food Agric 84:517-520 (tablo: Badem 2021, JOGHAT 4(2)): nem %6,17, protein %9,67,
# yağ %38,74, ham lif %10,9, kül %3,1; karbonhidrat farkla %31,42; Na 906,64 mg/kg.
mk, mj = enerji(38.74, 9.67, 31.42, 10.9)
MENENGIC = {"kcal": mk, "kj": mj, "yag": 38.74, "kh": 31.42, "lif": 10.9, "protein": 9.67, "seker": 0.0, "tuz": 90.664 * 2.5 / 1000}
ORAN = json.loads((d.parent / "gizli" / "oranlar.json").read_text(encoding="utf-8"))
G["uclu-salca"] = {"deger": karis(list(zip([tkd(181), tkd(170)], ORAN["uclu-salca"]))), "url": "",
                   "kaynak": "TürKomp biber salçası ve domates salçası kayıtlarından ürünün karışım oranına göre hesaplanmıştır"}
G["antep-cerezi"] = {"deger": karis(list(zip([MENENGIC, tkd(755), tkd(499), usd(170148)], ORAN["antep-cerezi"]))), "url": "",
                     "kaynak": "menengiç (Özcan 2004, J Sci Food Agric), TürKomp aşurelik buğday ve leblebi, USDA kendir tohumu (FDC 170148) kayıtlarından ürünün karışım oranına göre hesaplanmıştır"}
print("uclu-salca", G["uclu-salca"]["deger"]); print("antep-cerezi", G["antep-cerezi"]["deger"])
for h, k, notu in [("sumak-toz", "sumak", "literatür: kurutulmuş sumak"), ("sumak-tane", "sumak", "literatür: kurutulmuş sumak"),
                   ("mahlep", "mahlep", "literatür: mahlep çekirdeği"), ("bamya-tohumu", "bamya-tohumu", "literatür: bamya tohumu"),
("haspir-safran", "haspir", "literatür: aspir taç yaprağı (Cafaro 2025)"),
                   ("papatya", "papatya-kuru", "literatür: kuru papatya, satışa sunulduğu hâl"),
                   ("misir-puskulu", "misir-puskulu-kuru", "literatür: kuru mısır püskülü, satışa sunulduğu hâl"),
                   ("ucu-bir-arada-salca-aci-biber-tatli-biber-domates", "uclu-salca", "hesap: satıcı oranı (gizli)"),
                   ("karisik-antep-cerezi", "antep-cerezi", "hesap: satıcı oranı (gizli)")]:
    G["_eslesme"][h] = ["GENEL", k, "G", notu, "100g"]

(d / "genel-deger-2026-12-08.json").write_text(json.dumps(G, ensure_ascii=False, indent=1), encoding="utf-8")
