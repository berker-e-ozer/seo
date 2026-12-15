# Kullanıcı cevaplarına göre (2026-11-27) taslak metinlerin düzeltmesi.
# taslak-metinler-build.py'yi çalıştırır, ilgili ürünleri cevaplara göre yeniden yazar, çıktıları yeniden üretir.
import json, pathlib, importlib.util
d = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("b", d / "taslak-metinler-build.py")
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
U, add, pu, L, K, p = b.U, b.add, b.pu, b.L, b.K, b.p
BH, CY, KY, KM, BK, YY, TT = b.BH, b.CY, b.KY, b.KM, b.BK, b.YY, b.TT
G2, G3, G4, KATKI = b.G2, b.G3, b.G4, b.KATKI

def drop(h):
    U[:] = [u for u in U if u["handle"] != h]

# Kullanıcı: "o ürün kalsın" -> Antep Fıstık İçi Kırmızı'nın metinlerine dokunulmaz
drop("antep-fistik-ici-kirmizi")
# Sorusu cevaplanan, metni değişmeyenler: sadece soruyu kaldır
for u in U:
    if u["handle"] in ("makedemya-findigi-kabuklu", "kayisi-sari-klasik", "antep-fistik-kiracagi-sari-dokme"):
        u["sor"] = []

SIPARIS = ("<p><strong>Sipariş notları:</strong></p><ul>"
  "<li>Taze pişirip soğuduktan sonra gönderiyoruz. <strong>Dondurulmuş ürün gönderimi yapmıyoruz.</strong></li>"
  "<li>Siparişlerin zamanında ulaşması için lütfen \"VIP KARGO\" seçeneğini tercih edin. Yurtiçi Kargo seçeneğiyle verilen siparişler <strong>kabul edilmemektedir</strong>.</li>"
  "<li>VIP KARGO ile ertesi gün teslim kampanyası bu ürün için <strong>geçerli değildir</strong>.</li>"
  "<li>Siparişlerin hazırlanma süresi 2-3 gündür. Yemek organizasyonunuz varsa net tarih için bizimle iletişime geçin. "
  "Hazırlık süreci nedeniyle çok nadir durumlarda sipariş iptal hakkımızı saklı tutuyoruz.</li>"
  "<li>Bilgi için: <strong>+90 532 650 80 90</strong></li></ul>")
TARIF = '<a href="/blogs/antep-yemekleri-tarifleri">Antep yemekleri tarifleri</a>'

def re(h, *a, **kw):
    drop(h); add(h, *a, **kw)

# 1 Kırmızı karabiber: gerçek, olgunlaşmış karabiber
pr, us = pu("Kırmızı Karabiber", ["Kırmızı karabiber, karabiber tanelerinin dalında **tam olgunlaşıp kızarana kadar** bekletildikten sonra toplanıp kurutulmasıyla elde edilir."],
  ["### Değirmende", "Tane hâlinde gönderilir; değirmende öğütülerek kullanılır.", "### Yemeklerde", "Et, balık ve sebze yemeklerinde, soslarda ve salatalarda kullanılır."],
  "**Kırmızı karabiber**, tam olgunlaşmış karabiber tanesidir.")
re("kirmizi-karabiber", 10251324784940, "Kırmızı Karabiber", "Kırmızı karabiber, dalında <strong>tam olgunlaşıp kızaran</strong> karabiber tanelerinin kurutulmuş hâlidir.",
   ["Tane hâlinde gönderilir. Diğer karabiberler: " + L("karabiber-tane", "Karabiber Tane") + ", " + L("beyaz-karabiber", "Beyaz Karabiber") + ", " + L("yesil-karabiber", "Yeşil Karabiber") + "."],
   pr, us, "Kırmızı Karabiber Tane", "Dalında tam olgunlaşıp kızaran karabiber tanelerinin kurusu, kırmızı karabiber. Değirmende öğütülür. 1 kg, 500 g, 250 g paket.",
   "Kırmızı karabiber taneleri", nutk="karabiber", paket=G3, kol=BH)
# 2 Üzüm çekirdeği: tane
pr, us = pu("Üzüm Çekirdeği", ["Üzüm çekirdeği, üzümden ayrılan **çekirdeklerin kurutulmasıyla** elde edilir ve tane hâlinde paketlenir."],
  ["### Öğütme", "Kahve değirmeninde öğütülerek toz hâline getirilir.", "### Tariflerde", "Öğütülmüş hâli ekmek ve kurabiye hamuruna az miktarda eklenebilir."],
  "**Üzüm çekirdeği**, tane hâlinde gönderilen kurutulmuş çekirdektir.")
