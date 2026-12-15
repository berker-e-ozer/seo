# 4 örnek ürün metni (2026-12-01). Onaydan sonra kalan ürünler aynı kurallarla yazılacak.
# Kurallar: ilk paragraf doğrudan cevap; H3 soru biçiminde; kapanış tekrarı yok; her bilgi satıcı verisi ya da kaynaklı;
# peynirde köy/doğal/geleneksel/çiftlik yok (Peynir Tebliği 2026/24 md.17(1)(e)).
import importlib.util, pathlib, re
d = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("o", d / "derin-metin-ortak.py")
o = importlib.util.module_from_spec(spec); spec.loader.exec_module(o)

PEYNIR_YASAK = ("köy", "doğal", "geleneksel", "çiftlik")

T, KAYNAK = {}, {}

T["chia-tohumu"] = o.urun("Chia Tohumu", [
 "Chia tohumu kuru da yenir ama çoğunlukla süt, yoğurt ya da suda bekletilerek hazırlanır. Tohum sıvıyı çeker, çevresinde jel gibi bir tabaka oluşur ve karışım koyulaşır. Chia, yerli olduğu bölge Meksika'dan Guatemala'ya uzanan Salvia hispanica bitkisinin tohumudur.",
 "### Chia tohumu kaç saat bekletilir?",
 "Puding kıvamı için en az 2 saat bekletin. Akşamdan hazırlayıp buzdolabında sabaha bırakmak en kolayıdır. Bekletmeye başladıktan kısa süre sonra bir kez daha karıştırırsanız tohumlar dipte topaklanmaz.",
 "### 1 su bardağı süte kaç kaşık chia konur?",
 "Yaklaşık 250 ml süte ya da yoğurda 3 yemek kaşığı chia koyu bir puding verir. Daha akışkan, içilebilir bir kıvam isterseniz 2 yemek kaşığı yeterlidir.",
], [
 "Chia'nın belirgin bir tadı yoktur, içine katıldığı süt, meyve ya da yoğurdun tadını alır. Bu yüzden kahvaltıda, hamur işinde ve salatada kullanılabilir.",
 "### Chia puding nasıl yapılır?",
 "3 yemek kaşığı chia ile 1 su bardağı sütü karıştırın, isterseniz biraz bal ya da meyve püresi ekleyin. Bir gece buzdolabında bekletin, sabah üzerine taze meyve ya da granola koyup servis edin.",
 "### Chia yumurta yerine kullanılır mı?",
 "Kullanılır. 1 yemek kaşığı chia ile 3 yemek kaşığı suyu karıştırıp jelleşene kadar bekletin. Bu karışım kek, kurabiye ve köfte tariflerinde bir yumurtanın yerini tutar.",
 "### Chia kuru olarak nereye eklenir?",
 "Yoğurdun, salatanın ya da smoothie'nin üzerine serpilir. Ekmek ve kraker hamuruna da katılır; fırında hafif çıtır bir doku verir.",
])
KAYNAK["chia-tohumu"] = [
 "Köken: Kew Plants of the World Online, Salvia hispanica L. (yerli alan Meksika-Guatemala) https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:456385-1",
 "Oran ve süre (3 yk / 250 ml; en az 2 saat): frei-style.com how-to-use-chia-seeds; easyrealfood.com chia-pudding-for-one",
 "Chia yumurtası 1 yk chia + 3 yk su: rajdryfruit.com chia-seeds-how-to-eat; frei-style.com",
 "Satıcı verisi: yok (paket bilgisi açıklamada)",
]

