# 37 ürünün ana açıklaması + SEO başlığı + meta açıklama taslağı (2026-11-27).
# Tek kaynak bu dosya. Çıktı: aciklama-37-taslak-2026-11-27.md (onay) ve .json (uygulama).
# Kurallar: satış ağzı yok, sağlık iddiası yok, doğrulanmamış üretim iddiası yok,
# anlaşmalı baklavacının adı yok, cayma notu aynen korunur.
import json, pathlib

L = lambda h, t: f'<a href="/products/{h}">{t}</a>'
K = lambda h, t: f'<a href="/collections/{h}">{t}</a>'
p = lambda s: f"<p>{s}</p>"

CAYMA = ('<div class="cayma-notu"><p><strong>Cayma hakkı:</strong> Bu ürün çabuk bozulan bir gıda olduğu için '
         'cayma hakkı kapsamı dışındadır (Mesafeli Sözleşmeler Yönetmeliği md. 15/1-c). Hasarlı veya bozuk gelirse '
         'değişim ya da para iadesi yaparız. <a href="/pages/iptal-ve-iade">İptal ve iade koşulları</a></p></div>')

U = []
def add(h, pid, title, html, seo_title, meta):
    assert len(seo_title) <= 45, (h, len(seo_title))
    assert 110 <= len(meta) <= 160, (h, len(meta))
    for bad in ("hemen", "eşsiz", "kaçırma", "!", "kan yapıcı", "şifa", "enerji", "bağışıklık", "Koçak", "Ayıntap"):
        assert bad.lower() not in (html + meta + seo_title).lower().replace("<!--", ""), (h, bad)
    U.append(dict(id=f"gid://shopify/Product/{pid}", handle=h, title=title, html=html, seo_title=seo_title, meta=meta))

# ================= TATLILAR =================
USTA = "Gaziantep'teki anlaşmalı baklava ustamızın atölyesinde, <strong>sadeyağ</strong> ile hazırlanır."
S_SERBET = ("<strong>Saklama:</strong> Oda sıcaklığında, kutusu kapalı saklayın. Kışın 4-5 gün, yazın 3 gün içinde "
            "tüketmenizi öneririz. Buzdolabında hamur sertleşir.")
S_KURU = ("<strong>Saklama:</strong> Oda sıcaklığında, serin ve kuru bir yerde, kutusu kapalı saklayın. "
          "Yazın 10 gün, kışın 15 gün içinde tüketmenizi öneririz.")
S_SOB = ("<strong>Saklama:</strong> İçinde kaymak olduğu için serin bir yerde saklayın ve 2-3 gün içinde "
         "tüketmenizi öneririz.")
TAT = K("yoresel-tatlilar", "Antep'in yöresel tatlıları")

def tatli(h, pid, title, giris, fark, sakla, seo, meta, kutu="1 kg ve 500 g kutularda", cayma=True):
    html = (p(giris + " " + USTA) + p(fark) + p(sakla) +
            p(f"<strong>Paket:</strong> {kutu} gönderilir. Diğer çeşitler için {TAT} sayfasına bakabilirsiniz.") +
            (CAYMA if cayma else ""))
    add(h, pid, title, html, seo, meta)

tatli("baklava-1", 9321745416492, "Baklava",
      "Antep usulü fıstıklı baklava: incecik açılan yufkalar kat kat dizilir, aralarına <strong>Antep fıstığı</strong> serpilir ve şerbetle tatlandırılır.",
      "Klasik baklava dilimidir. Daha bol fıstıklı bir dilim için " + L("ozel-kare-baklava", "Özel Kare Baklava") +
      ", az şerbetli ve daha uzun dayanan bir seçenek için " + L("kuru-baklava", "Kuru Baklava") + ".",
      S_SERBET, "Antep Fıstıklı Baklava, Sadeyağlı",
      "Antep usulü fıstıklı baklava. İnce yufka, Antep fıstığı ve sadeyağ ile hazırlanır. Kışın 4-5, yazın 3 gün dayanır. 1 kg ve 500 g kutu.")
tatli("ozel-kare-baklava", 9327289532716, "Özel Kare Baklava",
      "Özel kare baklava, kare dilimli ve <strong>bol Antep fıstıklı</strong> bir baklava çeşididir.",
      "Klasik " + L("baklava-1", "baklavaya") + " göre içinde daha fazla fıstık bulunur; kare dilimleri ikram tabağında düzgün durur.",
      S_SERBET, "Özel Kare Baklava, Bol Fıstıklı",
      "Bol Antep fıstıklı, kare dilimli baklava. İnce yufka ve sadeyağ ile hazırlanır. Kışın 4-5, yazın 3 gün dayanır. 1 kg ve 500 g kutu.")