re("uzum-cekirdegi", 10251326357804, "Üzüm Çekirdeği", "Üzüm çekirdeği, üzümden ayrılıp <strong>kurutulmuş çekirdeklerdir</strong>. Tane hâlinde gönderilir.",
   ["Kullanmadan önce değirmende öğütülür."],
   pr, us, "Üzüm Çekirdeği, Tane", "Üzümden ayrılıp kurutulmuş üzüm çekirdeği, tane hâlinde. Değirmende öğütülerek kullanılır. 1 kg, 500 g ve 250 g paket.",
   "Kurutulmuş üzüm çekirdeği taneleri", paket=G3, kol=BH)
# 3 Makadamya içi: çiğ
pr, us = pu("Makadamya Fındığı", ["Makadamya, Avustralya kökenli makadamya ağacının **sert kabuklu meyvesidir**. Kabuğu kırılarak çıkarılan içler **kavrulmadan, çiğ** olarak paketlenir."],
  ["### Çerez Olarak", "Tek başına ya da kuruyemiş karışımlarında yenir.", "### Tatlılarda", "Kurabiye, brownie ve pastalarda kullanılır; evde kavrulabilir."],
  "**Çiğ makadamya**, yağlı ve yumuşak dokusuyla bilinen bir kuruyemiştir.")
re("makedemya-findigi", 10251325276460, "Makadamya Fındığı İçi", "Makadamya fındığı içi, kabuğu çıkarılmış <strong>çiğ</strong> makadamyadır. Yumuşak ve tereyağımsı bir dokusu vardır.",
   ["Çerez olarak ya da kurabiye ve pastalarda kullanılır. Kabuklu hâli için " + L("makadamya-findigi-kabuklu", "Kabuklu Makadamya") + "."],
   pr, us, "Çiğ Makadamya Fındığı İçi", "Kabuğu çıkarılmış çiğ makadamya fındığı içi. Yumuşak, tereyağımsı dokusuyla çerez olarak ve kurabiyelerde kullanılır. 1 kg-250 g.",
   "Çiğ makadamya fındığı içi", nh="makadamya-findigi", nutk="makadamya", paket=G3, kol=KY)
# 5 Menengiç: kavrulmuş
pr, us = pu("Menengiç", ["Menengiç (çitlembik), Güneydoğu Anadolu'da yetişen yabani menengiç ağacının **küçük meyvesidir**. Meyveler toplanıp kurutulur ve **kavrularak** paketlenir."],
  ["### Çerez Olarak", "Kavrulmuş olduğu için çitlenerek yenir.", "### Kahve Yapımında", "Dövülerek ya da öğütülerek menengiç kahvesi hazırlanabilir."],
  "**Kavrulmuş menengiç**, Güneydoğu'nun çerez olarak tüketilen yabani meyvesidir.")
re("menengic", 10251325374764, "Menengiç", "Menengiç (çitlembik), yabani menengiç ağacının <strong>kavrulmuş</strong> küçük meyvesidir. Çerez olarak çitlenerek yenir.",
   ["Menengiç kahvesi için " + L("menengic-kahvesi-macun", "Menengiç Kahvesi Macun") + "."],
   pr, us, "Kavrulmuş Menengiç (Çitlembik)", "Kavrulmuş menengiç (çitlembik) taneleri. Çerez olarak çitlenerek yenir, dövülerek menengiç kahvesi yapılabilir. 1 kg-250 g.",
   "Kavrulmuş menengiç taneleri", paket=G3, kol=KY)
# 6 Kabak çekirdeği içi: çiğ
for u in U:
    if u["handle"] == "kabak-cekirdegi-ici": u["sor"] = []
pr, us = pu("Kabak Çekirdeği İçi", ["Kabak çekirdeği içi, çekirdeklerin **kabuğu ayrılarak** çıkarılan yeşil içleridir. **Kavrulmadan, çiğ** olarak paketlenir."],
  ["### Kahvaltı ve Salatada", "Yoğurt, yulaf ve salatanın üstüne serpilir.", "### Ekmek ve Tariflerde", "Ekmek, kraker ve granola tariflerinde kullanılır; evde kavrulabilir."],
  "**Çiğ kabak çekirdeği içi**, kabuksuz olduğu için doğrudan tariflerde kullanılır.")