T["kusburnu"] = o.urun("Kuşburnu", [
 "Kuşburnu, yabani gülün kurutulmuş kırmızı meyvesidir. Çay için meyveler hafifçe kırılır, suda kaynatılır ya da kaynar suda demlenir ve mutlaka ince bir süzgeçten geçirilir.",
 "### Kuşburnu çayı kaç dakika kaynatılır?",
 "Bir su bardağı suya 1 yemek kaşığı kırılmış kuşburnu koyun ve kısık ateşte 10 dakika kaynatın. Daha hafif bir çay istiyorsanız kaynatmak yerine üzerine kaynar su döküp 5 ila 10 dakika demleyebilirsiniz.",
 "### Kuşburnu çayı neden süzülür?",
 "Meyvenin içinde küçük çekirdekler ve ince tüyler bulunur. Meyve kırılınca bu tüyler suya geçer ve süzülmeden içilirse boğazı kaşındırır. Tülbent ya da çok ince gözlü bir süzgeç kullanın.",
], [
 "Kuşburnu en çok çay olarak içilir. Demlenince turuncu-kırmızı renkli, mayhoş bir çay olur; sıcak da soğuk da içilebilir.",
 "### Soğuk kuşburnu çayı nasıl yapılır?",
 "Demleyip süzdüğünüz çayı oda sıcaklığında soğutun, sonra buzdolabına koyun. Buz ve birkaç ince elma dilimiyle servis edebilirsiniz.",
 "### Kuru kuşburnundan marmelat yapılır mı?",
 "Yapılır. Kuşburnu bir gece suda bekletilip yumuşatılır, sonra haşlanır. Haşlanan meyve tel süzgeçten bastırılarak geçirilir, çekirdek ve tüyler süzgeçte kalır. Elde edilen püre şekerle kaynatılıp koyulaştırılır.",
 "### Kuşburnu başka çaylarla karıştırılır mı?",
 "Hibiskus, elma kurusu ya da bir parça tarçın kabuğuyla birlikte demlenebilir. Hibiskusla demlendiğinde renk koyulaşır, ekşilik artar.",
])
KAYNAK["kusburnu"] = [
 "Satıcı verisi (onaylı eski metin): 1 yk kuşburnu, 1 bardak su, 10 dk kaynatma; soğuk içim",
 "Demleme 5-10 dk: yemektekeyifvar.com kusburnu-cayi-nasil-yapilir",
 "Tüy ve süzme: tokatyapragi.com kusburnu-cayi-nasil-yapilir; karaca.com blog kusburnu-cayi-tarifi; yagmurundogasi.com kusburnu-nasil-demlenir",
 "Marmelatta çekirdek ve tüyü süzgeçle ayırma: sifakoyu.com taze-kusburnu-nasil-temizlenir",
]

T["biber-salca-aci-kavanoz"] = o.urun("Biber Salça Acı (Cam Kavanoz)", [
 "Acı biber salçası, yaz aylarında toplanan acı kırmızı biberlerden yapılır. Biberler ayıklanıp çekilir ve biber ezmesi **buharda yoğunlaştırılır**. Çok az tuz kullanılır. Bu ürün aynı salçanın yaklaşık 1,1 kg'lık cam kavanoza doldurulmuş hâlidir.",
 "### Acı biber salçası ne kadar acıdır?",
 "Acı kırmızı biberden yapıldığı için yemeğe belirgin bir acılık verir. Bir tencere yemeğe bir yemek kaşığıyla başlayıp tadına bakarak artırmanız en kolayıdır. Daha yüksek acılık için Biber Salça Psikopat Acı ürünümüze bakabilirsiniz.",
 "### Cam kavanozdaki salça ile plastik kutudaki arasında fark var mı?",
 "İçerik aynıdır, yalnızca ambalaj farklıdır. Cam koku ve renk almaz; salça bitince kavanoz yıkanıp yeniden kullanılabilir.",
], [
 "Acı biber salçası yemeğe hem kırmızı renk hem acılık verir. Az tuzlu olduğu için yemeğin tuzunu salçaya göre değil, kendi damak tadınıza göre ayarlarsınız.",
 "### Acı biber salçası hangi yemeklere konur?",
 "Kuru fasulye, nohut ve etli sebze yemekleri gibi tencere yemeklerine, köfte ve lahmacun harcına, ezme ve acılı soslara eklenir.",
 "### Kahvaltıda acı biber salçası nasıl kullanılır?",
 "Zeytinyağı ve kırık cevizle karıştırılıp ekmeğe sürülür. Menemene ya da yumurtaya bir tatlı kaşığı eklemek de yaygındır.",
 "### Açılan salça nasıl saklanır?",
 "Çok az tuzlu olduğu için kavanozu açtıktan sonra buzdolabında saklayın. Salçayı kuru ve metal olmayan bir kaşıkla alın. Her kullanımdan sonra yüzeye biraz zeytinyağı gezdirirseniz hava ile teması kesilir.",
])
KAYNAK["biber-salca-aci-kavanoz"] = [
 "Satıcı verisi: yaz biberi, çok az tuz, ~1,1 kg cam kavanoz, içerik plastik kutuyla aynı, buzdolabı, kuru ve metal olmayan kaşık, zeytinyağı",
 "Tanım bağlamı (metinde kullanılmadı): TGK Salça ve Benzeri Ürünler Tebliği 2020/19, md.4(1)(b), biber salçası acı veya tatlı biberden, briks en az %18 (RG 13.08.2020)",
 "Kullanıcı kararı 2026-12-01: tüm salçalar buharda yoğunlaştırılır (benmari ifadesi kaldırıldı)",
 "Psikopat acı ayrı aktif ürün: biber-salca-psikopat-aci",
]

