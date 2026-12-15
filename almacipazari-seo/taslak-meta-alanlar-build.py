# Taslak ürünlerin meta alanlarını kardeş aktif üründen üretir (2026-11-27).
# Girdi: kardeş ürün meta alanları (sib.json) ve taslak ürün listesi (p62.json), ikisi de scratchpad'de.
# Çıktı: scratchpad/t4.json (metafieldsSet partileri).
import json, sys, pathlib
SP = pathlib.Path(sys.argv[1])
N = json.load(open(SP / "sib.json", encoding="utf-8"))["data"]["products"]["nodes"]
S = {n["handle"]: {(m["namespace"], m["key"]): m for m in n["metafields"]["nodes"]} for n in N}
SIBID = {n["handle"]: n["id"] for n in N}
P62 = json.load(open(SP / "p62.json"))
MO = lambda x: f"gid://shopify/Metaobject/{x}"
NOPRES, NOFLAV, NOCOL, VEGAN, VEGE, NOSUG, NOGMO = [MO(x) for x in (115249447212, 106939416876, 106939351340, 106939285804, 106939253036, 106939318572, 106939384108)]
TANE, TOZ = MO(141652623660), MO(141652853036)
NUT, GLU, MILK = MO(127160811820), MO(128107249964), MO(141652295980)
DOGAL = "gid://shopify/MediaImage/41878537503020"
COPY = {("custom", "birlikte_iyi_gider"), ("custom", "healthy_image"), ("custom", "healthy_label"), ("custom", "nutriscore"),
        ("custom", "product_icon_list_title"), ("custom", "nuts_allergy_label"), ("custom", "nuts_allergy_image"),
        ("custom", "milk_allergy_label"), ("custom", "milk_allergy_image"), ("custom", "wheat_allergy_name"), ("custom", "wheat_allergy_image"),
        ("custom", "sesame_allergy_label"), ("custom", "sesame_allergy_image"), ("shopify", "allergen-information"),
        ("shopify", "dietary-preferences"), ("shopify", "food-product-form"), ("shopify", "nut-seed-type"),
        ("shopify", "nut-processing-method"), ("shopify", "tea-input-type"), ("shopify", "heating-instructions"),
        ("mm-google-shopping", "google_product_category"), ("mc-facebook", "google_product_category")}
KEYNS = {k: ns for ns, k in COPY}
TYPES = {("custom", "nutriscore"): "single_line_text_field", ("custom", "healthy_label"): "single_line_text_field",
         ("custom", "healthy_image"): "file_reference", ("shopify", "allergen-information"): "list.metaobject_reference",
         ("shopify", "dietary-preferences"): "list.metaobject_reference", ("shopify", "food-product-form"): "list.metaobject_reference"}