re("kabak-cekirdegi-ici", 10251324227884, "Kabak Çekirdeği İçi", "Kabak çekirdeği içi, <strong>kabuğu ayrılmış, çiğ</strong> yeşil kabak çekirdeğidir.",
   ["Salataya, yulafa ve ekmek hamuruna eklenir. Kabuklu çekirdek için " + L("kabak-cekirdegi-cig", "Kabak Çekirdeği Çiğ") + "."],
   pr, us, "Çiğ Kabak Çekirdeği İçi", "Kabuğu ayrılmış çiğ yeşil kabak çekirdeği içi. Salata, yoğurt, yulaf, granola ve ekmek tariflerinde kullanılır. 1 kg-250 g.",
   "Çiğ yeşil kabak çekirdeği içi", nutk="kabakic", paket=G3, kol=KY)
# 9 Çir kayısı: güneşte
pr, us = pu("Çir Kayısı", ["Çir, kayısıların **çekirdeği çıkarılıp ikiye bölünerek güneşte kurutulmuş** hâlidir."],
  ["### Hoşaf ve Kompostoda", "Suda bekletilip kaynatılarak hoşaf yapılır.", "### Atıştırmalık Olarak", "Tek başına ya da kuruyemişle yenir."],
  "**Çir kayısı**, ikiye bölünüp güneşte kurutulmuş kayısıdır.")
re("cir-kayisi", 10251323343148, "Çir Kayısı", "Çir kayısı, çekirdeği çıkarılıp <strong>ikiye bölünerek güneşte kurutulmuş</strong> kayısıdır.",
   ["Hoşaf, komposto ve atıştırmalık olarak kullanılır. Bütün kuru kayısı için " + L("kayisi-gunkurusu", "Kayısı Günkurusu") + "."],
   pr, us, "Çir Kayısı, Güneşte Kurutulmuş", "Çekirdeği çıkarılıp ikiye bölünerek güneşte kurutulmuş çir kayısı. Hoşaf, komposto ve atıştırmalık olarak. 1 kg ve 500 g.",
   "Güneşte kurutulmuş çir kayısı", nutk="kayisi", paket=G2, kol=KM)
# 10 Salkım üzüm: çekirdekli siyah
pr, us = pu("Salkım Kuru Üzüm", ["Salkım üzüm, **çekirdekli siyah** üzümlerin **salkımından ayrılmadan** kurutulmasıyla elde edilir."],
  ["### Çerez ve İkramda", "Salkım hâlinde çerez tabağında sunulur.", "### Hoşafta", "Taneleri ayrılarak hoşaf yapılır."],
  "**Salkım kuru üzüm**, salkımıyla kurutulup gönderilen siyah üzümdür.")
re("uzum-salkim", 10254902722860, "Salkım Kuru Üzüm", "Salkım kuru üzüm, <strong>salkımından ayrılmadan kurutulmuş</strong> çekirdekli siyah üzümdür.",
   ["Salkım hâlinde ikram tabağında sunulur. Diğer siyah üzümler için " + L("uzum-antep-karasi", "Antep Karası") + " ve " + L("uzum-kilis-karasi-xl", "Kilis Karası XL") + "."],
   pr, us, "Salkım Kuru Üzüm, Çekirdekli Siyah", "Salkımından ayrılmadan kurutulmuş çekirdekli siyah kuru üzüm. Salkım hâlinde ikram tabağında sunulur, hoşafta kullanılır.",
   "Salkım hâlinde siyah kuru üzüm", nutk="uzum", paket=G2, kol=KM)
# 11 Şehriyeli bulgur: şehriye kavrulmuş
for u in U:
    if u["handle"] == "sehriye-bulgur":
        u["sor"] = []
        u["production"] = b.rt(["## Şehriyeli Bulgur Nasıl Hazırlanır?", "Şehriyeli bulgur, pilavlık bulgurun **kavrulmuş arpa şehriye** ile karıştırılmasıyla hazırlanır."])