tatli("havuc-dilimi", 9327289598252, "Havuç Dilimi Baklava",
      "Havuç dilimi, üçgen biçiminde kesilen ve tepside daire şeklinde dizilen bir baklava çeşididir. Arasında <strong>Antep fıstığı</strong> bulunur.",
      "Dilimin geniş ucu kat kat, ince ucu daha yoğun fıstıklıdır. Aynı fıstıkla yapılan kare dilim için " + L("ozel-kare-baklava", "Özel Kare Baklava") + ".",
      S_SERBET, "Havuç Dilimi Baklava, Antep Fıstıklı",
      "Üçgen kesilen, Antep fıstıklı havuç dilimi baklava. İnce yufka ve sadeyağ ile hazırlanır. Kışın 4-5, yazın 3 gün dayanır.")
tatli("kuru-baklava", 9327289663788, "Kuru Baklava",
      "Kuru baklava, <strong>az şerbetli</strong> ve çıtır bir Antep fıstıklı baklavadır.",
      "Şerbeti az olduğu için şerbetli baklavadan daha uzun dayanır ve elde dağılmaz; uzak yere gönderilecek ya da yolda yenecek tatlılar için uygundur. Daha bol fıstıklısı " + L("ozel-kuru-baklava", "Özel Kuru Baklava") + ".",
      S_KURU, "Kuru Baklava, Az Şerbetli Antep Fıstıklı",
      "Az şerbetli, çıtır Antep fıstıklı kuru baklava. Sadeyağ ile hazırlanır. Yazın 10, kışın 15 gün dayanır. 1 kg ve 500 g kutu.",
      cayma=True)
tatli("ozel-kuru-baklava", 9327289762092, "Özel Kuru Baklava",
      "Özel kuru baklava, <strong>bol Antep fıstıklı</strong> ve az şerbetli bir baklavadır.",
      L("kuru-baklava", "Kuru Baklava") + " ile aynı şekilde az şerbetle yapılır, içinde daha fazla fıstık bulunur. Şerbeti az olduğu için uzun dayanır.",
      S_KURU, "Özel Kuru Baklava, Bol Fıstıklı",
      "Bol Antep fıstıklı, az şerbetli özel kuru baklava. Sadeyağ ile hazırlanır. Yazın 10, kışın 15 gün dayanır. 1 kg ve 500 g kutu.",
      cayma=True)
tatli("ozel-karisik-baklava", 9327289827628, "Özel Karışık Baklava",
      "Özel karışık baklava, tek kutuda <strong>fıstıklı baklava, cevizli baklava ve şöbiyet</strong> bulunan bir çeşit kutusudur.",
      "Kalabalık ikramlarda farklı tatları bir arada sunmak için uygundur. Benzer bir kutu için " + L("karisik-baklava", "Karışık Baklava") + ".",
      S_SERBET, "Özel Karışık Baklava Kutusu",
      "Fıstıklı baklava, cevizli baklava ve şöbiyet bir kutuda. Sadeyağ ile hazırlanır. Kışın 4-5, yazın 3 gün dayanır. 1 kg ve 500 g.")
tatli("karisik-baklava", 9327290548524, "Karışık Baklava",
      "Karışık baklava kutusunda <strong>fıstıklı baklava, cevizli baklava ve şöbiyet</strong> bir arada bulunur.",
      "Hangi çeşidi seveceğinizi bilmiyorsanız tek kutuda deneyebilirsiniz. Fıstık ağırlıklı bir kutu için " + L("ozel-karisik-baklava", "Özel Karışık Baklava") + ".",
      S_SERBET, "Karışık Baklava: Fıstıklı, Cevizli, Şöbiyet",
      "Fıstıklı baklava, cevizli baklava ve şöbiyet aynı kutuda. Sadeyağ ile hazırlanır. Kışın 4-5, yazın 3 gün dayanır. 1 kg ve 500 g.")
tatli("sobiyet", 9327290450220, "Şöbiyet",
      "Şöbiyet, içine Antep fıstığıyla birlikte <strong>kaymak</strong> konan üçgen biçimli bir Antep tatlısıdır.",
      "Kaymak, tatlıya baklavadan daha yumuşak bir iç verir. Daha bol fıstıklısı " + L("ozel-sobiyet", "Özel Şöbiyet") +
      ", ince katlı olanı " + L("yaprak-sobiyet", "Yaprak Şöbiyet") + ".",
      S_SOB, "Antep Şöbiyeti, Fıstıklı ve Kaymaklı",
      "Antep fıstığı ve kaymakla hazırlanan üçgen şöbiyet. İnce yufka ve sadeyağ ile yapılır. Kaymaklı olduğu için 2-3 gün içinde tüketin.",
      kutu="1 kg ve 500 g karton kutularda")
