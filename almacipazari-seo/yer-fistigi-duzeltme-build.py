# Aktif "Yer Fıstığı Kavrulmuş XL" (9327276130604) düzeltmesi, 2026-11-30.
# Organik, laboratuvar analizi, sağlık ve satış ifadeleri kaldırılır. Eski hâli: yedek-mukerrer-2-2026-11-30.json
import json, pathlib, sys
d = pathlib.Path(__file__).parent
S = {p["handle"]: p for p in json.load(open(d / "yedek-mukerrer-2-2026-11-30.json", encoding="utf-8"))["data"]["a"]["nodes"]}
p = S["yer-fistigi-kavrulmus-tuzsuz-xl"]
mf = {m["key"]: m["value"] for m in p["metafields"]["nodes"]}
NL = "\\n"
prod, use = mf["production"], mf["usage"]
a = f"• Laboratuvar analizlerinden geçirilir{NL}{NL}• Saflık ve kalite testlerine tabi tutulur{NL}{NL}• Nem ve tazelik kontrolünden geçer"
assert a in prod
prod = prod.replace(a, f"• Ayıklanır ve kalibre edilir{NL}{NL}• Nem ve tazelik kontrolünden geçer")
for x, y in [("Gün içinde enerji veren pratik bir ara öğün", "Gün içinde pratik bir ara öğün"),
             ("birçok tarifte kullanılabilen besleyici bir yemiştir.", "birçok tarifte kullanılabilen bir yemiştir."),
             (", enerji topları veya sağlıklı atıştırmalık karışımlarında", ", enerji topları veya atıştırmalık karışımlarında")]:
    assert x in use, x
    use = use.replace(x, y)
for w in ("organik", "Laboratuvar", "sağlıklı", "enerji veren", "besleyici"):
    assert w not in prod + use, w
html = ('<p>Yer Fıstığı Kavrulmuş XL, <strong>iri taneli, kabuklu</strong> yer fıstığının kavrulmuş hâlidir. Tuzlu ve tuzsuz seçenekleri vardır.</p>'
        '<p>Katkı maddesi kullanmıyoruz. Çerez olarak yenir; tatlı ve kurabiyelerde de kullanılır.</p>'
        '<p>Pilav için <a href="/products/pilavlik-yer-fistigi">Pilavlık Yer Fıstığı</a>. Diğer kuruyemişler için <a href="/collections/kuruyemisler">Kuruyemişler</a>.</p>')
meta = "İri taneli, kabuklu yer fıstığı, kavrulmuş. Tuzlu ve tuzsuz seçenekleri var. Çerez olarak yenir, tatlı ve kurabiyelerde de kullanılır."
assert 100 <= len(meta) <= 160
out = {"h": html, "d": meta, "m": [
    {"ownerId": p["id"], "namespace": "custom", "key": "production", "type": "rich_text_field", "value": prod},
    {"ownerId": p["id"], "namespace": "custom", "key": "usage", "type": "rich_text_field", "value": use}]}
pathlib.Path(sys.argv[1]).write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print(p["id"], len(meta))