# 12 Sivri biber salçası: acı ve tatlı, benmari
pr, us = pu("Sivri Biber Salçası", ["Sivri biber salçası, sivri biberlerin ayıklanıp ezilmesiyle hazırlanır. Salçalarımızın hepsi gibi **benmari usulüyle** (su banyosunda) koyulaştırılır."],
  ["### Yemeklerde", "Kıymalı yemeklere, sulu yemeklere ve soslara eklenir.", "### Kahvaltıda", "Zeytinyağıyla karıştırılarak kahvaltıda ekmeğe sürülür."],
  "**Sivri biber salçası**, acı ve tatlı seçenekleriyle sivri biberin tadını taşıyan bir salçadır.")
re("sivri-biber-salcasi", 10251325964588, "Sivri Biber Salçası", "Sivri biber salçası, <strong>sivri biberlerden</strong> benmari usulüyle yapılan bir biber salçasıdır. Acı ve tatlı seçenekleri vardır.",
   ["Yemeklerde ve kahvaltıda kullanılır. Diğer salçalar için " + K("salcalar", "Salçalar") + "."],
   pr, us, "Sivri Biber Salçası, Acı ve Tatlı", "Sivri biberlerden benmari usulüyle yapılan biber salçası, acı ve tatlı seçenekli. Yemeklerde, soslarda ve kahvaltıda. 1 kg, 500 g.",
   "Sivri biber salçası", paket="1 kg ve 500 g gıdaya uygun plastik kutu; acı ve tatlı")
# 13 Süt tozu: tam yağlı
for u in U:
    if u["handle"] == "sut-tozu":
        u["sor"] = []; u["title"] = "Tam Yağlı Süt Tozu"
        u["html"] = u["html"].replace("Süt tozu, suyu buharlaştırılarak <strong>toz hâline getirilmiş süttür</strong>.", "Tam yağlı süt tozu, suyu buharlaştırılarak <strong>toz hâline getirilmiş tam yağlı süttür</strong>.")
        u["seo_title"] = "Tam Yağlı Süt Tozu"
        u["meta"] = "Suyu buharlaştırılarak toz hâline getirilmiş tam yağlı süt. Kek, kurabiye, ekmek ve sütlü tatlı tariflerinde kullanılır. 1 kg, 500 g, 250 g."
        u["alt"] = "Tam yağlı süt tozu"
# 14 Kızamık şekeri: baharat var
for u in U:
    if u["handle"] == "kizamik-sekeri":
        u["sor"] = []
        u["html"] = u["html"].replace("kırmızı renkli, sert kalıp şekerdir.", "kırmızı renkli, sert kalıp şekerdir. İçinde baharat bulunur.")
        u["production"] = b.rt(["## Kızamık Şekeri Nasıl Hazırlanır?", "Kızamık şekeri (lohusa şekeri), şekerin **baharatla birlikte** kaynatılıp kırmızıya boyanması ve kalıplarda sertleştirilmesiyle yapılan geleneksel bir şekerdir."])
# 15-16 Yaprak helva: gofret helva
pr, us = pu("Yaprak Helva", ["Yaprak helva (gofret helva), **ince ve gevrek katlar** hâlinde hazırlanan geleneksel bir helvadır. Kat kat dokusu sayesinde ağızda dağılır."],
  ["### İkramda", "Çay ve kahve yanında sunulur.", "### Tatlı Tabağında", "Lokum ve kurabiyeyle birlikte ikram tabağına eklenir."],
  "**Yaprak helva**, ince ve gevrek katlı bir helvadır.")
re("yaprak-helva", 10251326554412, "Yaprak Helva", "Yaprak helva, gofret helva olarak da bilinen, <strong>ince ve gevrek katlar</strong> hâlinde hazırlanan geleneksel bir helvadır.",
   ["Çay ve kahve yanında ikram edilir. Leblebili hâli için " + L("leblebili-yaprak-helva", "Leblebili Yaprak Helva") + "."],
   pr, us, "Yaprak Helva (Gofret Helva)", "Gofret helva olarak da bilinen, ince ve gevrek katlı geleneksel yaprak helva. Çay ve kahve yanında ikram edilir. 1 kg ve 500 g.",
   "Kat kat yaprak helva", paket=G2, kol=TT)
pr, us = pu("Leblebili Yaprak Helva", ["Leblebili yaprak helva, ince ve gevrek helva katlarının arasına **tane leblebi** konarak hazırlanır."],
  ["### İkramda", "Çay ve kahve yanında sunulur.", "### Tatlı Tabağında", "Lokum ve kurabiyeyle birlikte ikram tabağına eklenir."],
  "**Leblebili yaprak helva**, tane leblebili ince katlı bir helvadır.")
