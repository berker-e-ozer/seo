# USDA FoodData Central aday araması (2026-12-08). Shopify'a yazmaz.
# Uç: https://fdc.nal.usda.gov/portal-data/external/search (portalın kendi araması, anahtar gerekmez).
# Kullanım: python usda-ara-2026-12-08.py  -> usda-aday-2026-12-08.json ve ekrana ilk 4 aday.
import json, sys, pathlib, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
d = pathlib.Path(__file__).parent

# handle -> USDA arama metni (İngilizce açıklama sözcükleri)
Q = {
 "kimyon-tane": "Spices, cumin seed", "kimyon-toz": "Spices, cumin seed",
 "kisnis": "Spices, coriander seed", "tarcin-toz": "Spices, cinnamon, ground",
 "kabuk-tarcin": "Spices, cinnamon, ground", "seylan-tarcini-kabuk": "Spices, cinnamon, ground",
 "zencefil-toz": "Spices, ginger, ground", "zencefil-tane": "Spices, ginger, ground",
 "zerdecal-toz": "Spices, turmeric, ground", "zerdecal-tane": "Spices, turmeric, ground",
 "yenibahar-tane": "Spices, allspice, ground", "yenibahar-toz": "Spices, allspice, ground",
 "muskat-hint-cevizi": "Spices, nutmeg, ground", "karanfil": "Spices, cloves, ground",
 "kakule": "Spices, cardamom", "defne-yapragi": "Spices, bay leaf", "biberiye": "Spices, rosemary, dried",
 "tarhun": "Spices, tarragon, dried", "kori": "Spices, curry powder", "sogan-tozu": "Spices, onion powder",
 "ada-cayi": "Spices, sage, ground", "rezene": "Spices, fennel seed", "papatya": "Tea, herb, chamomile",
 "mate-cayi": "Beverages, mate", "yesil-cay-seylan": "Tea, green", "sumak-toz": "sumac",
 "sumak-tane": "sumac", "haspir-safran": "safflower", "kirmizi-karabiber": "pink peppercorn",
 "yesil-karabiber": "Spices, pepper, black", "mahlep": "mahleb", "limon-tuzu": "citric acid",
 "chia-tohumu": "Seeds, chia seeds, dried", "kinoa": "Quinoa, uncooked",
 "kendir-tohumu-cig": "Seeds, hemp seed, hulled", "kendir-tohumu-kavrulmus": "Seeds, hemp seed, hulled",
 "mas-fasulyesi-yerli": "Mung beans, mature seeds, raw", "firik-bulguru": "freekeh",
 "sehriye-kavrulmus-tel": "Pasta, dry, enriched", "bademici-cig-yerli-xl-1": "Nuts, almonds",
 "bademici-cig-kabuksuz": "Nuts, almonds", "file-badem": "Nuts, almonds",
 "kaju-cig": "Nuts, cashew nuts, raw", "kaju-firinda-kavrulmus-kabuklu-xl-1": "Nuts, cashew nuts, dry roasted, without salt",
 "kaju-firinda-kavrulmus-kabuksuz-xl": "Nuts, cashew nuts, dry roasted, without salt",
 "ay-cekirdegi-ici-cig": "Seeds, sunflower seed kernels, dried",
 "karpuz-cekirdek-kavrulmus-xl": "Seeds, watermelon seed kernels, dried",
 "sadeyag": "Butter oil, anhydrous", "uzum-cekirdeksiz-ozbek": "Raisins, dark, seedless",
 "cennet-hurmasi": "Persimmons, japanese, dried", "kirmizi-erik": "Plums, dried",
 "badem-sekeri": "Candies, sugar-coated almonds", "bamya-tohumu": "okra seed",
 "lahmacun": "lahmacun", "zeytinyagli-dolma": "Stuffed grape leaves", "sarimsak-tursusu": "pickled garlic",
 "deve-gozu": "Spices, thyme, dried", "limonlu-melisa-1": "lemon balm", "misir-puskulu": "corn silk",
}

def ara(q):
    body = json.dumps({"includeDataTypes": {"SR Legacy": True, "Foundation": True, "Survey (FNDDS)": True},
                       "generalSearchInput": q, "pageNumber": 1,
                       "sortCriteria": {"sortColumn": "score", "sortDirection": "desc"}}).encode()
    req = urllib.request.Request("https://fdc.nal.usda.gov/portal-data/external/search", data=body,
                                 headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    return json.loads(urllib.request.urlopen(req, timeout=60).read())

cache = {}
for q in sorted(set(Q.values())):
    r = ara(q)
    cache[q] = [{"fdcId": f["fdcId"], "desc": f["description"], "type": f["dataType"],
                 "n": {x["nutrientNumber"]: [x["value"], x["unitName"]] for x in f.get("foodNutrients", [])}}
                for f in r.get("foods", [])[:6]]
    print(q, "->", " || ".join(f'{c["fdcId"]} {c["desc"]} ({c["type"]})' for c in cache[q][:4]))
(d / "usda-aday-2026-12-08.json").write_text(json.dumps({"Q": Q, "aday": cache}, ensure_ascii=False, indent=1), encoding="utf-8")