tatli("ozel-sobiyet", 9327289860396, "Özel Şöbiyet",
      "Özel şöbiyet, <strong>bol Antep fıstıklı ve kaymaklı</strong> bir şöbiyet çeşididir.",
      L("sobiyet", "Şöbiyet") + " ile aynı şekilde yapılır, içinde daha fazla fıstık bulunur.",
      S_SOB, "Özel Şöbiyet, Bol Fıstıklı ve Kaymaklı",
      "Bol Antep fıstıklı ve kaymaklı özel şöbiyet. İnce yufka ve sadeyağ ile hazırlanır. Kaymaklı olduğu için 2-3 gün içinde tüketin.")
tatli("yaprak-sobiyet", 9327289991468, "Yaprak Şöbiyet",
      "Yaprak şöbiyet, ince yufka katlarının arasına <strong>Antep fıstığı ve kaymak</strong> konarak yapılan bir şöbiyet çeşididir.",
      "Kat kat yapısı sayesinde üçgen " + L("sobiyet", "şöbiyete") + " göre daha çıtır bir dokusu vardır.",
      S_SOB, "Yaprak Şöbiyet, Fıstıklı ve Kaymaklı",
      "İnce yufka katları arasında Antep fıstığı ve kaymak. Sadeyağ ile hazırlanır. Kaymaklı olduğu için 2-3 gün içinde tüketin. 1 kg, 500 g.",
      kutu="1 kg ve 500 g karton kutularda")
tatli("bulbul-yuvasi", 9327289958700, "Bülbül Yuvası",
      "Bülbül yuvası, yufkanın büzülerek yuva biçimi verildiği ve ortasına <strong>Antep fıstığı</strong> konan bir tatlıdır.",
      "Tek lokmalık yuva şekli ikram tabağında ayrı ayrı alınmasını kolaylaştırır. Şekilli diğer tatlılar için " +
      L("dolama", "Dolama") + " ve " + L("midye-baklava", "Midye Baklava") + ".",
      S_SERBET, "Bülbül Yuvası, Antep Fıstıklı",
      "Yuva biçimli, ortası Antep fıstıklı bülbül yuvası. Sadeyağ ile hazırlanır. Kışın 4-5, yazın 3 gün dayanır. 1 kg ve 500 g kutu.")
tatli("dolama", 9327290089772, "Dolama",
      "Dolama, yufkanın <strong>bol Antep fıstığıyla</strong> rulo biçiminde sarılıp dilimlendiği bir Antep tatlısıdır.",
      "Kesitinde yeşil fıstık iç görünür; baklavaya göre fıstık oranı yüksektir. Benzer şekilli tatlılar için " +
      L("bulbul-yuvasi", "Bülbül Yuvası") + " ve " + L("burmali-kadayif", "Burmalı Kadayıf") + ".",
      S_SERBET, "Antep Dolaması, Bol Fıstıklı",
      "Bol Antep fıstığıyla rulo sarılan dolama tatlısı. Sadeyağ ile hazırlanır. Kışın 4-5, yazın 3 gün dayanır. 1 kg ve 500 g kutu.")
tatli("cevizli-baklava", 9327290188076, "Cevizli Baklava",
      "Cevizli baklava, fıstık yerine <strong>ceviz içiyle</strong> yapılan bir baklava çeşididir.",
      "Fıstıklı " + L("baklava-1", "baklavaya") + " göre daha uygun fiyatlıdır; cevizin hafif buruk tadını sevenler için uygundur.",
      S_SERBET, "Cevizli Baklava, Sadeyağlı",
      "Ceviz içiyle hazırlanan baklava. İnce yufka ve sadeyağ ile yapılır. Kışın 4-5, yazın 3 gün dayanır. 1 kg ve 500 g kutu.")
tatli("midye-baklava", 9327290253612, "Midye Baklava",
      "Midye baklava, yufkanın midye kabuğu biçiminde katlandığı ve içine <strong>Antep fıstığı</strong> konan bir tatlıdır.",
      "Açık kabuk biçimi sayesinde içindeki fıstık dışarıdan görünür. Şekilli diğer tatlılar için " + L("bulbul-yuvasi", "Bülbül Yuvası") + ".",
      S_SERBET, "Midye Baklava, Antep Fıstıklı",
      "Midye kabuğu biçiminde katlanan, Antep fıstıklı baklava. Sadeyağ ile hazırlanır. Kışın 4-5, yazın 3 gün dayanır. 1 kg ve 500 g.")
tatli("burmali-kadayif", 9327290319148, "Burmalı Kadayıf",
      "Burmalı kadayıf, <strong>tel kadayıfın Antep fıstığıyla sarılıp burulduğu</strong> bir tatlıdır.",
      "Yufka yerine tel kadayıf kullanıldığı için baklavadan daha lifli ve çıtır bir dokusu vardır. Rulo yufkalı benzeri için " + L("dolama", "Dolama") + ".",
      S_SERBET, "Burmalı Kadayıf, Antep Fıstıklı",
      "Tel kadayıfa Antep fıstığı sarılarak yapılan burmalı kadayıf. Sadeyağ ile fırınlanır. Kışın 4-5, yazın 3 gün dayanır. 1 kg, 500 g.")