re("leblebili-yaprak-helva", 10251325145388, "Leblebili Yaprak Helva", "Leblebili yaprak helva, ince ve gevrek katları arasına <strong>tane leblebi</strong> konan yaprak helvadır.",
   ["Sade hâli için " + L("yaprak-helva", "Yaprak Helva") + "."],
   pr, us, "Leblebili Yaprak Helva", "İnce ve gevrek katları arasına tane leblebi konan yaprak helva. Çay ve kahve yanında ikram edilir. 1 kg ve 500 g paket.",
   "Tane leblebili yaprak helva", paket=G2, kol=TT)
# 17 Süzme çiçek balı: yerli, 630 g
pr, us = pu("Süzme Çiçek Balı", ["Çiçek balı, arıların çiçek nektarından yaptığı **yerli** baldır. Petekten **süzülerek** 630 g'lık kavanozlara doldurulur."],
  ["### Kahvaltıda", "Ekmeğe sürülür, tereyağı ve kaymakla yenir.", "### Tatlandırmada", "Yoğurda, çaya ve tatlı tariflerine eklenir."],
  "**Süzme çiçek balı**, kahvaltıda ve tatlandırmada kullanılan yerli baldır.")
re("suzme-cicek-bali", 10251326128428, "Süzme Çiçek Balı", "Süzme çiçek balı, petekten <strong>süzülerek kavanozlanan yerli</strong> çiçek balıdır.",
   ["Kahvaltıda ve tatlandırmada kullanılır. Çörek otu tarlalarında üretilen bal için " + L("corek-otu-bali", "Çörek Otu Balı") + "."],
   pr, us, "Süzme Çiçek Balı, 630 g", "Petekten süzülerek kavanozlanan yerli çiçek balı, 630 g. Kahvaltıda tereyağı ve kaymakla, yoğurt, çay ve tatlılarda kullanılır.",
   "Kavanozda süzme çiçek balı", nutk="bal", paket="1 kavanoz (630 g)")
# 18 Çörek otu balı
pr, us = pu("Çörek Otu Balı", ["Çörek otu balı, kovanları **çörek otu tarlalarına** yerleştirilen arıların, çörek otu çiçeklerinden topladığı nektarla yaptığı baldır. İçine çörek otu tohumu eklenmez; kendine özgü tadı çiçekten gelir."],
  ["### Kahvaltıda", "Ekmeğe sürülerek ya da kaşıkla yenir.", "### Tatlandırmada", "Yoğurda ve çaya eklenir."],
  "**Çörek otu balı**, arıların çörek otu çiçeğinden yaptığı, tadı belirgin bir baldır.")
re("corek-otu-bali", 10251323441452, "Çörek Otu Balı", "Çörek otu balı, kovanları <strong>çörek otu tarlalarında</strong> bulunan arıların bu çiçeklerden yaptığı baldır. İçine tohum eklenmez; tadı çiçekten gelir.",
   ["Sade çiçek balı için " + L("suzme-cicek-bali", "Süzme Çiçek Balı") + "."],
   pr, us, "Çörek Otu Balı (Çörek Otu Çiçeği Balı)", "Kovanları çörek otu tarlalarında bulunan arıların çörek otu çiçeğinden yaptığı bal. Tadı çiçekten gelir; kahvaltıda ve tatlandırmada.",
   "Kavanozda çörek otu balı", nutk="bal")
# 19-20 Menengiç kahvesi: toz (doğallık yok) ve macun (630 g)
pr, us = pu("Menengiç Kahvesi Toz", ["Toz menengiç kahvesi, **toz hâlinde** hazırlanmış menengiç kahvesi karışımıdır."],
  ["### Pişirme", "Bir tatlı kaşığı toz, bir fincan sütle cezvede kısık ateşte karıştırılarak pişirilir.", "### İkramda", "Türk kahvesi gibi lokum ya da kurabiyeyle sunulur."],
  "**Toz menengiç kahvesi**, sütle pişirilen pratik bir menengiç kahvesidir.")
