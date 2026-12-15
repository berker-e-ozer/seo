# 52 ürün için metafieldsSet ve productUpdate yükleri (2026-11-27).
# Metinler bos-metinler-build.py'den gelir. Yeni ürünlerin diğer alanları aynı kategorideki kardeş üründen alınır.
import json, pathlib, sys, importlib.util
d = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("m", d / "meta-alan-metinleri-build.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
besin = m.besin
U = json.load(open(d / "bos-metinler-2026-11-27.json", encoding="utf-8"))
P = lambda n: f"gid://shopify/Product/{n}"
MO = lambda n: f"gid://shopify/Metaobject/{n}"
NOPRES, NOFLAV, NOCOL, VEGAN, VEGE, NOSUG, NOGMO = (MO(115249447212), MO(106939416876), MO(106939351340),
    MO(106939285804), MO(106939253036), MO(106939318572), MO(106939384108))
DOGAL_IMG = "gid://shopify/MediaImage/41878537503020"

# Kardeş ürünlerin besin değerleri (Shopify'daki değerlerle aynı)
PB_ACI = [("Enerji","282 kcal"),("Toplam Yağ","14.3 g — %20"),("Doymuş Yağ","2.5 g — %13"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","60 mg — %3"),("Toplam Karbonhidrat","49.0 g — %18"),("Lif","24.0 g — %86"),("Toplam Şeker","7.5 g"),("Protein","12.0 g"),("Kalsiyum","135 mg — %10"),("Demir","5.9 mg — %33"),("Potasyum","1980 mg — %42")]
PB_TATLI = [("Enerji","275 kcal"),("Toplam Yağ","13.5 g — %19"),("Doymuş Yağ","2.3 g — %12"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","55 mg — %2"),("Toplam Karbonhidrat","50.5 g — %18"),("Lif","22.5 g — %80"),("Toplam Şeker","8.0 g"),("Protein","11.5 g"),("Kalsiyum","130 mg — %10"),("Demir","5.2 mg — %29"),("Potasyum","1850 mg — %39")]
PB_IPEK = [("Enerji","282 kcal"),("Toplam Yağ","14.3 g — %20"),("Doymuş Yağ","2.5 g — %13"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","45 mg — %2"),("Toplam Karbonhidrat","49.9 g — %18"),("Lif","34.9 g — %125"),("Toplam Şeker","7.2 g"),("Protein","12 g"),("Kalsiyum","148 mg — %11"),("Demir","7.8 mg — %43"),("Potasyum","2000 mg — %43")]
PB_PSIKO = [("Enerji","318 kcal"),("Toplam Yağ","17.3 g — %25"),("Doymuş Yağ","3.3 g — %17"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","30 mg — %1"),("Toplam Karbonhidrat","56.6 g — %21"),("Lif","27.2 g — %97"),("Toplam Şeker","10.3 g"),("Protein","12.0 g"),("Kalsiyum","150 mg — %12"),("Demir","7.8 mg — %43"),("Potasyum","2010 mg — %43")]
TOZ_ACI = [("Enerji","282 kcal — %14"),("Toplam Yağ","13 g — %17"),("Doymuş Yağ","2.1 g — %11"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","30 mg — %1"),("Toplam Karbonhidrat","49 g — %18"),("Lif","27.2 g — %97"),("Toplam Şeker","10.3 g"),("Protein","12 g"),("Kalsiyum","164 mg — %13"),("Demir","13.4 mg — %74"),("Potasyum","2340 mg — %50")]
TOZ_TATLI = [("Enerji","282 kcal — %14"),("Toplam Yağ","13 g — %17"),("Doymuş Yağ","2 g — %10"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","30 mg — %1"),("Toplam Karbonhidrat","54 g — %20"),("Lif","34.9 g — %125"),("Toplam Şeker","10 g"),("Protein","14.1 g"),("Kalsiyum","229 mg — %18"),("Demir","21.1 mg — %117"),("Potasyum","2280 mg — %49")]
ERIK = [("Enerji","250 kcal"),("Toplam Yağ","0.4 g — %1"),("Doymuş Yağ","0.1 g — %1"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","3 mg — %0"),("Toplam Karbonhidrat","66 g — %24"),("Lif","7.5 g — %27"),("Toplam Şeker","39 g"),("Protein","2.3 g"),("Kalsiyum","45 mg — %3"),("Demir","1 mg — %6"),("Potasyum","750 mg — %16")]
TURSU = [("Enerji","18 kcal"),("Toplam Yağ","0.2 g — %0"),("Doymuş Yağ","0 g — %0"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","950 mg — %41"),("Toplam Karbonhidrat","3.5 g — %1"),("Lif","1.2 g — %4"),("Toplam Şeker","1.5 g"),("Protein","0.9 g")]
PEKMEZ = [("Enerji","293 kcal — %15"),("Toplam Yağ","0.1 g — %0"),("Doymuş Yağ","0 g — %0"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","32 mg — %1"),("Toplam Karbonhidrat","72 g — %26"),("Lif","0.5 g — %2"),("Toplam Şeker","65 g"),("Protein","1.8 g"),("Kalsiyum","80 mg — %6"),("Demir","4.7 mg — %26"),("Potasyum","760 mg — %16")]

PB_FORM_PUL, PB_FORM_TOZ = [MO(141652394284)], [MO(141652853036)]
EK = {
 "pul-biber-aci-ev-tipi-cam-baharatlik-100gr": dict(cat="fb-2-16-3", nut=PB_ACI, ns="1", diet=[NOPRES,NOFLAV,NOCOL], form=PB_FORM_PUL, rel=[9327272132908,10309564236076,10309564530988]),
 "pul-biber-tatli-ev-tipi-cam-baharatlik-100gr": dict(cat="fb-2-16-3", nut=PB_TATLI, ns="1", diet=[NOPRES,NOFLAV,NOCOL], form=PB_FORM_PUL, rel=[9327272395052,10310102876460,10309549687084]),
 "pul-biber-ipek-aci-cam-baharatlik-100gr": dict(cat="fb-2-16-3", nut=PB_IPEK, ns="1", diet=[NOPRES,NOFLAV,NOCOL,VEGAN,VEGE], form=PB_FORM_PUL, rel=[9327272231212,10309549687084,10309564236076]),
 "pul-biber-psikopat-aci-cam-baharatlik-100gr": dict(cat="fb-2-16-3", nut=PB_PSIKO, ns="1", diet=[NOPRES,NOFLAV,NOCOL,VEGAN,VEGE], form=PB_FORM_PUL, rel=[9327272329516,10309549687084,10309564530988]),
 "toz-biber-aci-cam-baharatlik-100gr": dict(cat="fb-2-16-1", nut=TOZ_ACI, ns="1", diet=[NOPRES,NOFLAV,NOCOL], form=PB_FORM_TOZ, rel=[9327272493356,10310102876460,10309549687084]),
 "toz-biber-tatli-cam-baharatlik-100gr": dict(cat="fb-2-16-1", nut=TOZ_TATLI, ns="1", diet=[NOPRES,NOFLAV,NOCOL,VEGAN,VEGE], form=PB_FORM_TOZ, rel=[9327272689964,10310102843692,10309564006700]),
 "aci-pul-biber-seti": dict(ns="1", diet=[NOPRES,NOFLAV,NOCOL,VEGAN,VEGE], rel=[9327272132908,9327272231212,9327272329516]),
 "pul-biberle-tanisma-seti-7li": dict(ns="1", diet=[NOPRES,NOFLAV,NOCOL,VEGAN,VEGE], rel=[9327272132908,9327272395052,9327272591660]),
 "mangal-seti": dict(ns="1", diet=[NOPRES,NOFLAV,NOCOL], rel=[9327287992620,9327283667244,9327284814124]),
 "5li-salca-seti-yeni-sezon": dict(ns="1", diet=[NOPRES,NOFLAV,NOGMO,VEGAN,VEGE], rel=[9327270330668,9327283503404,9327270527276]),
 "kirmizi-erik": dict(nut=ERIK, ns="1", diet=[NOPRES,NOSUG,NOCOL,NOFLAV,VEGE,VEGAN], rel=[9327276425516,9327277375788,9327276196140]),
 "koruk-tursusu": dict(nut=TURSU, ns="3", diet=[NOPRES,NOFLAV,VEGE,VEGAN], rel=[9327282585900,9321744826668,9658756071724]),
 "uzum-pekmezi-sivi": dict(nut=PEKMEZ, ns="3", diet=[NOPRES,NOFLAV,NOSUG,NOCOL], rel=[10251326193964,9321744695596,9321744466220]),
 "taze-antep-ben-fistik": dict(ns="1", rel=[9327272821036,9321742106924,9327273279788]),
 "okula-merhaba-paketi": dict(ns="2", rel=[9327275311404,9327274950956,9327270101292]),
 "turk-kahvesi": dict(ns="2", rel=[9681907253548,9774455128364,9670240043308]),
}
VENDOR = "Almacı | Tarihi Gaziantep Bakkalı"

def mf(o, ns, k, t, v):
    return {"ownerId": o, "namespace": ns, "key": k, "type": t, "value": v if isinstance(v, str) else json.dumps(v)}

out, prod = [], []
for h, u in U.items():
    o = u["id"]
    out += [mf(o, "custom", "production", "rich_text_field", u["production"]), mf(o, "custom", "usage", "rich_text_field", u["usage"])]
    e = EK.get(h)
    if e:
        out += [mf(o, "custom", "nutriscore", "single_line_text_field", e["ns"]),
                mf(o, "custom", "birlikte_iyi_gider", "list.product_reference", [P(x) for x in e["rel"]])]
        if h != "turk-kahvesi":
            out += [mf(o, "custom", "healthy_label", "single_line_text_field", "Doğal"), mf(o, "custom", "healthy_image", "file_reference", DOGAL_IMG)]
        if e.get("nut"):
            out.append(mf(o, "custom", "nutritional_info", "rich_text_field", besin(e["nut"])))
        if e.get("form"):
            out.append(mf(o, "shopify", "food-product-form", "list.metaobject_reference", e["form"]))
    if u.get("dietary") or (e and e.get("diet")):
        out.append(mf(o, "shopify", "dietary-preferences", "list.metaobject_reference", u.get("dietary") or e["diet"]))
    if u.get("nuts"):
        out += [mf(o, "custom", "product_icon_list_title", "single_line_text_field", "Alerjenler"),
                mf(o, "custom", "nuts_allergy_label", "single_line_text_field", "Kabuklu yemiş"),
                mf(o, "custom", "nuts_allergy_image", "file_reference", "gid://shopify/MediaImage/41891944137004"),
                mf(o, "shopify", "allergen-information", "list.metaobject_reference", [MO(127160811820)])]
    upd = {}
    cat = u.get("category") or (e and e.get("cat") and f"gid://shopify/TaxonomyCategory/{e['cat']}")
    if cat: upd["category"] = cat
    if u.get("vendor"): upd["vendor"] = VENDOR
    if upd: prod.append({"id": o, **upd})

S = pathlib.Path(sys.argv[1])
for f in S.glob("bos_*.json"): f.unlink()
# rich_text değerleri büyük: partileri boyuta göre böl
batch, size, n = [], 0, 0
for x in out:
    s = len(json.dumps(x, ensure_ascii=True))
    if batch and (len(batch) == 25 or size + s > 45000):
        json.dump({"m": batch}, open(S / f"bos_{n}.json", "w")); n += 1; batch, size = [], 0
    batch.append(x); size += s
json.dump({"m": batch}, open(S / f"bos_{n}.json", "w")); n += 1
json.dump(prod, open(S / "bos_prod.json", "w"), ensure_ascii=True)
print("metafield", len(out), "parti", n, "productUpdate", len(prod))
