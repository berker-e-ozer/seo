# Antep Usulü Nar Ekşili Soğanlı Lahmacun (9321745318188) metinleri, 2026-11-30 (2. sürüm).
# Yapı aktif "Antep Usulü Lahmacun" ürünündeki Nasıl Üretilir / Nerede Kullanılır bölümlerinden alındı.
# Oradan alınan bilgiler: zırhla çekilmiş kuzu eti, yöresel baharatlar, ince açılan hamur, taş fırında yüksek ısı, VIP kargo.
# Bu ürüne özgü: soğan ve nar ekşisi (kullanıcı), kuzu kıyması (kullanıcı). Laboratuvar iddiası yazılmaz (kural).
# Sarımsak ve kapya biber yazılmadı: soğanlı harçta olup olmadığı bilinmiyor.
import json, pathlib, importlib.util, sys
d = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("m", d / "meta-alan-metinleri-build.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

AD = "Nar Ekşili Soğanlı Lahmacun"
prod = [
 f"## {AD} Nasıl Hazırlanır?",
 "Nar ekşili soğanlı lahmacun, **zırhla çekilmiş kuzu eti, soğan ve nar ekşisiyle** hazırlanan harcıyla klasik Antep lahmacunundan ayrılır. Nar ekşisi harca hafif ekşi bir tat, soğan ise tatlımsı bir yumuşaklık verir.",
 "### İç Harç ve Hamur Hazırlığı",
 "• Kuzu eti **zırhla çekilir**, soğan ince doğranır\n\n• Kıyma, soğan, **nar ekşisi** ve yöresel baharatlarla harmanlanır\n\n• Hamur **ince ve esnek** açılır\n\n• Harç hamurun üzerine **eşit şekilde** yayılır",
 "### Taş Fırında Pişirme",
 "• Lahmacunlar **taş fırında yüksek ısıda** pişirilir\n\n• Hamurun **ince ve çıtır** dokusu korunur",
 "### Paketleme ve Gönderim",
 "• Taze pişirilen lahmacunlar **soğuduktan sonra** paketlenir\n\n• **15 adetlik** paketlerde, acılı ya da acısız gönderilir\n\n• Dondurulmuş gönderim yapılmaz; siparişler **VIP kargo** ile yola çıkar",
]
use = [
 f"## {AD} Nerede Kullanılır?",
 "Kuzu kıyması, soğan ve nar ekşisinin dengesiyle hazırlanan **nar ekşili soğanlı lahmacun**, Antep lahmacununu ekşili seven sofralar için iyi bir seçenektir.",
 "### Isıtma",
 "Lahmacunlar fırında ya da tavada birkaç dakika **ısıtılarak** sıcak servis edilir.",
 "### Öğle ve Akşam Yemeklerinde",
 "Genellikle **ana yemek** olarak sıcak servis edilir.",
 "### Aile Sofralarında ve Misafir İkramında",
 "Hafta sonu yemeklerinde, kalabalık sofralarda ve davetlerde **paylaşılan bir fırın lezzeti** olarak sunulur.",
 "### Geleneksel Servisle",
 "Maydanoz, limon ve közlenmiş patlıcanla, **klasik Antep sunumuyla** servis edilir.",
]
html_intro = ("<p>Nar ekşili soğanlı lahmacun, <strong>zırhla çekilmiş kuzu kıyması, soğan ve nar ekşisiyle</strong> hazırlanan "
              "harcıyla taş fırında pişirilen Antep usulü bir lahmacundur. Acılı ve acısız seçenekleri vardır.</p>")
for x in prod + use:
    for w in ("laboratuvar", "sağlık", "şifa", "hemen", "!"):
        assert w not in x.lower(), (w, x)
out = {"intro": html_intro, "m": [
    {"ownerId": "gid://shopify/Product/9321745318188", "namespace": "custom", "key": "production", "type": "rich_text_field", "value": m.rt(prod)},
    {"ownerId": "gid://shopify/Product/9321745318188", "namespace": "custom", "key": "usage", "type": "rich_text_field", "value": m.rt(use)}]}
pathlib.Path(sys.argv[1]).write_text(json.dumps(out, ensure_ascii=True), encoding="utf-8")
print("ok")