T["eski-kasar-peyniri-2-yillik"] = o.urun("Eski Kaşar Peyniri (2 Yıllık)", [
 "Bu eski kaşar inek sütünden yapılır ve **2 yıl** olgunlaştırılır. Türk Gıda Kodeksi Peynir Tebliği'ne göre kaşar peynirine \"eski\" denebilmesi için en az 120 gün olgunlaşması gerekir. Bu peynir o sürenin yaklaşık altı katı bekletilmiştir.",
 "### Kaşar peyniri nasıl yapılır?",
 "Süt mayalanır ve pıhtılaşınca teleme elde edilir. Teleme en az 72 °C'lik sıcak suda yoğrularak haşlanır ve şekil verilir. Kaşarı diğer peynirlerden ayıran bu haşlama aşamasıdır. Sonra peynir olgunlaşmaya bırakılır.",
 "### 2 yıl olgunlaşan kaşarın tadı nasıl olur?",
 "Olgunlaşma uzadıkça peynir su kaybeder, dokusu sertleşir ve tadı keskinleşir. Kars eski kaşarımız en az 6 ay bekletilir; 2 yıllık kaşarın tadı ondan daha yoğundur.",
], [
 "2 yıllık eski kaşarın tadı yoğun olduğu için az miktarı yeterlidir. Sert dokusu ince dilimlemeye ve rendelemeye uygundur.",
 "### Eski kaşar kahvaltıda nasıl sunulur?",
 "Keskin bir bıçakla ince dilimlenir. Ceviz, bal ya da reçelle aynı tabakta sunulabilir.",
 "### Eski kaşar hangi yemeklerde kullanılır?",
 "Rendelenip makarnanın, fırında patatesin ya da mücverin içine katılır. Börek içinde de az miktarı yemeğe belirgin bir kaşar tadı verir.",
 "### Eski kaşar nasıl saklanır?",
 "Buzdolabında, hava almayacak şekilde streç filme sararak ya da kapaklı bir kapta saklayın. Servis etmeden yarım saat önce dolaptan çıkarırsanız aroması daha belirgin olur.",
])
KAYNAK["eski-kasar-peyniri-2-yillik"] = [
 "Satıcı verisi: inek sütü, 2 yıl bekletme, Kars eski kaşardan daha uzun beklediği için tadı daha yoğun",
 "Kars eski kaşar en az 6 ay: aktif ürün kars-eski-kasar-peynir metni (custom.production)",
 "\"Eski\" ibaresi en az 120 gün: TGK Peynir Tebliği 2026/24, md.17(1)(m), RG 10.11.2026 sayı 33426 https://www.resmigazete.gov.tr/eskiler/2026/11/20261110-7.htm (eski 2015/6 md.14(1)(j) ile aynı kural)",
 "Kaşar tanımı ve haşlama en az 72 °C: aynı tebliğ md.4(1)(g) ve (ğ)",
 "Yasak nitelemeler (köy/geleneksel/doğal/çiftlik peyniri): aynı tebliğ md.17(1)(e); metinde yok",
]

# --- Kontroller ---
sorun = []
for h, u in T.items():
    tum = u["_p"] + u["_u"]
    duz = " ".join(tum)
    if re.search(r"[—–]", duz): sorun.append((h, "tire"))
    if any(w in duz.lower() for w in PEYNIR_YASAK) and ("peynir" in h or "kasar" in h): sorun.append((h, "peynir yasak kelime"))
    h3 = [x for x in tum if x.startswith("### ")]
    if not all(x.rstrip().endswith("?") for x in h3): sorun.append((h, "H3 soru değil"))
    son = u["_u"][-1]
    if son.startswith("#"): sorun.append((h, "son satır başlık"))
    if u["uyari"]: sorun.append((h, u["uyari"]))
print("SORUN:", sorun or "yok")

# Ürünler arası benzerlik (kelime 4-gram Jaccard)
def ng(t, n=4):
    w = re.sub(r"[^\wçğıöşü ]", " ", t.lower()).split()
    return {tuple(w[i:i+n]) for i in range(len(w)-n+1)}
ks = list(T)
for i in range(len(ks)):
    for j in range(i+1, len(ks)):
        a, b = ng(" ".join(T[ks[i]]["_p"]+T[ks[i]]["_u"])), ng(" ".join(T[ks[j]]["_p"]+T[ks[j]]["_u"]))
        print(f"benzerlik {ks[i]} ~ {ks[j]}: {len(a&b)/len(a|b):.2f}")

# Onay dosyası
md = ["# Örnek ürün metinleri (4 ürün), 2026-12-01", "",
      "Durum: onay bekliyor. Shopify'a yüklenmedi.", ""]
for h, u in T.items():
    md += [f"## {u['ad']} (`{h}`)", f"Nasıl Hazırlanır: {u['pw']} kelime · Nerede Kullanılır: {u['uw']} kelime", ""]
    for x in u["_p"] + [""] + u["_u"]:
        md.append(("#" + x) if x.startswith("#") else x)
        md.append("")
    md += ["**Kaynaklar** (sayfada görünmez):", ""] + [f"- {k}" for k in KAYNAK[h]] + ["", "---", ""]
(d / "ornek-metinler-2026-12-01.md").write_text("\n".join(md), encoding="utf-8")
print({h: (u["pw"], u["uw"]) for h, u in T.items()})