NUTSIB = {"nut-seed-type": None, "nut-processing-method": None, "allergen-information": [NUT]}
SEED = {"nut-processing-method": None, "dietary-preferences": [NOPRES, VEGAN, VEGE]}
NONUT = {"allergen-information": None, "nuts_allergy_label": None, "nuts_allergy_image": None, "product_icon_list_title": None}
HELVA = {**NONUT, "sesame_allergy_label": None, "sesame_allergy_image": None, "dietary-preferences": None}
TUZ = [NOPRES, NOFLAV, NOCOL, VEGAN, VEGE, NOSUG]
BAL = {"nutriscore": "4", "healthy_label": "Doğal", "healthy_image": DOGAL, "dietary-preferences": [NOPRES, NOFLAV, NOCOL, VEGE]}
D = {
 "altin-otu": ("papatya", {}), "cemen-otu": ("kimyon-tane", {}), "isirgan-tohumu": ("kimyon-tane", {}), "chia-tohumu": ("kimyon-tane", {}),
 "mahlep-tane": ("kimyon-tane", {}), "sarimsak-tozu": ("tarcin-toz", {}), "sogan-tozu": ("tarcin-toz", {}), "uzum-cekirdegi": ("kimyon-tane", {}),
 "kabuk-tarcin": ("karanfil", {}), "kabuk-tarcin-2": ("karanfil", {}), "kakule": ("karanfil", {}), "mor-reyhan": ("kuru-nane", {}),
 "beyaz-karabiber": ("karabiber-tane", {}), "kirmizi-karabiber": ("karabiber-tane", {}), "yesil-karabiber": ("karabiber-tane", {}),
 "hibiskus": ("papatya", {}), "lavanta": ("papatya", {}), "mor-reyhan-cay": ("papatya", {}), "kusburnu": ("papatya", {}),
 "file-badem": ("bademici-cig-yerli-xl-1", {}),
 "makedemya-findigi": ("kaju-cig", NUTSIB), "makedemya-findigi-kabuklu": ("kaju-cig", NUTSIB),
 "pikan-cevizi": ("kaju-cig", NUTSIB), "menengic": ("kaju-cig", NUTSIB),
 "kabak-cekirdegi-ici": ("leblebi-citir", SEED), "kabak-cekirdegi-cig": ("leblebi-citir", SEED), "kabak-cekirdek-super-secme-2": ("leblebi-citir", SEED),
 "kirik-leblebi": ("leblebi-citir", {}), "antep-fistik-ici-kirmizi": ("antep-fistik-ici-gulic", {}),
 "findikici-kavrulmus-pikola": ("findikici-giresun-kavrulmus", {}),
 "incir-naturel": ("incir-duble", {}), "cir-kayisi": ("kayisi-gunkurusu", {}), "kayisi-sari-klasik": ("kayisi-gunkurusu", {}),
 "uzum-salkim": ("uzum-antep-karasi", {}),
 "bakla": ("kuru-fasulye-seker", {}), "basmati-pirinc": ("pirinc-baldo-xl", {}), "kinoa": ("kuru-fasulye-seker", {}),
 "sehriye-bulgur": ("bulgur-cig", {}), "bulgur-pilavlik-kepekli-tam-bugday": ("bulgur-cig", {}), "bugday-hediklik": ("bugday-asurelik-dogme", {}),
 "sivri-biber-salcasi": ("biber-salca-aci", {}),
 "himalaya-tuzu-iri": ("kimyon-tane", {"food-product-form": None, "dietary-preferences": TUZ}),
 "toz-himalaya-tuzu": ("kimyon-tane", {"food-product-form": [TOZ], "dietary-preferences": TUZ}),
 "sut-tozu": ("kars-eski-kasar-peynir", {"food-product-form": [TOZ], "dietary-preferences": [VEGE], "nutriscore": "3", "birlikte_iyi_gider": None}),
 "leblebi-sekeri": ("badem-sekeri", NONUT), "kizamik-sekeri": ("badem-sekeri", NONUT),
 "yaprak-helva": ("tahin-helva-fistikli", HELVA), "leblebili-yaprak-helva": ("tahin-helva-fistikli", HELVA),
 "dil-peyniri": ("kars-eski-kasar-peynir", {}), "havuclu-tursu": ("sarimsak-tursusu", {}),
 "lorlu-borek": ("zeytinli-borek", {"allergen-information": [GLU, MILK], "nuts_allergy_label": None, "nuts_allergy_image": None}),
 "fistikli-pide": ("zeytinli-borek", {"allergen-information": [GLU, NUT], "milk_allergy_label": None, "milk_allergy_image": None}),
 "eksili-kofteli-corba": ("icli-kofte", {"allergen-information": [GLU]}), "occe-mucver-kizartma": ("icli-kofte", {"allergen-information": None}),
 "suzme-cicek-bali": (None, BAL), "corek-otu-bali": (None, BAL),
 "menengic-kahvesi": ("turk-kahvesi", {}), "menengic-kahvesi-sivi": ("turk-kahvesi", {}),
 "mini-biber": ("atom-sus-biber", {}), "yaprak": ("dolmalik-biber-aci", {}),
 "turk-cayi-mayis-ozel-hasat-500-gr": ("seylan-cayi-klasik-kacak", {}),
}
FORM = {h: [TANE] for h in ("cemen-otu", "isirgan-tohumu", "chia-tohumu", "mahlep-tane", "uzum-cekirdegi")}
FORM.update({h: [TOZ] for h in ("sarimsak-tozu", "sogan-tozu")})

out, report = [], {}
for h, (pid, _) in P62.items():
    if h not in D:
        report[h] = "atlandı"; continue
    sib, ov = D[h]
    vals = {}
    if sib:
        for k, m in S[sib].items():
            if k in COPY:
                vals[k] = (m["type"], m["value"])
    for key, v in {**({"food-product-form": FORM[h]} if h in FORM else {}), **ov}.items():
        k = (KEYNS[key], key)
        if v is None:
            vals.pop(k, None); continue
        t = vals[k][0] if k in vals else TYPES[k]
        vals[k] = (t, v if isinstance(v, str) else json.dumps(v))
    if vals.get(("custom", "healthy_label"), ("", ""))[1] == "Organik":
        vals[("custom", "healthy_label")] = ("single_line_text_field", "Doğal")
        vals[("custom", "healthy_image")] = ("file_reference", DOGAL)
    for (ns, k), (t, v) in vals.items():
        out.append({"ownerId": f"gid://shopify/Product/{pid}", "namespace": ns, "key": k, "type": t, "value": v})
    report[h] = f"{sib}:{len(vals)}"
# Aktif Karabiber Tane'deki "Organik" rozeti
out.append({"ownerId": SIBID["karabiber-tane"], "namespace": "custom", "key": "healthy_label", "type": "single_line_text_field", "value": "Doğal"})
out.append({"ownerId": SIBID["karabiber-tane"], "namespace": "custom", "key": "healthy_image", "type": "file_reference", "value": DOGAL})
B = [out[i:i + 25] for i in range(0, len(out), 25)]
for j in range(0, len(B), 7):  # her çağrıda en fazla 7 metafieldsSet
    ch = B[j:j + 7]
    q = "mutation(" + ",".join(f"$m{i}:[MetafieldsSetInput!]!" for i in range(len(ch))) + "){" + \
        " ".join(f"s{i}:metafieldsSet(metafields:$m{i}){{userErrors{{field message code}}}}" for i in range(len(ch))) + "}"
    (SP / f"t4_{j // 7}.json").write_text(json.dumps({"q": q, "v": {f"m{i}": b for i, b in enumerate(ch)}},
                                                    ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(len(out), "alan,", len(B), "parti")
print({k: v for k, v in report.items()})