re("menengic-kahvesi", 10251325440300, "Menengiç Kahvesi Toz", "Menengiç kahvesi toz, cezvede <strong>sütle pişirilerek</strong> hazırlanan toz hâlinde menengiç kahvesidir.",
   ["Macun hâli için " + L("menengic-kahvesi-macun", "Menengiç Kahvesi Macun") + ", Türk kahvesi için " + L("turk-kahvesi", "Türk Kahvesi") + "."],
   pr, us, "Menengiç Kahvesi Toz", "Toz hâlinde menengiç kahvesi. Cezvede sütle pişirilir, lokum ya da kurabiyeyle sunulur. 1 kg, 500 g ve 250 g paket.",
   "Toz menengiç kahvesi", nh="menengic-kahvesi-toz", paket=G3, kol=CY)
pr, us = pu("Menengiç Kahvesi Macun", ["Menengiç kahvesi macunu, menengiç (çitlembik) meyvelerinin **kavrulup dövülmesiyle** elde edilen yağlı, koyu kıvamlı bir macundur. 630 g'lık kavanozlarda gönderilir."],
  ["### Pişirme", "Bir tatlı kaşığı macun, bir fincan sütle cezvede kısık ateşte karıştırılarak pişirilir.", "### İkramda", "Türk kahvesi gibi lokum ya da kurabiyeyle sunulur."],
  "**Menengiç kahvesi macunu**, Güneydoğu'da sütle pişirilerek içilen geleneksel bir kahvedir.")
re("menengic-kahvesi-sivi", 10251325505836, "Menengiç Kahvesi Macun", "Menengiç kahvesi macun, kavrulup dövülmüş menengiçten yapılan <strong>koyu kıvamlı</strong> bir kahve macunudur. Sütle pişirilir.",
   ["Toz hâli için " + L("menengic-kahvesi-toz", "Menengiç Kahvesi Toz") + ", menengiç tanesi için " + L("menengic", "Menengiç") + "."],
   pr, us, "Menengiç Kahvesi Macun, 630 g", "Kavrulup dövülmüş menengiçten koyu kıvamlı menengiç kahvesi macunu, 630 g kavanoz. Cezvede sütle pişirilir.",
   "Kavanozda menengiç kahvesi macunu", nh="menengic-kahvesi-macun", paket="1 kavanoz (630 g)", kol=CY)
# 21 Lor böreği
pr, us = pu("Lor Böreği", ["Lor böreği, yufka katları arasına **lor peyniri** konarak fırında pişirilir. Taze pişirilip soğuduktan sonra gönderilir."],
  ["### Kahvaltıda", "Fırında ya da tavada ısıtılarak kahvaltıda sunulur.", "### Çay Saatinde", "Çay yanında ikram edilir."],
  "**Lor böreği**, lor peynirli bir Antep böreğidir.")
re("lorlu-borek", 10251325210924, "Lor Böreği", "Lor böreği, katları arasına <strong>lor peyniri</strong> konan bir Antep böreğidir. 20 adetlik paketlerde gönderilir.",
   ["Isıtılarak kahvaltıda ve çay saatinde sunulur. Diğer börekler için " + L("peynirli-borek-sekerli", "Peynirli Börek Şekerli") + " ve " + L("zeytinli-borek", "Zeytinli Börek") + ".", "§SIPARIS§"],
   pr, us, "Lor Böreği, 20 Adet", "Yufka katları arasına lor peyniri konan Antep usulü lor böreği, 20 adetlik paket. Taze pişirilip soğuk gönderilir; ısıtılarak sunulur.",
   "Lor böreği", nh="lor-boregi", paket="Paket (20 adet)", cayma=True)
# 22 Fıstıklı şekerli börek
pr, us = pu("Fıstıklı Şekerli Börek", ["Fıstıklı şekerli börek, hamurun içine **Antep peyniri, çekilmiş boz fıstık ve şeker** konarak fırında pişirilir. Taze pişirilip soğuduktan sonra gönderilir."],
  ["### Kahvaltıda", "Isıtılarak çay ile sunulur.", "### Tatlı Yerine", "Yemek sonrası tatlı olarak ikram edilir."],
  "**Fıstıklı şekerli börek**, tatlı ve tuzlu dengesiyle bilinen bir Antep böreğidir.")
