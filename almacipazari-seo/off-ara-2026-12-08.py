# Open Food Facts araması: tarif/karışım ürünler için benzer ürün etiketlerinin ortancası (2026-12-08).
# Uç: https://world.openfoodfacts.org/cgi/search.pl (açık veri, ODbL). Shopify'a yazmaz.
# Ürün adında FILTRE sözcüklerinden biri geçmeyen sonuç atılır. Çıktı: off-aday-2026-12-08.json
import json, sys, pathlib, statistics, urllib.request, urllib.parse, time
sys.stdout.reconfigure(encoding='utf-8')
d = pathlib.Path(__file__).parent

# anahtar -> (arama metni, ürün adında aranacak sözcükler)
Q = {
 "lahmacun": ("lahmacun", ["lahmacun"]),
 "kahke": ("kahke", ["kahke"]),
 "sucuk-baharati": ("sucuk baharatı", ["sucuk"]),
 "kofte-baharati": ("köfte baharatı", ["köfte", "kofte"]),
 "tavuk-baharati": ("tavuk baharatı", ["tavuk"]),
 "salata-zahter": ("zahter", ["zahter", "za'atar", "zaatar", "zatar"]),
 "uzum-sucuk": ("cevizli sucuk", ["sucuk", "köme", "kome"]),
 "pestil": ("pestil", ["pestil"]),
 "fistik-ezmesi": ("antep fıstığı ezmesi", ["fıstık", "fistik", "pistachio", "antep"]),
 "karisik-cerez": ("karışık çerez", ["karışık", "karisik", "çerez", "cerez"]),
 "koruk": ("koruk", ["koruk"]),
 "sarimsak-tursusu": ("sarımsak turşusu", ["sarımsak", "sarimsak"]),
 "karisik-tursu": ("karışık turşu", ["turşu", "tursu"]),
 "sumak-eksisi": ("sumak ekşisi", ["sumak"]),
 "sumak": ("sumak", ["sumak", "sumac"]),
 "mahlep": ("mahlep", ["mahlep", "mahleb", "mahlab"]),
 "firik": ("firik", ["firik", "freekeh"]),
 "kuru-kabak": ("kabak kurusu", ["kabak"]),
 "kuru-patlican-biber": ("dolmalık kuru", ["dolmalık", "dolmalik", "kuru"]),
 "karisik-salca": ("karışık salça", ["salça", "salca"]),
 "kahvalti-sos": ("acılı ezme", ["ezme"]),
 "pembe-biber": ("baies roses", ["baies roses", "pink pepper", "poivre rose"]),
 "haspir": ("aspir", ["aspir", "haspir", "safflower"]),
 "zeytinli-borek": ("zeytinli", ["zeytinli", "börek", "borek"]),
 "pistachio-baklava": ("şöbiyet", ["şöbiyet", "sobiyet", "baklava"]),
 "burma-kadayif": ("burma kadayıf", ["kadayıf", "kadayif"]),
 "fitil-lokum": ("fıstıklı lokum", ["lokum"]),
 "isot": ("isot", ["isot"]),
}

def ara(q):
    u = "https://world.openfoodfacts.org/cgi/search.pl?" + urllib.parse.urlencode(
        {"search_terms": q, "search_simple": 1, "json": 1, "page_size": 50,
         "fields": "code,product_name,brands,nutriments"})
    req = urllib.request.Request(u, headers={"User-Agent": "almacipazari-besin-arastirma/1.0"})
    return json.loads(urllib.request.urlopen(req, timeout=90).read())

K = {"kcal": "energy-kcal_100g", "yag": "fat_100g", "doymus": "saturated-fat_100g", "kh": "carbohydrates_100g",
     "seker": "sugars_100g", "lif": "fiber_100g", "protein": "proteins_100g", "tuz": "salt_100g"}
out = {}
for key, (q, filt) in Q.items():
    r = None
    for deneme in range(4):
        time.sleep(8)  # OFF arama sınırı: dakikada 10 istek
        try:
            r = ara(q); break
        except Exception as e:
            print(key, "tekrar", e); time.sleep(30)
    if r is None:
        print(key, "HATA"); continue
    ps = []
    for p in r.get("products", []):
        ad = (p.get("product_name") or "").lower()
        n = p.get("nutriments", {})
        if not any(f in ad for f in filt):
            continue
        if any(n.get(K[x]) in (None, "") for x in ("kcal", "yag", "kh", "protein")):
            continue
        ps.append({"code": p.get("code"), "ad": p.get("product_name"), "marka": p.get("brands"),
                   **{x: n.get(k) for x, k in K.items()}})
    med = {}
    for x in K:
        vals = [float(p[x]) for p in ps if p[x] not in (None, "")]
        if len(vals) >= 2:
            med[x] = round(statistics.median(vals), 2)
    out[key] = {"q": q, "n": len(ps), "ortanca": med, "urunler": ps}
    print(f"{key}: n={len(ps)} ortanca={med}")
    for p in ps[:6]:
        print("   ", p["code"], p["ad"], "|", p["marka"], "|", p["kcal"], p["yag"], p["kh"], p["protein"], p["tuz"])
(d / "off-aday-2026-12-08.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
