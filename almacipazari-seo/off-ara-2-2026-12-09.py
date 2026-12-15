# Open Food Facts ek arama (2026-12-09): kuru bitki çayları (100 g kuru ürün) ve zahter/za'atar karışımları.
# Yalnız kuru ürün etiketleri alınır: enerji >= 100 kcal/100 g (demlenmiş değerler elenir). Çıktı: off-aday-2-2026-12-09.json
import json, sys, pathlib, statistics, urllib.request, urllib.parse, time
sys.stdout.reconfigure(encoding='utf-8')
d = pathlib.Path(__file__).parent
Q = {
 "papatya-kuru": ("papatya", ["papatya", "chamomile", "kamille"]),
 "yesil-cay-kuru": ("yeşil çay", ["yeşil çay", "yesil cay", "green tea"]),
 "ada-cayi-kuru": ("adaçayı", ["ada çayı", "adaçayı", "adacayi", "sage", "salbei"]),
 "melisa-kuru": ("melisa", ["melisa", "melissa", "lemon balm"]),
 "mate-kuru": ("yerba mate", ["mate"]),
 "ihlamur-kuru": ("ıhlamur", ["ıhlamur", "ihlamur", "linden", "lindenblüten"]),
 "zaatar": ("zaatar", ["zahter", "za'atar", "zaatar", "zatar", "zaatar"]),
 "zaatar-2": ("za'atar", ["zahter", "za'atar", "zaatar", "zatar"]),
}
def ara(q):
    u = "https://world.openfoodfacts.org/cgi/search.pl?" + urllib.parse.urlencode(
        {"search_terms": q, "search_simple": 1, "json": 1, "page_size": 100, "fields": "code,product_name,brands,nutriments"})
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "almacipazari-besin-arastirma/1.0"}), timeout=90).read())
K = {"kcal": "energy-kcal_100g", "yag": "fat_100g", "doymus": "saturated-fat_100g", "kh": "carbohydrates_100g",
     "seker": "sugars_100g", "lif": "fiber_100g", "protein": "proteins_100g", "tuz": "salt_100g"}
out = {}
for key, (q, filt) in Q.items():
    r = None
    for _ in range(4):
        time.sleep(8)
        try: r = ara(q); break
        except Exception as e: print(key, "tekrar", e); time.sleep(30)
    if r is None: print(key, "HATA"); continue
    ps = []
    for p in r.get("products", []):
        ad = (p.get("product_name") or "").lower(); n = p.get("nutriments", {})
        if not any(f in ad for f in filt): continue
        if any(n.get(K[x]) in (None, "") for x in ("kcal", "yag", "kh", "protein")): continue
        if float(n.get(K["kcal"])) < 100: continue
        ps.append({"code": p.get("code"), "ad": p.get("product_name"), "marka": p.get("brands"), **{x: n.get(k) for x, k in K.items()}})
    med = {x: round(statistics.median([float(p[x]) for p in ps if p[x] not in (None, "")]), 2)
           for x in K if len([p for p in ps if p[x] not in (None, "")]) >= 2}
    out[key] = {"q": q, "n": len(ps), "ortanca": med, "urunler": ps}
    print(f"{key}: n={len(ps)} ortanca={med}")
    for p in ps[:8]: print("   ", p["code"], p["ad"], "|", p["marka"], "|", p["kcal"], p["yag"], p["kh"], p["lif"], p["protein"], p["tuz"])
(d / "off-aday-2-2026-12-09.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