re("fistikli-pide", 10251323736364, "Fıstıklı Şekerli Börek", "Fıstıklı şekerli börek, içine <strong>Antep peyniri, çekilmiş boz fıstık ve şeker</strong> konan tatlı bir Antep böreğidir. 20 adetlik paketlerde gönderilir.",
   ["Isıtılarak kahvaltıda ya da tatlı olarak sunulur. Fıstıksız şekerli börek için " + L("peynirli-borek-sekerli", "Peynirli Börek Şekerli") + ".", "§SIPARIS§"],
   pr, us, "Fıstıklı Şekerli Börek, 20 Adet", "Antep peyniri, çekilmiş boz fıstık ve şekerle yapılan Antep usulü fıstıklı şekerli börek, 20 adet. Taze pişirilip soğuk gönderilir.",
   "Antep fıstıklı şekerli börek", nh="fistikli-sekerli-borek", paket="Paket (20 adet)", cayma=True)
# 23 Ekşili ufak köfte (yuvalama gibi köfte gönderilir)
pr, us = pu("Ekşili Ufak Köfte", ["Ekşili ufak köfte, bulgur ve kıymayla yapılan **küçük köftelerdir**. Bu üründe köfteler hazırlanıp gönderilir; yemeği evde pişirirsiniz."],
  ["### Pişirme", "Köfteler nohutla birlikte ekşili (limonlu ya da nar ekşili) suda pişirilir.", "### Sunum", "Üzerine nane ve pul biberli yağ gezdirilerek sıcak servis edilir."],
  "**Ekşili ufak köfte**, Gaziantep mutfağının köfteli, ekşili bir yemeğidir.")
re("eksili-kofteli-corba", 10251323539756, "Ekşili Ufak Köfte", "Ekşili ufak köfte, Gaziantep yemeği ekşili köfte için hazırlanan <strong>bulgurlu küçük köftelerdir</strong>. Köfteler gönderilir, yemek evde pişirilir.",
   ["Tarif için " + TARIF + " sayfamıza bakabilirsiniz. Benzer ürün: " + L("yuvalama", "Yuvalama") + ".", "§SIPARIS2§"],
   pr, us, "Ekşili Ufak Köfte, Antep Usulü", "Antep usulü ekşili köfte için hazırlanmış bulgurlu ufak köfteler. Köfteler gönderilir, nohutla ekşili suda evde pişirilir.",
   "Ekşili köfte için ufak köfteler", nh="eksili-ufak-kofte", paket="1 kg", cayma=True,
   sor=["Ekşili ufak köfte yuvalama gibi 1 kg mı satılıyor?"])
# 24 Öcce: un ve yumurta var, taze yapılıp soğuk gönderilir
for u in U:
    if u["handle"] == "occe-mucver-kizartma":
        u["sor"] = []; u["title"] = "Öcce Mücver Kızartma"
        u["html"] = u["html"].replace("25 adetlik kutuda gönderilir.</p>", "İçinde un ve yumurta bulunur. Taze yapılıp soğuduktan sonra 25 adetlik kutuda gönderilir.</p>")
        u["production"] = b.rt(["## Öcce Nasıl Hazırlanır?", "Öcce, maydanoz, taze soğan, **un ve yumurtayla** hazırlanan harcın **kızgın yağda kızartılmasıyla** yapılan bir Antep mücveridir. Taze yapılıp soğuduktan sonra 25 adetlik kutularda gönderilir."])
# 25 Dil peyniri: inek sütü, vakumlu
for u in U:
    if u["handle"] == "dil-peyniri":
        u["sor"] = []
        u["html"] = u["html"].replace("İçinde süt, şirden mayası ve az miktarda kaya tuzu bulunur.", "İnek sütünden yapılır; içinde süt, şirden mayası ve az miktarda kaya tuzu bulunur. Vakumlu paketlenir.")
        u["meta"] = "Şirden mayasıyla inek sütünden yapılan, lif lif ayrılan dil peyniri. Vakumlu paket. Kahvaltıda, tost ve börekte kullanılır. 1 kg ve 500 g."
# 26 Havuçlu turşu: karışık, sadece 3.5 L
pr, us = pu("Havuçlu Turşu", ["Havuçlu turşu, **havuç, beyaz lahana, salatalık, acur ve domatesin** doğranıp tuzlu suda (salamura) bekletilmesiyle yapılır."],
  ["### Yemek Yanında", "Kebap, pilav ve etli yemeklerin yanında sunulur.", "### Turşu Suyu", "Suyu ayrıca içilebilir."],
  "**Havuçlu turşu**, havuç ağırlıklı karışık bir turşudur.")