# ================= ANTEP FISTIĞI =================
FIS = K("antep-fistiklari", "Antep Fıstığı Çeşitleri")
add("antep-fistik-klasik", 9327273017644, "Antep Fıstık Klasik",
    p("Antep Fıstık Klasik, kabuklu ve <strong>kavrulmuş</strong> Antep fıstığıdır. Günlük çerezlik için hazırlanan standart boy seridir.") +
    p("Daha iri ve seçilmiş taneler isteyenler için " + L("antep-fistik-super-secme", "Antep Fıstık Süper Seçme") + " var.") +
    p("<strong>Paket:</strong> 250 g, 500 g ve 1 kg kese kağıdı; 500 g ve 1 kg hediyelik karton kutu. Tüm çeşitler için " + FIS + "."),
    "Kavrulmuş Antep Fıstığı, Klasik Boy",
    "Kabuklu, kavrulmuş Antep fıstığı, klasik boy. Günlük çerezlik için. 250 g, 500 g, 1 kg kese kağıdı ya da hediyelik karton kutu.")
add("antep-fistik-super-secme", 9327273214252, "Antep Fıstık Süper Seçme",
    p("Antep Fıstık Süper Seçme, <strong>iriliğine göre seçilmiş</strong>, kabuklu ve kavrulmuş Antep fıstığıdır. "
      "100 gramında ortalama 95 adet fıstık bulunur. Koruyucu ve katkı maddesi içermez.") +
    p("İri taneleri bayram ve misafir ikramlarına, hediyelik kutusu hediyeye uygundur. Günlük çerezlik için " +
      L("antep-fistik-klasik", "Antep Fıstık Klasik") + " daha uygun fiyatlıdır.") +
    p("<strong>Paket:</strong> 250 g, 500 g ve 1 kg kese kağıdı; 500 g ve 1 kg hediyelik karton kutu. Tüm çeşitler için " + FIS + "."),
    "Süper Seçme Antep Fıstığı, İri Taneli",
    "İriliğine göre seçilmiş, kavrulmuş Antep fıstığı. 100 gramında ortalama 95 tane. Kese kağıdı ya da hediyelik kutuda, 250 g-1 kg.")
add("taze-antep-ben-fistik", 10079319785772, "Taze Antep Ben Fıstık",
    p("Taze Antep ben fıstık, hasat mevsiminde dalından toplanan ve <strong>kurutulmadan</strong> gönderilen Antep fıstığıdır. "
      "Kuru fıstıktan daha yumuşak ve sulu bir tadı vardır.") +
    p("Yalnızca hasat döneminde satılır. Çabuk bozulduğu için buzdolabında saklayıp birkaç gün içinde tüketmenizi öneririz. "
      "Kavrulmuş çeşitler için " + FIS + ".") + CAYMA,
    "Taze Antep Fıstığı (Yaş Fıstık)",
    "Hasat mevsiminde dalından toplanan, kurutulmadan gönderilen taze Antep fıstığı. Buzdolabında saklayıp birkaç günde tüketin.")

# ================= KURU MEYVE =================
KM = K("kuru-meyveler", "Kuru Meyve Çeşitleri")
KATKI = "Koruyucu, kimyasal ya da katkı maddesi kullanmıyoruz."
add("kayisi-kabuk-zerdali", 9327277572396, "Kayısı Kabuk Zerdali",
    p("Kabuk zerdali, yabani bir kayısı türü olan <strong>zerdalinin</strong> çekirdeği çıkarılıp kabuk biçiminde doğranarak kurutulmuş hâlidir. " + KATKI) +
    p("Kayısı kurusuna göre daha ekşi-tatlıdır. Hoşafta ve kompostoda ya da kuruyemişle birlikte atıştırmalık olarak kullanılır.") +
    p("<strong>Paket:</strong> 500 g ve 1 kg. Diğer kuru meyveler için " + KM + "."),
    "Kabuk Zerdali Kurusu (Yabani Kayısı)",
    "Çekirdeği çıkarılıp kabuk biçiminde kurutulmuş zerdali. Ekşi-tatlı tadıyla hoşafa ve atıştırmalığa uygun. 500 g ve 1 kg paket.")
add("uzum-antep-karasi", 9327277965612, "Üzüm Antep Karası",
    p("Antep karası, Gaziantep'te yetişen <strong>koyu renkli, orta boy</strong> bir üzüm çeşidinin kurusudur. " + KATKI) +
    p("Ceviz, leblebi ve fıstıkla çerez tabağında; iç pilavda, aşurede ve kurabiyede kullanılır. Daha iri taneli çekirdekli üzüm için " +
      L("uzum-kilis-karasi-xl", "Kilis Karası XL") + ", çekirdeksiz için " + L("uzum-cekirdeksiz-ozbek", "Çekirdeksiz Siyah Üzüm XXXL") + ".") +
    p("<strong>Paket:</strong> 500 g ve 1 kg. Diğer kuru meyveler için " + KM + "."),
    "Antep Karası Kuru Üzüm",
    "Gaziantep'in koyu renkli, orta boy Antep karası kuru üzümü. Çerez tabağında, pilavda ve aşurede kullanılır. 500 g ve 1 kg paket.")
