# Taslak ürünleri koleksiyonlara ekleme planı (2026-11-30)
# Çıktı: yedek-taslak-koleksiyon-2026-11-30.json (önceki durum), taslak-koleksiyon-plan-2026-11-30.json, scratchpad/col_mut.json
import json, sys, pathlib
SP = pathlib.Path(sys.argv[1])
ROOT = pathlib.Path(__file__).parent

# koleksiyon handle -> (collection id, conditions source id)  [elle dolan kaynaklar]
C = {
 "kuruluklar-ve-kurutulmus-sebzeler": (474998407468, 12584190252),
 "kuruyemisler": (474998440236, 12584223020),
 "sarkuteri": (474998571308, 12584255788),
 "baharatlar": (474998669612, 12584288556),
 "yoresel-yemekler": (474999062828, 12584386860),
 "pekmezler": (474999095596, 12584419628),
 "caylar": (474999128364, 12584452396),
 "salcalar": (475079377196, 12593725740),
 "kuru-meyveler": (475265499436, 12613419308),
 "bakliyatlar": (475303280940, 12616040748),
 "peynir-zeytin-1": (502309978412, 15692595500),
 "biber": (502310109484, 15692661036),
 "tahin-pekmez": (502310207788, 15692726572),
 "bitki-caylari": (502310273324, 15692759340),
 "meyve-kurulari": (502310633772, 15692890412),
 "salcalar-1": (502310797612, 15692955948),
 "sekerleme": (502310928684, 15693021484),
 "tursu": (502310961452, 15693054252),
 "antep-yemekleri": (502310994220, 15693087020),
 "sarkuteri-1": (502311026988, 15693119788),
 "antep-fistiklilar": (502315778348, 15693250860),
}
BAH = ("Baharatlar", ["baharatlar"])
CAY = (None, ["caylar", "bitki-caylari"])
KUR = ("Kuruyemişler", ["kuruyemisler"])
MEY = (None, ["kuru-meyveler", "meyve-kurulari"])
BAK = ("Bakliyatlar", ["bakliyatlar"])
YEM = ("Yöresel Yemekler", ["yoresel-yemekler", "antep-yemekleri"])
KRL = ("Kuruluklar Dolmalıklar", ["kuruluklar-ve-kurutulmus-sebzeler"])
P = {
 "beyaz-karabiber": ("Baharatlar", ["baharatlar", "biber"]),
 "yesil-karabiber": ("Baharatlar", ["baharatlar", "biber"]),
 "kirmizi-karabiber": ("Baharatlar", ["baharatlar", "biber"]),
 **{h: BAH for h in ["cemen-otu", "isirgan-tohumu", "chia-tohumu", "mahlep-tane", "sarimsak-tozu", "sogan-tozu",
                    "kabuk-tarcin", "seylan-tarcini-kabuk", "kakule", "mor-reyhan", "uzum-cekirdegi",
                    "himalaya-tuzu-iri", "himalaya-tuzu-toz"]},
 **{h: CAY for h in ["altin-otu", "hibiskus", "lavanta", "mor-reyhan-cayi", "kusburnu", "menengic-kahvesi-toz",
                    "menengic-kahvesi-macun", "turk-cayi-mayis-ozel-hasat-500-gr"]},
 **{h: KUR for h in ["file-badem", "makadamya-findigi", "makadamya-findigi-kabuklu", "pikan-cevizi", "menengic",
                    "kirik-leblebi", "kabak-cekirdegi-ici", "kabak-cekirdegi-cig", "kabak-cekirdegi-super-secme",
                    "findikici-kavrulmus-pikola"]},
 **{h: MEY for h in ["incir-naturel", "kayisi-sari-klasik", "cir-kayisi", "uzum-salkim"]},
 **{h: BAK for h in ["bakla", "basmati-pirinc", "kinoa", "sehriyeli-bulgur", "bugday-hediklik",
                    "bulgur-pilavlik-kepekli-tam-bugday"]},
 "sivri-biber-salcasi": (None, ["salcalar", "salcalar-1", "sarkuteri-1"]),
 "kizamik-sekeri": (None, ["sekerleme"]),
 "leblebi-sekeri": ("Kuruyemişler", ["kuruyemisler", "sekerleme"]),
 "yaprak-helva": (None, ["tahin-pekmez", "sekerleme", "sarkuteri-1"]),
 "leblebili-yaprak-helva": (None, ["tahin-pekmez", "sekerleme", "sarkuteri-1"]),
 "suzme-cicek-bali": (None, ["pekmezler", "tahin-pekmez"]),
 "corek-otu-bali": (None, ["pekmezler", "tahin-pekmez"]),
 "dil-peyniri": (None, ["sarkuteri", "peynir-zeytin-1", "sarkuteri-1"]),
 "sut-tozu": (None, ["sarkuteri", "sarkuteri-1"]),
 "havuclu-tursu": (None, ["sarkuteri", "tursu", "sarkuteri-1"]),
 **{h: YEM for h in ["lor-boregi", "eksili-ufak-kofte", "occe-mucver-kizartma"]},
 "fistikli-sekerli-borek": ("Yöresel Yemekler", ["yoresel-yemekler", "antep-yemekleri", "antep-fistiklilar"]),
 "kirmizi-cin-biber-kurusu": ("Kuruluklar Dolmalıklar", ["kuruluklar-ve-kurutulmus-sebzeler", "biber"]),
 "asma-yapragi": KRL,
 "antep-fistik-kiracagi-sari-dokme": (None, []),  # "Antep Fıstıkları" etiketiyle zaten Çerez'de
}
REMOVE_TAG = {"kizamik-sekeri": "Baharatlar"}  # şekerleme; Baharatlar etiketi onu Baharat koleksiyonuna sokuyor