re("havuclu-tursu", 10251323769132, "Havuçlu Turşu", "Havuçlu turşu, <strong>havuç, beyaz lahana, salatalık, acur ve domatesle</strong> yapılan karışık bir turşudur.",
   ["Kebap ve etli yemeklerin yanında sunulur. Antep turşuları için " + K("tursu", "Turşu") + "."],
   pr, us, "Havuçlu Turşu, 3,5 L", "Havuç, beyaz lahana, salatalık, acur ve domatesle yapılan karışık havuçlu turşu, 3,5 L. Kebap ve etli yemeklerin yanında sunulur.",
   "Havuçlu karışık turşu", paket="3,5 L")
# 27 Mini biber: kurutulmuş kırmızı cin biber, bamya gibi satılır
pr, us = pu("Kırmızı Cin Biber Kurusu", ["Cin biber, **küçük ve acı** kırmızı biberdir. Olgunlaşan biberler toplanıp **kurutulur**."],
  ["### Yemeklerde", "Bütün olarak ya da ezilerek yemeklere, soslara ve turşulara acılık için eklenir.", "### Kızdırma Yağında", "Yağda kızdırılıp yemeklerin üstüne dökülür."],
  "**Cin biber**, az miktarda kullanılan acı bir kuru biberdir.")
re("mini-biber", 10251325538604, "Kırmızı Cin Biber Kurusu", "Kırmızı cin biber kurusu, <strong>küçük ve acı</strong> kırmızı biberlerin kurutulmuş hâlidir.",
   ["Yemeklere, soslara ve turşulara acılık için eklenir. Diğer kurutulmuş sebzeler için " + K("kuruluklar-ve-kurutulmus-sebzeler", "Kuruluklar") + "."],
   pr, us, "Kırmızı Cin Biber Kurusu", "Küçük ve acı kırmızı cin biberin kurusu. Yemeklere, soslara ve turşulara acılık için eklenir. 1 kg, 500 g, 250 g ve 100 g paket.",
   "Kurutulmuş kırmızı cin biber", nh="kirmizi-cin-biber-kurusu", paket=G4)
# 28 Asma yaprağı: salamura vakumlu 500 g
pr, us = pu("Asma Yaprağı", ["Asma yaprağı, genç asma yapraklarının toplanıp **salamurada** bekletilmesiyle hazırlanır ve **500 g'lık vakumlu paketlerde** gönderilir."],
  ["### Sarmada", "Yıkanıp tuzu alındıktan sonra zeytinyağlı ve etli sarma yapılır.", "### Yemeklerde", "Antep usulü yaprak sarmasında kullanılır."],
  "**Salamura asma yaprağı**, sarmanın temel malzemesidir.")
re("yaprak", 10251326488876, "Asma Yaprağı", "Asma yaprağı, <strong>salamurada</strong> hazırlanmış sarmalık genç asma yapraklarıdır. 500 g'lık vakumlu pakette gönderilir.",
   ["Yıkanıp tuzu alındıktan sonra zeytinyağlı ve etli sarmada kullanılır. Hazır sarma için " + L("zeytinyagli-sarma", "Zeytinyağlı Sarma") + "."],
   pr, us, "Salamura Asma Yaprağı, 500 g", "Salamurada hazırlanmış sarmalık genç asma yaprağı, 500 g vakumlu paket. Zeytinyağlı ve etli sarma, Antep usulü yaprak sarması için.",
   "Vakumlu salamura asma yaprağı", nh="asma-yapragi", paket="Vakumlu paket (500 g)")
# 29 Fıstık kıracağı: pirinç döküm
for u in U:
    if u["handle"] == "antep-fistik-kiracagi-sari-dokme":
        u["html"] = u["html"].replace("<strong>sarı döküm</strong> bir el aletidir.", "<strong>pirinç (sarı) döküm</strong> bir el aletidir.")

S2 = SIPARIS.replace("Taze pişirip soğuduktan sonra gönderiyoruz. <strong>Dondurulmuş ürün gönderimi yapmıyoruz.</strong>", "Köfteleri taze hazırlayıp gönderiyoruz.")
for u in U:
    u["html"] = u["html"].replace("<p>§SIPARIS2§</p>", S2).replace("<p>§SIPARIS§</p>", SIPARIS)
    assert "§" not in u["html"], u["handle"]
assert len(U) == 61, len(U)
json.dump(U, open(d / "taslak-metinler-2026-11-27.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(U), "kalan soru:", [(u["handle"], u["sor"]) for u in U if u["sor"]])