add("uzum-cekirdeksiz-ozbek", 9327278129452, "Üzüm Çekirdeksiz Siyah XXXL",
    p("Çekirdeksiz Siyah Üzüm XXXL, <strong>iri taneli ve çekirdeksiz</strong> siyah üzüm kurusudur. " + KATKI) +
    p("Çekirdeği olmadığı için tek başına kolayca yenir; yulafta, granolada, kekte ve kurabiyede kullanılır. Çekirdekli yöresel çeşitler için " +
      L("uzum-antep-karasi", "Antep Karası") + " ve " + L("uzum-kilis-karasi-xl", "Kilis Karası XL") + ".") +
    p("<strong>Paket:</strong> 500 g ve 1 kg. Diğer kuru meyveler için " + KM + "."),
    "Çekirdeksiz Siyah Kuru Üzüm, İri Taneli",
    "İri taneli, çekirdeksiz siyah kuru üzüm (XXXL boy). Atıştırmalık olarak, yulafta ve kekte kullanılır. 500 g ve 1 kg paket.")
add("uzum-kilis-karasi-xl", 9327278326060, "Üzüm Kilis Karası XL",
    p("Kilis karası, Kilis yöresine özgü <strong>iri, çekirdekli siyah</strong> bir üzüm çeşidinin kurusudur. XL boy, iri tanelerden seçilir. " + KATKI) +
    p("Leblebi ve cevizle geleneksel çerez olarak yenir ya da hoşaf yapılır. Daha küçük taneli yöresel çeşit için " +
      L("uzum-antep-karasi", "Antep Karası") + ".") +
    p("<strong>Paket:</strong> 500 g ve 1 kg. Diğer kuru meyveler için " + KM + "."),
    "Kilis Karası Kuru Üzüm, XL Boy",
    "Kilis yöresine özgü iri, çekirdekli siyah kuru üzüm, XL boy. Leblebi ve cevizle çerez olarak ya da hoşafta. 500 g ve 1 kg paket.")
add("kirmizi-erik", 15463152353580, "Kırmızı Erik",
    p("Kırmızı erik kurusu, olgunlaşan kırmızı eriklerin kurutulmasıyla elde edilir. <strong>Ekşi-tatlı</strong> bir tadı vardır. " + KATKI) +
    p("Ara öğünde tek başına ya da kuruyemişle yenir; hoşafta ve etli yemeklere ekşilik katmak için kullanılır. "
      "Siyah erik kurusundan daha ekşidir.") +
    p("<strong>Paket:</strong> 1 kg. Diğer kuru meyveler için " + KM + "."),
    "Kırmızı Erik Kurusu, Ekşi-Tatlı",
    "Ekşi-tatlı kırmızı erik kurusu. Atıştırmalık olarak, hoşafta ve etli yemeklere ekşilik katmak için kullanılır. 1 kg paket.")

# ================= PEKMEZ =================
PK = K("pekmezler", "Pekmez Çeşitleri")
add("uzum-pekmezi-kati", 9321744695596, "Üzüm Pekmezi Katı",
    p("Katı üzüm pekmezi, üzüm suyunun <strong>doğal şekerini yakmadan</strong> kaynatılıp soğurken çırpılmasıyla yapılan, "
      "kaşıkla alınan koyu kıvamlı bir Gaziantep pekmezidir. Şeker, koruyucu ya da renklendirici eklenmez.") +
    p("Akmadığı için ekmeğe sürmeye uygundur; tahinle karıştırılarak kahvaltıda yenir. Karıştırmaya uygun akışkan hâli " +
      L("uzum-pekmezi-sivi", "Sıvı Üzüm Pekmezi") + ".") +
    p("<strong>Paket:</strong> 1,10 kg plastik kutu. Diğer pekmezler için " + PK + "."),
    "Katı Üzüm Pekmezi, Antep Usulü",
    "Kaşıkla alınan koyu kıvamlı Antep usulü katı üzüm pekmezi. Şeker ve koruyucu eklenmez. Ekmeğe sürmeye uygun. 1,10 kg kutu.")
