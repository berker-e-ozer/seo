# TürKomp besin tablosu örneği, 4 ürün (2026-12-08). Shopify'a yazmaz.
# Kaynak: TürKomp Ulusal Gıda Kompozisyon Veri Tabanı, 100 g yenilebilir kısım, "Ort." sütunu.
#   https://turkomp.tarimorman.gov.tr/food-corek-otu-444                    (12.02.0003)
#   https://turkomp.tarimorman.gov.tr/food-bulgur-pilavlik-gaziantep-460    (12.02.0058)
#   https://turkomp.tarimorman.gov.tr/food-uzum-siyah-cekirdekli-kuru-327   (09.02.0044)
#   https://turkomp.tarimorman.gov.tr/food-uzum-yuvarlak-cekirdeksiz-sultaniye-kuru-326 (09.02.0045)
# TürKomp'ta karbonhidrat lif hariçtir. Doymuş yağ ve şeker çoğu kayıtta yok; olmayan satır yazılmaz.
# % günlük değer yazılmaz (eski tablolar ABD 2000 kcal GD kullanıyordu).
# Çıktı: besin-turkomp-ornek-gonder-2026-12-08.json (metafieldsSet girdisi + silinecekler).
import json, sys, pathlib
sys.stdout.reconfigure(encoding='utf-8')
d = pathlib.Path(__file__).parent

NOT = ("Değerler 100 g içindir ve TürKomp (Ulusal Gıda Kompozisyon Veri Tabanı) ortalamalarından alınmıştır; "
       "ürünün kendi analizi değildir. Karbonhidrata lif dahil değildir.")

def rich(rows, kayit):
    kids = []
    for i, (k, v) in enumerate(rows):
        kids.append({"type": "text", "value": k, "bold": True})
        kids.append({"type": "text", "value": f", {v}" + ("\n\n" if i < len(rows) - 1 else "")})
    return json.dumps({"type": "root", "children": [
        {"type": "paragraph", "children": kids},
        {"type": "paragraph", "children": [{"type": "text", "value": f"{NOT} TürKomp kaydı: {kayit}.", "italic": True}]}]},
        ensure_ascii=False)

# (etiket, değer) Gıda Etiketleme Yönetmeliği besin bildirimi sırasına yakın: enerji, yağ, karbonhidrat, lif, protein, tuz, mineraller, vitaminler.
TK = {
 "corekotu": ("Çörek otu, 12.02.0003", [
   ("Enerji", "387 kcal / 1617 kJ"), ("Yağ", "20,2 g"), ("Karbonhidrat", "10,2 g"), ("Lif", "37,1 g"),
   ("Protein", "22,5 g")]),
 "bulgur-cig": ("Bulgur, pilavlık, Gaziantep, 12.02.0058", [
   ("Enerji", "357 kcal / 1495 kJ"), ("Yağ", "4,0 g"), ("Karbonhidrat", "65,0 g"), ("Lif", "6,8 g"),
   ("Protein", "12,1 g"), ("Tuz", "0,01 g"), ("Potasyum", "273 mg"), ("Fosfor", "182 mg"), ("Magnezyum", "59 mg"),
   ("Kalsiyum", "19 mg"), ("Demir", "1,0 mg"), ("Çinko", "1,1 mg"), ("B1 vitamini (tiamin)", "0,25 mg"),
   ("B3 vitamini (niasin)", "6,2 mg")]),
 # Besni sarı için TürKomp'ta kayıt yok; kullanıcı 2026-12-08'de A'yı (çekirdekli kuru) seçti.
 "uzum-besni-sari": ("Üzüm, siyah, çekirdekli, kuru, 09.02.0044", [
   ("Enerji", "312 kcal / 1305 kJ"), ("Yağ", "0,2 g"), ("Karbonhidrat", "71,5 g"), ("Şekerler (glukoz ve fruktoz)", "32,6 g"),
   ("Lif", "7,2 g"), ("Protein", "2,4 g"), ("Tuz", "0,06 g"), ("Potasyum", "969 mg"), ("Kalsiyum", "104 mg"),
   ("Fosfor", "70 mg"), ("Magnezyum", "45 mg"), ("Demir", "5,1 mg")]),
}
ID = {"corekotu": 9327278850348, "uzum-besni-sari": 9327278096684, "bulgur-cig": 9321742795052, "sinameki": 9327281832236}

out = {"set": [], "sil": []}
for key, (kayit, rows) in TK.items():
    h = key.split(":")[0]
    out["set"].append({"_secenek": key, "ownerId": f"gid://shopify/Product/{ID[h]}", "namespace": "custom",
                       "key": "nutritional_info", "type": "rich_text_field", "value": rich(rows, kayit)})
# Sinameki: TürKomp ve USDA'da kayıt yok -> tablo kaldırılır. nutritions (gizli tablo) da tutarsız; dört üründe silinmesi önerilir.
out["sil"] = [{"ownerId": f"gid://shopify/Product/{ID['sinameki']}", "namespace": "custom", "key": "nutritional_info"}] + \
             [{"ownerId": f"gid://shopify/Product/{n}", "namespace": "custom", "key": "nutritions"} for n in ID.values()]
(d / "besin-turkomp-ornek-gonder-2026-12-08.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for key, (kayit, rows) in TK.items():
    print(key, "|", kayit, "|", "; ".join(f"{k} {v}" for k, v in rows))