now = json.load(open(sys.argv[2], encoding="utf-8"))["data"]["nodes"]
json.dump(now, open(ROOT / "yedek-taslak-koleksiyon-2026-11-30.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
assert len(now) == 61 and all(n["status"] == "DRAFT" for n in now)
missing = [n["handle"] for n in now if n["handle"] not in P]
assert not missing, missing

add_col = {}  # col handle -> [product ids]
tags_add, plan = [], []
for n in now:
    tag, cols = P[n["handle"]]
    have = {c["handle"] for c in n["collections"]["nodes"]}
    new = [c for c in cols if c not in have]
    for c in new:
        add_col.setdefault(c, []).append(n["id"])
    t = tag if tag and tag not in n["tags"] else None
    if t:
        tags_add.append((n["id"], t))
    plan.append({"handle": n["handle"], "id": n["id"], "tag_ekle": t, "tag_sil": REMOVE_TAG.get(n["handle"]),
                 "koleksiyon_ekle": new, "mevcut": sorted(have)})
json.dump(plan, open(ROOT / "taslak-koleksiyon-plan-2026-11-30.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

parts, var_defs, vars_ = [], [], {}
for i, (c, pids) in enumerate(sorted(add_col.items())):
    cid, sid = C[c]
    var_defs.append(f"$c{i}:CollectionUpdateInput!")
    vars_[f"c{i}"] = {"id": f"gid://shopify/Collection/{cid}", "sourcesToUpdate": [{"condition": {
        "id": f"gid://shopify/CollectionConditionsSource/{sid}",
        "inclusion": {"selectionsToAdd": [{"productId": p} for p in pids]}}}]}
    parts.append(f"c{i}:collectionUpdate(collection:$c{i}){{collection{{handle productsCount{{count}}}} job{{id}} userErrors{{field message}}}}")
for i, (pid, t) in enumerate(tags_add):
    parts.append(f't{i}:tagsAdd(id:"{pid}",tags:{json.dumps([t], ensure_ascii=False)}){{userErrors{{field message}}}}')
for i, n in enumerate([n for n in now if n["handle"] in REMOVE_TAG]):
    parts.append(f'r{i}:tagsRemove(id:"{n["id"]}",tags:{json.dumps([REMOVE_TAG[n["handle"]]], ensure_ascii=False)}){{userErrors{{field message}}}}')
q = "mutation(" + ",".join(var_defs) + "){" + " ".join(parts) + "}"
json.dump({"query": q, "variables": vars_}, open(SP / "col_mut.json", "w", encoding="utf-8"), ensure_ascii=False)
print("koleksiyon:", {c: len(p) for c, p in sorted(add_col.items())})
print("etiket ekle:", len(tags_add), "etiket sil:", len(REMOVE_TAG))
print("ürün başına yeni koleksiyon olmayan:", [p["handle"] for p in plan if not p["koleksiyon_ekle"] and not p["tag_ekle"]])