add("uzum-pekmezi-sivi", 10251326456108, "Üzüm Pekmezi Sıvı",
    p("Sıvı üzüm pekmezi, üzüm suyunun kaynatılıp koyulaştırılmasıyla yapılır. Katı pekmezden daha az koyulaştırıldığı için "
      "<strong>akışkan</strong> kalır. Şeker, koruyucu ya da renklendirici eklenmez; tatlılığı üzümden gelir.") +
    p("Tahinle, yoğurtla ve sütle kolayca karışır. Kek, kurabiye ve helvada şeker yerine kullanılabilir. Ekmeğe sürmek için koyu hâli " +
      L("uzum-pekmezi-kati", "Katı Üzüm Pekmezi") + ".") +
    p("<strong>Paket:</strong> 630 g cam kavanoz. Diğer pekmezler için " + PK + "."),
    "Sıvı Üzüm Pekmezi, Şeker İlavesiz",
    "Akışkan kıvamlı sıvı üzüm pekmezi. Şeker, koruyucu ve renklendirici eklenmez. Tahinle ve yoğurtla kolay karışır. 630 g kavanoz.")

# ================= ÇAY, OT, BAHARAT =================
CY = K("caylar", "Çay, Bitki Çayı ve Kahve")
BH = K("baharatlar", "Baharatlar")
add("zahter-cayi", 9327281963308, "Zahter Çayı",
    p("Zahter, Güneydoğu Anadolu'da yetişen <strong>kekik türü</strong> aromatik bir bitkidir. Gaziantep mutfağında hem çay hem kahvaltılık olarak kullanılır. " + KATKI) +
    p("Çay için bir tatlı kaşığı zahter, bir bardak sıcak suda 5-7 dakika demlenir. Kahvaltıda zeytinyağı ve susamla karıştırılıp ekmeğe sürülür.") +
    p("<strong>Paket:</strong> 250 g, 500 g ve 1 kg. Diğer bitki çayları için " + CY + "."),
    "Zahter Çayı, Antep Zahteri",
    "Kekik türü aromatik bir bitki olan zahter. Çay olarak demlenir ya da zeytinyağı ve susamla kahvaltılık yapılır. 250 g-1 kg paket.")
add("mate-cayi", 9327286812972, "Mate Çayı",
    p("Mate, Güney Amerika'da yetişen <strong>yerba mate</strong> bitkisinin kurutulup ufalanmış yapraklarından yapılan bir çaydır. "
      "Otsu, hafif buruk bir tadı vardır ve doğal olarak kafein içerir.") +
    p("Bir yemek kaşığı mate, kaynamamış (70-80 °C) suda birkaç dakika demlenir. Demlendikten sonra soğutulup limonla da içilebilir.") +
    p("<strong>Paket:</strong> 250 g, 500 g ve 1 kg. Diğer çaylar için " + CY + "."),
    "Mate Çayı (Yerba Mate) Yaprak",
    "Yerba mate bitkisinin kurutulmuş yapraklarından mate çayı. Otsu tadı vardır, kafein içerir. 70-80 °C suda demlenir. 250 g-1 kg.")
add("kekik", 9327284814124, "Kekik",
    p("Kekik, çiçeklenme döneminde toplanıp kurutulan ve saplarından ayıklanan <strong>kuru kekik yaprağıdır</strong>. Katkı maddesi içermez.") +
    p("Izgara ette, köftede ve tavuk marinasyonunda; zeytinyağıyla karıştırılıp salatada ve peynirde kullanılır. Sıcak suda demlenerek çay olarak da içilir. "
      "Yöresel kekik türü için " + L("zahter-cayi", "Zahter") + ".") +
    p("<strong>Paket:</strong> 100 g, 250 g, 500 g ve 1 kg. Diğer baharatlar için " + BH + "."),
    "Kuru Kekik, Yaprak",
    "Ayıklanmış kuru kekik yaprağı. Izgara ette, köftede, salatada ve çay olarak kullanılır. 100 g, 250 g, 500 g ve 1 kg paket.")
add("tarhun", 9327287927084, "Tarhun",
    p("Tarhun, anason kokulu aromatik bir bitkidir. Kurutulmuş <strong>tarhun yaprağı</strong> olarak gönderilir. " + KATKI) +
    p("Yoğurtlu ve ayranlı çorbalarda, tavuk ve balık soslarında, sirkeli salata soslarında kullanılır. Kokusu belirgin olduğu için az miktarla başlamanızı öneririz.") +
    p("<strong>Paket:</strong> 50 g, 100 g, 500 g ve 1 kg. Diğer baharatlar için " + BH + "."),
    "Kuru Tarhun Otu",
    "Anason kokulu kuru tarhun yaprağı. Yoğurtlu çorbalarda, tavuk ve balık soslarında, salata sosunda kullanılır. 50 g-1 kg paket.")
