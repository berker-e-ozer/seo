# Boş "Nasıl üretilir / Nerede kullanılır" metinleri - 53 ürün (2026-11-27)
# Kurallar: sağlık ve organik iddiası yok. Analiz iddiası yalnızca analiz raporu olan kategorilerde var (pul biber, Antep fıstığı).
# Anlaşmalı baklavacının adı geçmez. Besin değerleri genel kaynaklara dayanır ve "ortalama değerlerdir" notu taşır.
import json, re, pathlib, importlib.util
spec = importlib.util.spec_from_file_location("m", pathlib.Path(__file__).parent / "meta-alan-metinleri-build.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rt, besin = m.rt, m.besin
P = lambda n: f"gid://shopify/Product/{n}"
MO = lambda n: f"gid://shopify/Metaobject/{n}"
NOPRES, NOFLAV, NOCOL, VEGAN, VEGE, NOSUG = (MO(115249447212), MO(106939416876), MO(106939351340),
                                             MO(106939285804), MO(106939253036), MO(106939318572))
DOGAL = ("Doğal", "gid://shopify/MediaImage/41878537503020")
ANALIZLI = ("Analizli", "gid://shopify/MediaImage/41878527476012")
NUTS = ("Kabuklu yemiş", "gid://shopify/MediaImage/41891944137004")
TARIF = "/blogs/antep-yemekleri-tarifleri"

U = {}  # handle -> dict(id, production, usage, extra metafields, vendor, category)

def add(h, pid, production, usage, **kw):
    U[h] = dict(id=P(pid), production=rt(production), usage=rt(usage), **kw)

# ---------------- PUL BİBER (paketli, yeniden yazım) ----------------
PB_URETIM = ("Biberi **Gaziantep yöresinden** alıyor, pul biberi kendimiz yapıyoruz. Kurutulan biberler saplarından ve "
             "yabancı maddelerden ayıklanır, ardından {cekim} çekilir.")
PB_HARMAN = "Çekilen biber **erken hasat zeytinyağı ve çok az tuzla** harmanlanır. İçinde başka bir katkı bulunmaz."
PB_ANALIZ = "Biberlerimiz için **aflatoksin analizi** yaptırıyoruz. Pul biber, aromasını koruyacak şekilde paketlenir."

def pulbiber(h, pid, ad, cekim, ozellik, kullanim, son):
    add(h, pid,
        [f"## {ad} Nasıl Üretilir?", PB_URETIM.format(cekim=cekim) + " " + ozellik,
         "## Zeytinyağı ve Tuzla Harmanlama", PB_HARMAN,
         "## Analiz ve Paketleme", PB_ANALIZ],
        [f"## {ad} Nerede Kullanılır?"] + kullanim + [son])

pulbiber("pul-biber-aci-ev-tipi", 9327272132908, "Pul Biber Acı Ev Tipi", "**ince**",
         "İnce çekim, biberin yemeğe ve yağa kolay karışmasını sağlar.",
         ["### Geleneksel Tariflerde", "Lahmacun, çiğ köfte ve kıymalı yemeklerde temel baharattır.",
          "### Çorba ve Soslarda", "Mercimek çorbasının üstüne tereyağında kızdırılarak dökülür; yoğurtlu mezelere renk verir.",
          "### Izgara ve Fırında", "Et marinasyonunda ve fırın sebzelerde acılık ve renk katar."],
         "**Acı ev tipi pul biber**, ince çekimi sayesinde yemeğin içinde eşit dağılan bir acılık verir.")
pulbiber("pul-biber-tatli-ev-tipi", 9327272395052, "Pul Biber Tatlı Ev Tipi", "**ince**",
         "Tatlı biberden yapıldığı için acı vermez.",
         ["### Salata ve Mezelerde", "Çoban salatası, ezme ve yoğurtlu mezelere renk ve biber tadı verir.",
          "### Köfte ve Yemeklerde", "Köfte harcına, kıymalı yemeklere ve sebze yemeklerine eklenir.",
          "### Kahvaltıda", "Yumurtanın, peynirin ve zeytinyağlı tabakların üstüne serpilir."],
         "**Tatlı ev tipi pul biber**, acı yemeyenlerin de olduğu sofralar için uygundur.")
pulbiber("ipek-pul-biber-aci", 9327272231212, "İpek Pul Biber Acı", "**iri**",
         "İri çekim, tanelerin yemeğin üstünde görünür kalmasını sağlar.",
         ["### Süslemede", "Salatanın, dürümün ve pidenin üstüne serpilerek hem renk hem acılık katar.",
          "### Izgarada", "Kebap ve ızgara etlerin üstüne servis sırasında eklenir.",
          "### Kahvaltıda", "Yumurta ve peynir tabaklarını süslemek için kullanılır."],
         "**İpek pul biber**, iri taneleri sayesinde daha çok süsleme amacıyla tercih edilir.")
pulbiber("psikopat-pul-biber-cok-aci", 9327272329516, "Psikopat Pul Biber", "**ince**",
         "Acılığı tamamen kullandığımız **biberin cinsinden** gelir.",
         ["### Acıyı Sevenler İçin", "Çiğ köfte, lahmacun ve acılı ezmede bir tutam yeterlidir.",
          "### Çorba ve Soslarda", "Çorbaya ve et soslarına az miktarda eklenerek acılık ayarlanır.",
          "### Dikkat", "Ev tipi acı pul biberden belirgin şekilde daha acıdır; az miktarla başlamanızı öneririz."],
         "**Psikopat pul biber**, serimizin en acı pul biberidir.")
pulbiber("toz-biber-aci", 9327272493356, "Toz Biber Acı", "**toz hâlinde**",
         "Toz çekim, tane bırakmadan yemeğe karışır.",
         ["### Soslarda", "Et sosları, salçalı yemekler ve köfte harcında renk ve acılık verir.",
          "### Çorbalarda", "Mercimek ve ezogelin çorbasına eklenir.",
          "### Kızdırma Yağında", "Tereyağında kızdırılıp mantının ve çorbanın üstüne dökülür."],
         "**Acı toz biber**, tane istemeyen tarifler için pul biberin yerini tutar.")
pulbiber("toz-biber-tatli", 9327272689964, "Toz Biber Tatlı", "**toz hâlinde**",
         "Tatlı biberden yapıldığı için acı vermez.",
         ["### Renk Vermek İçin", "Yemeklere acı katmadan kırmızı renk verir.",
          "### Soslarda", "Mantı ve köfte sosunda, salçalı yemeklerde kullanılır.",
          "### Fırın Yemeklerinde", "Tavuk ve patatesin üstüne serpilerek fırınlanır."],
         "**Tatlı toz biber**, çocukların da yiyeceği yemekler için uygundur.")
pulbiber("isot-biber-orta-aci", 9327272591660, "İsot Biber", "**pul olarak**",
         "İsotu kendimiz yapıyoruz; Urfa isotu kadar koyulaştırmıyoruz, bu yüzden rengi **mor** kalır.",
         ["### Çiğ Köfte ve Ezmede", "Çiğ köftenin ve acılı ezmenin temel baharatıdır.",
          "### Kebapta", "Kebap ve ızgara etlerin üstüne serpilir.",
          "### Mezelerde", "Yoğurtlu mezelere ve zeytinyağlılara renk katar."],
         "**İsot**, orta acılığıyla pul biberden farklı, kendine özgü bir tat verir.")

# ---------------- PUL BİBER (cam 100 g) ----------------
def cam(h, pid, ad, paket_h, paket_ad, kullanim):
    add(h, pid,
        [f"## {ad} Nasıl Üretilir?",
         f"Bu ürün, [{paket_ad}] ile **aynı biberden, aynı tarifle** hazırlanır: Gaziantep yöresinin biberi, erken hasat zeytinyağı ve çok az tuz.",
         "## Cam Baharatlıkta 100 g", "Pul biber **100 g cam baharatlıklara** doldurulur. Cam kapak, biberin kokusunu ve rengini korur.",
         "## Analiz", "Biberlerimiz için **aflatoksin analizi** yaptırıyoruz."],
        [f"## {ad} Nerede Kullanılır?", kullanim,
         "### Sofrada", "Cam baharatlık, pul biberi tezgâhta ve sofrada kullanmayı kolaylaştırır.",
         f"Daha büyük paketler için **{paket_ad}** sayfasına bakabilirsiniz."])
    U[h]["production"] = U[h]["production"].replace(f"[{paket_ad}]", paket_ad)

cam("pul-biber-aci-ev-tipi-cam-baharatlik-100gr", 10309549687084, "Acı Pul Biber Ev Tipi (Cam)", "pul-biber-aci-ev-tipi", "Pul Biber Acı Ev Tipi",
    "Lahmacun, çiğ köfte, çorba ve kıymalı yemeklerde kullanılır.")
cam("pul-biber-tatli-ev-tipi-cam-baharatlik-100gr", 10309564006700, "Tatlı Pul Biber Ev Tipi (Cam)", "pul-biber-tatli-ev-tipi", "Pul Biber Tatlı Ev Tipi",
    "Salata, köfte ve kahvaltı tabaklarına acı katmadan renk verir.")
cam("pul-biber-psikopat-aci-cam-baharatlik-100gr", 10309564236076, "Psikopat Pul Biber (Cam)", "psikopat-pul-biber-cok-aci", "Psikopat Pul Biber",
    "Çok acıdır; çiğ köfte ve ezmede bir tutam yeterlidir.")
cam("pul-biber-ipek-aci-cam-baharatlik-100gr", 10309564530988, "İpek Pul Biber Acı (Cam)", "ipek-pul-biber-aci", "İpek Pul Biber Acı",
    "İri taneleriyle salata, dürüm ve kebabın üstünü süslemek için kullanılır.")
cam("toz-biber-aci-cam-baharatlik-100gr", 10310102843692, "Acı Toz Biber (Cam)", "toz-biber-aci", "Toz Biber Acı",
    "Sos, çorba ve köfte harcında tane bırakmadan acılık verir.")
cam("toz-biber-tatli-cam-baharatlik-100gr", 10310102876460, "Tatlı Toz Biber (Cam)", "toz-biber-tatli", "Toz Biber Tatlı",
    "Mantı sosu ve salçalı yemeklerde acı katmadan renk verir.")

# ---------------- SETLER ----------------
add("aci-pul-biber-seti", 10296650137900,
    ["## Acı Pul Biber Seti Nasıl Hazırlanır?",
     "Sette **Acı Ev Tipi, İpek Acı ve Psikopat** pul biberimiz, 100'er gram cam baharatlıklarda bir arada sunulur.",
     "## Üretim", "Üç pul biber de Gaziantep yöresinin biberinden, **erken hasat zeytinyağı ve çok az tuzla** kendimiz hazırlıyoruz. Aflatoksin analizi yaptırıyoruz."],
    ["## Acı Pul Biber Seti Nerede Kullanılır?",
     "### Farkı Denemek İçin", "İnce çekimi, iri çekimi ve en acı çeşidi yan yana deneyerek size uygun olanı bulabilirsiniz.",
     "### Hediye Olarak", "Acıyı seven yakınlarınıza cam baharatlıklarda hazır bir set olarak verilebilir.",
     "**Acı pul biber seti**, üç farklı acılığı tek pakette sunar."],
    category="gid://shopify/TaxonomyCategory/fb-2-16")
add("pul-biberle-tanisma-seti-7li", 10296651120940,
    ["## Pul Biberle Tanışma Seti Nasıl Hazırlanır?",
     "Sette **yedi çeşit** pul ve toz biberimiz 100'er gram cam baharatlıklarda bulunur: tatlı ve acı ev tipi, ipek, psikopat, tatlı ve acı toz biber ve isot.",
     "## Üretim", "Hepsini Gaziantep yöresinin biberinden, **erken hasat zeytinyağı ve çok az tuzla** kendimiz hazırlıyoruz. Aflatoksin analizi yaptırıyoruz."],
    ["## Pul Biberle Tanışma Seti Nerede Kullanılır?",
     "### Çeşitleri Tanımak İçin", "Acısızdan çok acıya kadar tüm çeşitleri deneyip hangisini seveceğinizi görebilirsiniz.",
     "### Hediye Olarak", "Yemek yapmayı sevenler için cam baharatlıklarda hazır bir hediye setidir.",
     "Beğendiğiniz çeşidin büyük paketlerini **Pul Biberler** koleksiyonunda bulabilirsiniz."],
    category="gid://shopify/TaxonomyCategory/fb-2-16")
add("mangal-seti", 10301542826284,
    ["## Mangal Seti Nasıl Hazırlanır?",
     "Sette mangal ve ızgarada en çok kullanılan baharatlar bir arada bulunur: **100 g et baharatı, 100 g tavuk baharatı, 100 g acı pul biber, 25 g kekik ve 100 g karabiber**.",
     "## Baharatlar", "Et ve tavuk baharatları özel tarifimizle hazırlanır. Acı pul biberimizi erken hasat zeytinyağı ve çok az tuzla kendimiz yapıyoruz."],
    ["## Mangal Seti Nerede Kullanılır?",
     "### Et Mangalında", "Et baharatı ve karabiber, köfte ve şişlerin marinasyonunda kullanılır.",
     "### Tavuk Izgarada", "Tavuk baharatı ve kekik, kanat ve but marinasyonunda kullanılır.",
     "### Servis Sırasında", "Acı pul biber, pişen etlerin üstüne serpilir.",
     "**Mangal seti**, ızgara için gereken baharatları tek pakette toplar."],
    category="gid://shopify/TaxonomyCategory/fb-2-16")
add("5li-salca-seti-yeni-sezon", 15458960277804,
    ["## 5'li Salça Seti Nasıl Hazırlanır?",
     "Sette yeni sezon **2 kg acı biber salçası, 2 kg tatlı biber salçası ve 1 kg domates salçası** bulunur.",
     "## Salça Yapımı", "Biber ve domatesler yıkanır, ayıklanır ve ezilir. Ardından tuzla koyulaştırılarak salça kıvamına getirilir."],
    ["## 5'li Salça Seti Nerede Kullanılır?",
     "### Kışlık Erzak Olarak", "Bir sezon boyunca yetecek salçayı tek siparişte almak için uygundur.",
     "### Yemeklerde", "Biber salçası lahmacun, çiğ köfte ve kıymalı yemeklerde; domates salçası sulu yemeklerde ve çorbalarda kullanılır.",
     "**5'li salça seti**, ayrı ayrı almaya göre daha uygun fiyatlıdır."],
    category="gid://shopify/TaxonomyCategory/fb-2-4")

# ---------------- ANTEP FISTIĞI ----------------
def fistik(h, pid, ad, ozellik, kullanim):
    add(h, pid,
        [f"## {ad} Nasıl Hazırlanır?",
         "Antep fıstığı, **tam olgunlaştığında** hasat edilir. Dış kabuğu ayrılan fıstıklar kurutulur.",
         "## Ayıklama ve Kavurma", ozellik,
         "## Analiz", "Antep fıstıklarımız için **aflatoksin analizi** yaptırıyoruz. Fıstıklar tazeliğini koruyacak şekilde paketlenir."],
        [f"## {ad} Nerede Kullanılır?"] + kullanim)
fistik("antep-fistik-klasik", 9327273017644, "Antep Fıstık Klasik",
       "Kuruyan fıstıklar ayıklanır ve **kavrulur**. Klasik seri, günlük çerezlik için hazırlanan standart boy fıstıktır.",
       ["### Çerez Olarak", "Çay ve kahve yanında, misafir ikramlarında yenir.",
        "### Kuruyemiş Karışımlarında", "Fındık, badem ve leblebiyle karıştırılır.",
        "**Klasik Antep fıstığı**, günlük tüketim için uygun fiyatlı bir seçenektir."])
fistik("antep-fistik-super-secme", 9327273214252, "Antep Fıstık Süper Seçme",
       "Kuruyan fıstıklar **iriliğine göre seçilir** ve kavrulur. 100 gramında ortalama 95 adet fıstık bulunur.",
       ["### İkramlık Olarak", "İri taneleriyle misafir ve bayram ikramlarında tercih edilir.",
        "### Hediye Olarak", "Hediyelik karton kutuda gönderilebilir.",
        "**Süper seçme Antep fıstığı**, iri ve dolgun taneler isteyenler içindir."])
add("taze-antep-ben-fistik", 10079319785772,
    ["## Taze Antep Ben Fıstık Nasıl Hazırlanır?",
     "Taze ben fıstık, hasat mevsiminde dalından toplanır ve **kurutulmadan** gönderilir.",
     "## Hasat ve Gönderim", "Toplanan fıstıklar ayıklanır ve tazeliğini kaybetmeden kargoya verilir. Ürün yalnızca hasat döneminde satılır."],
    ["## Taze Antep Ben Fıstık Nerede Kullanılır?",
     "### Taze Olarak", "Kabuğu kırılarak taze hâliyle yenir; kuru fıstıktan daha yumuşak ve sulu bir tadı vardır.",
     "### Tatlılarda", "Ayıklanıp tatlıların ve dondurmanın üstünde kullanılabilir.",
     "### Saklama", "Taze fıstık çabuk bozulur; buzdolabında saklayıp birkaç gün içinde tüketmenizi öneririz."],
    healthy=DOGAL, nuts=True, dietary=[NOPRES, NOFLAV, NOCOL, VEGAN, VEGE])

# ---------------- KURU MEYVE ----------------
def kuru(h, pid, ad, hazir, kullanim, **kw):
    add(h, pid,
        [f"## {ad} Nasıl Hazırlanır?", hazir,
         "## Ayıklama ve Paketleme", "Kuruyan meyveler sap ve yabancı maddelerden ayıklanır, dolgun taneler seçilerek paketlenir.",
         "## Doğal İçerik", "Ürüne **koruyucu, şeker ya da katkı maddesi eklenmez**."],
        [f"## {ad} Nerede Kullanılır?"] + kullanim, **kw)
kuru("kayisi-kabuk-zerdali", 9327277572396, "Kayısı Kabuk Zerdali",
     "Zerdali, yabani bir kayısı türüdür. Meyveler olgunlaşınca toplanır, çekirdekleri çıkarılır ve **kabuk şeklinde doğranarak** güneşte kurutulur.",
     ["### Hoşaf ve Kompostoda", "Suda bekletilip kaynatılarak ekşimsi bir hoşaf yapılır.",
      "### Atıştırmalık Olarak", "Kuruyemişlerle birlikte ara öğünde yenir.",
      "**Kabuk zerdali**, ekşi-tatlı tadıyla kayısı kurusundan ayrılır."])
kuru("uzum-antep-karasi", 9327277965612, "Antep Karası Üzüm",
     "Antep karası, Gaziantep'te yetişen **koyu renkli, orta boy** bir üzüm çeşididir. Üzümler olgunlaşınca toplanır ve güneşte kurutulur.",
     ["### Çerez Olarak", "Ceviz, leblebi ve fıstıkla birlikte çerez tabağında sunulur.",
      "### Pilav ve Tatlılarda", "İç pilav, aşure ve kurabiye tariflerinde kullanılır.",
      "**Antep karası**, yöreye özgü siyah kuru üzümdür."])
kuru("uzum-cekirdeksiz-ozbek", 9327278129452, "Çekirdeksiz Siyah Üzüm XXXL",
     "Bu üzüm, **iri taneli ve çekirdeksiz** siyah üzüm çeşidinden elde edilir. Olgunlaşan salkımlar toplanır ve kurutulur.",
     ["### Atıştırmalık Olarak", "Çekirdeksiz olduğu için tek başına ya da kuruyemişle kolayca yenir.",
      "### Kahvaltı ve Tariflerde", "Yulaf, granola, kek ve kurabiyelerde kullanılır.",
      "**XXXL çekirdeksiz siyah üzüm**, iri ve etli taneleriyle öne çıkar."])
kuru("uzum-kilis-karasi-xl", 9327278326060, "Kilis Karası Üzüm XL",
     "Kilis karası, Kilis yöresine özgü **iri çekirdekli siyah** bir üzüm çeşididir. Üzümler olgunlaşınca toplanır ve güneşte kurutulur.",
     ["### Çerez Olarak", "Leblebi ve cevizle birlikte geleneksel çerez olarak yenir.",
      "### Hoşafta", "Suda kaynatılarak hoşaf yapılır.",
      "**Kilis karası**, çekirdekli yapısı ve yoğun tadıyla bilinen bir üzümdür."])
kuru("kirmizi-erik", 15463152353580, "Kırmızı Erik Kurusu",
     "Kırmızı erikler olgunlaşınca toplanır ve **güneşte kurutulur**. Kuruyan erikler ekşi-tatlı tadını korur.",
     ["### Atıştırmalık Olarak", "Ara öğünde tek başına ya da kuruyemişle yenir.",
      "### Hoşaf ve Yemeklerde", "Hoşafta ve etli yemeklere ekşilik katmak için kullanılır.",
      "**Kırmızı erik kurusu**, ekşimsi tadıyla siyah erik kurusundan ayrılır."],
     vendor=True, category="gid://shopify/TaxonomyCategory/fb-2-10-4", copy_from=9327276425516)

# ---------------- PEKMEZ ----------------
add("uzum-pekmezi-kati", 9321744695596,
    ["## Katı Üzüm Pekmezi Nasıl Üretilir?",
     "Üzüm pekmezi, üzüm suyunun (şıra) kaynatılarak koyulaştırılmasıyla yapılır. Pekmez, üzümün **doğal şekerini yakmadan** pişirilir.",
     "## Katı Kıvam", "Kaynatılan pekmez soğurken çırpılarak koyulaştırılır ve **kaşıkla alınan katı bir kıvama** gelir.",
     "## Doğal İçerik", "Pekmeze **şeker, koruyucu ya da renklendirici eklenmez**; tatlılığı üzümden gelir."],
    ["## Katı Üzüm Pekmezi Nerede Kullanılır?",
     "### Kahvaltıda", "Tahinle karıştırılarak ya da tek başına ekmeğe sürülerek yenir.",
     "### Tatlı Tariflerinde", "Kurabiye ve keklerde şeker yerine kullanılabilir.",
     "**Katı pekmez**, akmadığı için ekmeğe sürmeye ve taşımaya uygundur."])
add("uzum-pekmezi-sivi", 10251326456108,
    ["## Sıvı Üzüm Pekmezi Nasıl Üretilir?",
     "Sıvı pekmez, üzüm suyunun (şıra) **geleneksel yöntemle kaynatılıp koyulaştırılmasıyla** yapılır.",
     "## Akışkan Kıvam", "Pekmez, katı pekmezden daha az koyulaştırılır; bu yüzden **akışkan** kalır ve kolayca karışır.",
     "## Doğal İçerik", "Pekmeze **şeker, koruyucu ya da renklendirici eklenmez**. 630 g kavanozda gönderilir."],
    ["## Sıvı Üzüm Pekmezi Nerede Kullanılır?",
     "### Tahin-Pekmez", "Tahinle kolayca karışır; kahvaltının vazgeçilmezidir.",
     "### Yoğurt ve Sütle", "Yoğurdun ya da sütün içine karıştırılabilir.",
     "### Tatlı Tariflerinde", "Kek, kurabiye ve helvada şeker yerine kullanılabilir.",
     "**Sıvı pekmez**, akışkan yapısıyla karıştırmaya uygun pekmezdir."],
    copy_from=9321744695596, category="gid://shopify/TaxonomyCategory/fb-2-4-22")

# ---------------- ÇAY ve OTLAR ----------------
add("zahter-cayi", 9327281963308,
    ["## Zahter Çayı Nasıl Hazırlanır?",
     "Zahter, Güneydoğu Anadolu'da yetişen **kekik türü** aromatik bir bitkidir. Çiçeklenme döneminde toplanan zahter gölgede kurutulur.",
     "## Ayıklama ve Paketleme", "Kuruyan yapraklar saplarından ayıklanır ve kokusunu korumak için paketlenir."],
    ["## Zahter Çayı Nerede Kullanılır?",
     "### Bitki Çayı Olarak", "Bir tatlı kaşığı zahter, bir bardak sıcak suda 5-7 dakika demlenir.",
     "### Kahvaltıda", "Zeytinyağı ve susamla karıştırılarak ekmeğe sürülür.",
     "**Zahter**, Gaziantep mutfağında hem çay hem kahvaltılık olarak kullanılır."])
add("mate-cayi", 9327286812972,
    ["## Mate Çayı Nasıl Hazırlanır?",
     "Mate, Güney Amerika'da yetişen **yerba mate** bitkisinin yapraklarından yapılır. Yapraklar toplanır, kurutulur ve ufalanır.",
     "## Paketleme", "Kurutulan mate yaprakları kokusunu koruyacak şekilde paketlenir."],
    ["## Mate Çayı Nerede Kullanılır?",
     "### Demleme", "Bir yemek kaşığı mate, kaynamamış (70-80 °C) suda birkaç dakika demlenir.",
     "### Soğuk Olarak", "Demlenip soğutulduktan sonra limonla soğuk içilebilir.",
     "**Mate**, kendine özgü otsu tadıyla çaya ve kahveye farklı bir alternatiftir."])
add("kekik", 9327284814124,
    ["## Kekik Nasıl Hazırlanır?",
     "Kekik, **çiçeklenme döneminde** toplanır ve gölgede kurutulur. Böylece kokusu ve rengi korunur.",
     "## Ayıklama ve Paketleme", "Kuruyan yapraklar saplarından ayrılır, elenir ve paketlenir."],
    ["## Kekik Nerede Kullanılır?",
     "### Et ve Tavukta", "Izgara et, köfte ve tavuk marinasyonunda kullanılır.",
     "### Salata ve Soslarda", "Zeytinyağıyla karıştırılarak salataya ve peynire serpilir.",
     "### Bitki Çayı Olarak", "Sıcak suda demlenerek çay olarak içilir.",
     "**Kekik**, mutfakta en çok kullanılan kuru otlardandır."])
add("tarhun", 9327287927084,
    ["## Tarhun Nasıl Hazırlanır?",
     "Tarhun, anason kokulu aromatik bir bitkidir. Yaprakları **toplanıp gölgede kurutulur**.",
     "## Ayıklama ve Paketleme", "Kuruyan yapraklar saplarından ayrılır ve kokusunu korumak için paketlenir."],
    ["## Tarhun Nerede Kullanılır?",
     "### Çorbalarda", "Yoğurtlu çorbalarda ve ayranlı çorbalarda kullanılır.",
     "### Soslarda", "Tavuk ve balık soslarına, sirkeli salata soslarına eklenir.",
     "**Tarhun**, az miktarda kullanıldığında yemeğe belirgin bir koku verir."])
add("ozel-tavuk-baharati", 9327287992620,
    ["## Özel Tavuk Baharatı Nasıl Hazırlanır?",
     "Özel tavuk baharatı, **kendi tarifimizle** harmanlanan bir baharat karışımıdır.",
     "## Öğütme ve Harmanlama", "Karışımdaki baharatlar kurutulur, öğütülür ve tarifimizdeki oranlarla karıştırılır.",
     "## Doğal İçerik", "Karışıma **koruyucu ya da yapay aroma eklenmez**."],
    ["## Özel Tavuk Baharatı Nerede Kullanılır?",
     "### Izgara ve Mangalda", "Kanat, but ve şiş tavuk marinasyonunda kullanılır.",
     "### Fırında", "Fırın tavuk ve patatesin üstüne serpilir.",
     "### Tavada", "Tavuk sote ve dürüm içi için pişirme sırasında eklenir.",
     "**Özel tavuk baharatı**, tavuğa tek karışımla dengeli bir tat verir."])

# ---------------- DİĞER ----------------
add("siyah-zeytin-koy-selesi", 9327282946348,
    ["## Siyah Zeytin Köy Selesi Nasıl Hazırlanır?",
     "Sele zeytin, dalında olgunlaşıp kararan zeytinlerin **salamuraya konmadan, kuru tuzla** bekletilmesiyle yapılır.",
     "## Tuzlama", "Zeytinler sepetlerde (selelerde) tuzla katlanır. Tuz zeytinin acısını alır ve zeytin hafifçe buruşur."],
    ["## Siyah Zeytin Köy Selesi Nerede Kullanılır?",
     "### Kahvaltıda", "Zeytinyağı ve kekikle kahvaltı sofrasına konur.",
     "### Mezelerde", "Peynir tabaklarında ve zeytin ezmesinde kullanılır.",
     "**Sele zeytin**, salamura zeytine göre daha kuru ve yoğun tatlıdır."])
add("koruk-tursusu", 10251324817708,
    ["## Koruk Turşusu Nasıl Hazırlanır?",
     "Koruk, **olgunlaşmamış yeşil üzümdür**. Taze koruk salkımları ayıklanır ve tuzlu suda (salamura) bekletilerek turşu yapılır.",
     "## Paketleme", "Turşu, 900 g'lık pet ambalajda salamurasıyla birlikte gönderilir."],
    ["## Koruk Turşusu Nerede Kullanılır?",
     "### Yemek Yanında", "Kebap, pilav ve etli yemeklerin yanında servis edilir.",
     "### Mezelerde", "Ekşi tadıyla meze tabaklarına farklılık katar.",
     "**Koruk turşusu**, ekşi ve hafif buruk tadıyla bilinen yöresel bir turşudur."],
    copy_from=9321744826668, category="gid://shopify/TaxonomyCategory/fb-2-4-15")
add("turk-kahvesi", 10251326292268,
    ["## Türk Kahvesi Nasıl Hazırlanır?",
     "Türk kahvesi, kahve çekirdeklerinin **kavrulup çok ince çekilmesiyle** hazırlanır.",
     "## Paketleme", "Çekilen kahve, kokusunu ve tazeliğini korumak için kendi ambalajında paketlenir."],
    ["## Türk Kahvesi Nerede Kullanılır?",
     "### Cezvede", "Kişi başı bir tatlı kaşığı kahve ve bir fincan soğuk su cezvede kısık ateşte köpürene kadar pişirilir.",
     "### İkramda", "Lokum, kahke ya da fıstık ezmesiyle birlikte sunulur.",
     "**Türk kahvesi**, 250 g, 500 g ve 1 kg paketlerde gönderilir."],
    vendor=True, category="gid://shopify/TaxonomyCategory/fb-1-3", dietary=[NOPRES, NOFLAV, NOCOL])
add("okula-merhaba-paketi", 10083268002092,
    ["## Çiğ Çerez ve Meyve Karışımı Nasıl Hazırlanır?",
     "Karışımda **çiğ badem, çiğ fındık, ceviziçi, çekirdeksiz siyah üzüm, çekirdeksiz İzmir üzümü ve yer fıstığı** bulunur.",
     "## Hazırlama", "Kuruyemişler **kavrulmadan ve tuzlanmadan** çiğ hâliyle, kuru üzümlerle karıştırılarak paketlenir."],
    ["## Çiğ Çerez ve Meyve Karışımı Nerede Kullanılır?",
     "### Beslenme Çantasında", "Okul ve iş için pratik bir ara öğündür.",
     "### Kahvaltıda", "Yoğurt ve yulafın üstüne eklenebilir.",
     "**Çiğ çerez karışımı**, tuzsuz ve kavrulmamış bir atıştırmalık isteyenler içindir."],
    healthy=DOGAL, nuts=True, peanut=True, dietary=[NOPRES, NOFLAV, NOCOL, VEGAN, VEGE])
add("yuvalama", 10251326783788,
    ["## Yuvalama Nasıl Hazırlanır?",
     "Yuvalama, Gaziantep mutfağının bayram yemeğidir. Pirinç unu ve kıymadan yoğrulan hamur **nohut büyüklüğünde köfteler** hâlinde yuvarlanır.",
     "## Gönderim", "Köfteler hazırlanıp **kuru olarak** gönderilir. Yoğurt ve nane pakete dahil değildir. Siparişin hazırlanması 2-3 gün sürer."],
    ["## Yuvalama Nerede Kullanılır?",
     "### Yuvalama Yemeğinde", "Köfteler etli ve nohutlu yoğurtlu sosta pişirilir, üstüne naneli tereyağı dökülür.",
     f"### Tarif İçin", f"Antep yemeklerinin tariflerine [tarifler sayfamızdan]({TARIF}) ulaşabilirsiniz.",
     "**Yuvalama**, Gaziantep'te özellikle bayram sofralarında pişirilir."])

# ---------------- BAKLAVA ve ŞERBETLİ TATLILAR ----------------
B_URETIM = ("Gaziantep'teki **anlaşmalı baklava ustamızın** atölyesinde hazırlanır. İncecik açılan yufkalar kat kat dizilir, "
            "aralarına {ic} serpilir ve **sadeyağ** ile fırınlanır.")
B_SERBET = "Fırından çıkan {ad} şerbetle tatlandırılır, soğuduktan sonra kutulanır."
B_SAKLA_SERBET = ("Oda sıcaklığında, serin ve kuru bir yerde, kutusu kapalı olarak saklayın. **Kışın 4-5 gün, yazın 3 gün** içinde tüketmenizi öneririz. "
                  "Buzdolabında hamur sertleşir.")
def tatli(h, pid, ad, ic, tanim, kullanim, kuru_mu=False, sakla=None):
    serbet = ("Kuru baklavada şerbet az verilir ve tatlı kurumaya bırakılır; bu yüzden **daha uzun dayanır**."
              if kuru_mu else B_SERBET.format(ad=ad.lower()))
    sakla = sakla or ("Oda sıcaklığında, serin, kuru ve hava almayan bir kapta saklayın. **Yazın 10 gün, kışın 15 gün** tazeliğini korur."
                      if kuru_mu else B_SAKLA_SERBET)
    add(h, pid,
        [f"## {ad} Nasıl Hazırlanır?", tanim + " " + B_URETIM.format(ic=ic),
         "## Şerbet", serbet],
        [f"## {ad} Nerede Kullanılır?"] + kullanim + ["### Saklama", sakla])

IKRAM = ["### İkramda", "Bayram, misafir ve özel günlerde çay ya da Türk kahvesiyle sunulur."]
tatli("baklava-1", 9321745416492, "Baklava", "**Antep fıstığı**", "Antep usulü fıstıklı baklava, Gaziantep'in en bilinen tatlısıdır.",
      IKRAM + ["### Dondurma ya da Kaymakla", "Kaymak ya da sade dondurmayla birlikte servis edilebilir."])
tatli("ozel-kare-baklava", 9327289532716, "Özel Kare Baklava", "**bol Antep fıstığı**", "Özel kare baklava, kare dilimli ve bol fıstıklı bir baklava çeşididir.",
      IKRAM + ["### Hediye Olarak", "Düzgün kare dilimleriyle hediye kutusu için uygundur."])
tatli("havuc-dilimi", 9327289598252, "Havuç Dilimi Baklava", "**Antep fıstığı**", "Havuç dilimi, üçgen şeklinde kesilen ve tepside dairesel dizilen bir baklava çeşididir.",
      IKRAM + ["### Kaymakla", "Gaziantep'te genellikle kaymakla birlikte yenir."])
tatli("kuru-baklava", 9327289663788, "Kuru Baklava", "**Antep fıstığı**", "Kuru baklava, az şerbetli ve çıtır bir baklavadır.",
      IKRAM + ["### Uzak Gönderimlerde", "Uzun dayandığı için uzak şehirlere göndermeye ve yanınızda taşımaya uygundur."], kuru_mu=True)
tatli("ozel-kuru-baklava", 9327289762092, "Özel Kuru Baklava", "**bol Antep fıstığı**", "Özel kuru baklava, bol fıstıklı ve az şerbetli bir baklavadır.",
      IKRAM + ["### Hediye Olarak", "Uzun dayandığı için hediye göndermeye uygundur."], kuru_mu=True)
tatli("ozel-karisik-baklava", 9327289827628, "Özel Karışık Baklava", "**Antep fıstığı ve ceviz**",
      "Özel karışık baklava kutusunda fıstıklı, cevizli baklava ve şöbiyet gibi farklı çeşitler bir arada bulunur.",
      IKRAM + ["### Çeşitleri Denemek İçin", "Farklı çeşitleri tek kutuda denemek isteyenler için uygundur."])
tatli("karisik-baklava", 9327290548524, "Karışık Baklava", "**Antep fıstığı ve ceviz**",
      "Karışık baklava kutusunda fıstıklı, cevizli baklava ve şöbiyet bir arada bulunur.",
      IKRAM + ["### Kalabalık Sofralarda", "Farklı zevklere hitap ettiği için kalabalık ikramlarda tercih edilir."])
SOB_SAKLA = ("İçinde kaymak bulunduğu için oda sıcaklığında, serin bir yerde saklayın ve **2-3 gün içinde** tüketmenizi öneririz.")
tatli("sobiyet", 9327290450220, "Şöbiyet", "**Antep fıstığı ve kaymak**", "Şöbiyet, içine fıstıkla birlikte kaymak konan üçgen şekilli bir tatlıdır.",
      IKRAM + ["### Kahveyle", "Türk kahvesinin yanında küçük porsiyonlarla sunulur."], sakla=SOB_SAKLA)
tatli("ozel-sobiyet", 9327289860396, "Özel Şöbiyet", "**bol Antep fıstığı ve kaymak**", "Özel şöbiyet, bol fıstıklı ve kaymaklı bir şöbiyet çeşididir.",
      IKRAM + ["### Kahveyle", "Türk kahvesinin yanında küçük porsiyonlarla sunulur."], sakla=SOB_SAKLA)
tatli("yaprak-sobiyet", 9327289991468, "Yaprak Şöbiyet", "**Antep fıstığı ve kaymak**", "Yaprak şöbiyet, ince yufka katları arasına fıstık ve kaymak konarak yapılır.",
      IKRAM + ["### Kahveyle", "Türk kahvesinin yanında sunulur."], sakla=SOB_SAKLA)
tatli("bulbul-yuvasi", 9327289958700, "Bülbül Yuvası", "**Antep fıstığı**", "Bülbül yuvası, yufkanın büzülerek yuva şekli verildiği ve ortasına fıstık konduğu bir tatlıdır.",
      IKRAM + ["### Görsel Sunumda", "Yuva şekli sayesinde tatlı tabaklarında şık durur."])
tatli("dolama", 9327290089772, "Dolama", "**bol Antep fıstığı**", "Dolama, yufkanın bol fıstıkla rulo şeklinde sarıldığı bir tatlıdır.",
      IKRAM + ["### Dilimleyerek", "Rulo şeklinde olduğu için dilimlenerek servis edilir."])
tatli("cevizli-baklava", 9327290188076, "Cevizli Baklava", "**ceviz içi**", "Cevizli baklava, fıstık yerine ceviz içiyle yapılan bir baklava çeşididir.",
      IKRAM + ["### Fıstıklıya Alternatif", "Fıstıklı baklavaya göre daha uygun fiyatlı bir seçenektir."])
tatli("midye-baklava", 9327290253612, "Midye Baklava", "**Antep fıstığı**", "Midye baklava, yufkanın midye kabuğu şeklinde katlandığı fıstıklı bir tatlıdır.",
      IKRAM + ["### Görsel Sunumda", "Midye şekli sayesinde tatlı tabaklarında dikkat çeker."])
tatli("burmali-kadayif", 9327290319148, "Burmalı Kadayıf", "**Antep fıstığı**",
      "Burmalı kadayıf, tel kadayıfın fıstıkla sarılıp burularak şekillendirildiği bir tatlıdır.",
      IKRAM + ["### Kaymakla", "Kaymakla ya da sade dondurmayla servis edilebilir."])
# Şekilli tatlılarda (yuva, rulo, midye) "kat kat dizilir" cümlesi yanlış; şekillendirme cümlesiyle değiştir
for _h in ("bulbul-yuvasi", "dolama", "midye-baklava"):
    U[_h]["production"] = U[_h]["production"].replace(
        "İncecik açılan yufkalar kat kat dizilir, aralarına ", "İncecik açılan yufka ").replace(" serpilir ve", " ile şekillendirilir ve")
# Burmalı kadayıf yufka değil tel kadayıf; üretim cümlesini düzelt
U["burmali-kadayif"]["production"] = U["burmali-kadayif"]["production"].replace(
    "İncecik açılan yufkalar kat kat dizilir, aralarına ", "Tel kadayıf açılıp içine ").replace(" serpilir ve", " sarılır, burulur ve")

if __name__ == "__main__":
    d = pathlib.Path(__file__).parent
    # markdown link -> rich_text link düğümü
    for h, u in U.items():
        for k in ("production", "usage"):
            u[k] = re.sub(r'\{"type": "text", "value": "([^"]*?)\[([^\]]+)\]\(([^)]+)\)([^"]*?)"\}',
                          lambda mm: json.dumps({"type": "text", "value": mm.group(1)}, ensure_ascii=False) + ", " +
                                     json.dumps({"type": "link", "url": mm.group(3), "children": [{"type": "text", "value": mm.group(2)}]}, ensure_ascii=False) + ", " +
                                     json.dumps({"type": "text", "value": mm.group(4)}, ensure_ascii=False), u[k])
            json.loads(u[k])
    json.dump(U, open(d / "bos-metinler-2026-11-27.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(U), "ürün")