add("ozel-tavuk-baharati", 9327287992620, "Özel Tavuk Baharatı",
    p("Özel tavuk baharatı, <strong>kendi tarifimizle</strong> harmanladığımız bir baharat karışımıdır. Koruyucu ya da yapay aroma eklenmez.") +
    p("Izgara ve mangalda kanat, but ve şiş tavuk marinasyonunda; fırın tavukta ve tavuk sotede kullanılır. Etler için " +
      L("ozel-et-kofte-baharati", "Özel Et Köfte Baharatı") + ", hepsi bir arada " + L("mangal-seti", "Mangal Seti") + ".") +
    p("<strong>Paket:</strong> 250 g, 500 g ve 1 kg. Diğer baharatlar için " + BH + "."),
    "Tavuk Baharatı, Özel Karışım",
    "Kendi tarifimizle harmanlanan tavuk baharatı. Izgara, mangal, fırın ve sote tavukta kullanılır. Yapay aroma yok. 250 g-1 kg.")

# ================= SETLER =================
add("mangal-seti", 10301542826284, "Mangal Seti (Et Baharatı, Tavuk Baharatı, Acı Pul Biber, Kekik ve Karabiber)",
    p("Mangal seti, mangalda ve ızgarada en çok kullanılan <strong>beş baharatı</strong> bir arada sunar:") +
    "<ul><li>100 g et baharatı</li><li>100 g tavuk baharatı</li><li>100 g acı pul biber</li><li>25 g kekik</li><li>100 g karabiber</li></ul>" +
    p("Et ve tavuk baharatları kendi tarifimizle hazırlanır. Acı pul biberi Gaziantep yöresinin biberinden, erken hasat zeytinyağı ve çok az tuzla kendimiz yapıyoruz.") +
    p("Ayrı ayrı almak isterseniz: " + L("ozel-tavuk-baharati", "Özel Tavuk Baharatı") + ", " +
      L("pul-biber-aci-ev-tipi", "Pul Biber Acı Ev Tipi") + ", " + L("kekik", "Kekik") + ", " + L("karabiber-toz", "Karabiber Toz") + "."),
    "Mangal Baharat Seti, 5 Baharat",
    "Et baharatı, tavuk baharatı, acı pul biber, kekik ve karabiber bir arada. Mangal ve ızgara için 5 baharatlık set, toplam 425 g.")
add("5li-salca-seti-yeni-sezon", 15458960277804, "5'li Salça Seti (2 Acı Biber + 2 Tatlı Biber + 1 Domates, 1'er Kg) (YENİ SEZON)",
    p("5'li salça seti, Gaziantep'in <strong>yeni sezon</strong> salçalarını bir arada sunar:") +
    "<ul><li>2 × Acı Biber Salçası (1 kg)</li><li>2 × Tatlı Biber Salçası (1 kg)</li><li>1 × Domates Salçası (1 kg)</li></ul>" +
    p("Toplam 5 kg. Ayrı ayrı alındığında 2.555 TL, sette 2.300 TL.") +
    p("Biber salçası lahmacunda, çiğ köftede ve kıymalı yemeklerde; domates salçası sulu yemeklerde ve çorbalarda kullanılır. Tek tek almak için " +
      K("salcalar", "Salçalar") + "."),
    "5'li Salça Seti, Biber ve Domates 5 kg",
    "Yeni sezon 2 kg acı biber, 2 kg tatlı biber ve 1 kg domates salçası. Toplam 5 kg. Ayrı alındığında 2.555 TL, sette 2.300 TL.")
add("okula-merhaba-paketi", 10083268002092, "Çiğ Çerez ve Meyve Karışımı",
    p("Çiğ çerez ve meyve karışımı, <strong>kavrulmamış ve tuzsuz</strong> kuruyemişlerle kuru üzümlerin karışımıdır.") +
    p("<strong>İçindekiler:</strong> çiğ badem, çiğ fındık, ceviz içi, çekirdeksiz siyah üzüm, çekirdeksiz İzmir üzümü, yer fıstığı.") +
    p("Beslenme çantasında, işte ara öğünde ya da yoğurt ve yulafın üstünde tüketilebilir.") +
    p("<strong>Paket:</strong> 500 g ve 1 kg. Diğer kuruyemişler için " + K("kuruyemisler", "Kuruyemişler") + "."),
    "Çiğ Çerez ve Kuru Üzüm Karışımı",
    "Çiğ badem, çiğ fındık, ceviz içi, yer fıstığı ve iki çeşit çekirdeksiz kuru üzüm. Kavrulmamış ve tuzsuz. 500 g ve 1 kg paket.")

# ================= DİĞER =================
add("siyah-zeytin-koy-selesi", 9327282946348, "Siyah Zeytin Köy Selesi",
    p("Sele zeytin, dalında olgunlaşıp kararan zeytinlerin <strong>salamuraya konmadan, kuru tuzla</strong> bekletilmesiyle yapılır. "
      "Tuz zeytinin acısını alır, zeytin hafifçe buruşur.") +
    p("Salamura zeytine göre daha kuru ve yoğun tatlıdır. Kahvaltıda zeytinyağı ve kekikle, peynir tabaklarında ve zeytin ezmesinde kullanılır.") +
    p("<strong>Paket:</strong> 750 g ve 1,5 kg. Diğer ürünler için " + K("sarkuteri", "Şarküteri") + "."),
    "Siyah Sele Zeytin, Köy Usulü",
    "Salamuraya konmadan kuru tuzla bekletilen köy usulü siyah sele zeytin. Kahvaltıda ve mezelerde. 750 g ve 1,5 kg paket.")
add("koruk-tursusu", 10251324817708, "Koruk Turşusu",
    p("Koruk turşusu, <strong>olgunlaşmamış yeşil üzümün</strong> (koruk) salamurada bekletilmesiyle yapılan ekşi ve hafif buruk bir turşudur.") +
    p("Kebabın, pilavın ve etli yemeklerin yanında servis edilir; meze tabaklarında da kullanılır.") +
    p("<strong>Paket:</strong> 900 g pet ambalaj, salamurasıyla. Diğer turşular ve şarküteri için " + K("sarkuteri", "Şarküteri") + "."),
    "Koruk Turşusu, Yeşil Üzüm",
    "Olgunlaşmamış yeşil üzümden (koruk) salamurada yapılan ekşi ve buruk turşu. Kebap ve etli yemeklerin yanında. 900 g pet.")
add("turk-kahvesi", 10251326292268, "Türk Kahvesi",
    p("Türk kahvesi, kahve çekirdeklerinin <strong>kavrulup çok ince çekilmesiyle</strong> hazırlanır. "
      "Kokusunu ve tazeliğini korumak için kendi ambalajında paketlenir.") +
    p("<strong>Nasıl pişirilir:</strong> Kişi başı bir tatlı kaşığı kahve ve bir fincan soğuk su cezvede karıştırılır, kısık ateşte köpürene kadar pişirilir.") +
    p("<strong>Paket:</strong> 250 g, 500 g ve 1 kg. Diğer çay ve kahveler için " + CY + "."),
    "Türk Kahvesi, İnce Çekilmiş",
    "Kavrulup çok ince çekilmiş Türk kahvesi. Kendi ambalajında, tazeliğini koruyacak şekilde paketlenir. 250 g, 500 g ve 1 kg.")
add("yuvalama", 10251326783788, "Yuvalama",
    p("Yuvalama, Gaziantep mutfağının yoğurtlu bir yemeğidir; küçük köfteler yoğurt, et ve nohutla pişirilir. "
      "Bu üründe <strong>yuvalama köfteleri kuru olarak</strong> gönderilir; yoğurt ve nane gönderilmez.") +
    p("Yemeğin tarifi için " + '<a href="/blogs/antep-yemekleri-tarifleri">Antep yemekleri tarifleri</a>' + " sayfamıza bakabilirsiniz.") +
    "<p><strong>Sipariş notları:</strong></p><ul>"
    "<li>Siparişlerin zamanında ulaşması için lütfen \"VIP KARGO\" seçeneğini tercih edin. Yurtiçi Kargo seçeneğiyle verilen siparişler <strong>kabul edilmemektedir</strong>.</li>"
    "<li>VIP KARGO ile ertesi gün teslim kampanyası bu ürün için <strong>geçerli değildir</strong>.</li>"
    "<li>Siparişlerin hazırlanma süresi 2-3 gündür. Yemek organizasyonunuz varsa net tarih için bizimle iletişime geçin. "
    "Hazırlık süreci nedeniyle çok nadir durumlarda sipariş iptal hakkımızı saklı tutuyoruz.</li>"
    "<li>Bilgi için: <strong>+90 532 650 80 90</strong></li></ul>" + CAYMA,
    "Antep Yuvalaması, Kuru Köfte 1 kg",
    "Gaziantep yuvalaması için kuru yuvalama köfteleri, 1 kg. Yoğurt ve nane gönderilmez. Tarif sitemizde. Hazırlık süresi 2-3 gün.")

# ================= ÇIKTI =================
assert len(U) == 37, len(U)
assert len({u["seo_title"] for u in U}) == 37 and len({u["meta"] for u in U}) == 37
if __name__ == "__main__":
    d = pathlib.Path(__file__).parent
    json.dump(U, open(d / "aciklama-37-2026-11-27.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md = ["# 37 ürün açıklama taslağı (2026-11-27)\n\nSEO başlığının sonuna tema \" – Almacı Pazarı\" ekler.\n"]
    for u in U:
        md.append(f"\n## {u['title']}\n\n`/products/{u['handle']}`\n\n**SEO başlığı:** {u['seo_title']} – Almacı Pazarı\n\n"
                  f"**Meta açıklama ({len(u['meta'])} kr):** {u['meta']}\n\n```html\n{u['html']}\n```\n")
    (d / "aciklama-37-taslak-2026-11-27.md").write_text("".join(md), encoding="utf-8")
    print("ok", len(U))
