# C grubu: kuru meyve, bakliyat, bal, şekerleme, salça, peynir, zeytin, turşu, yöresel yemek, diğer. 2026-12-01.
# Acı kavanoz salça ve 2 yıllık eski kaşar örnek dosyasında. Salça yöntemi: kullanıcı kararı 2026-12-01 "Tüm salça sayfaları buharda yoğunlaştırılır olsun".
# Bilerek yok: Menengiç Kahvesi Toz, Yaprak Helva, Leblebili Yaprak Helva (içerik kullanıcıya soruldu).
import importlib.util, pathlib
d = pathlib.Path(__file__).parent
s = importlib.util.spec_from_file_location("y", d / "yeni-metin-ortak.py"); y = importlib.util.module_from_spec(s); s.loader.exec_module(y)
u = y.urun
T, KAYNAK = {}, {}
PAKET = "Satıcı verisi: ürün açıklamasındaki tanım ve paket bilgisi (taslak-metinler-duz-2026-11-30.txt)"
ACIK = " [genel mutfak bilgisi, ayrı kaynak sayfası açılmadı]"
SALCA = "Satıcı/kullanıcı kararı 2026-12-01: tüm salçalar buharda yoğunlaştırılır; çok az tuz; saklama önerileri aktif salça sayfalarıyla aynı"
PEYNIR = "TGK Peynir Tebliği 2026/24, RG 10.11.2026 sayı 33426: https://www.resmigazete.gov.tr/eskiler/2026/11/20261110-7.htm"

# ---------- Kuru meyve ----------
T["incir-naturel"] = u("İncir Naturel", [
 "İncir naturel, Aydın'ın Nazilli ilçesinden gelen kuru incirdir. Ahşap tabaklara defne yapraklarıyla dizilerek paketlenir. Koruyucu ya da katkı maddesi kullanmıyoruz. Aydın, Türkiye'nin kuru incir üretiminin yarısından fazlasını karşılar.",
 "### Kuru incir nasıl yumuşatılır?",
 "Tatlı ya da komposto yapacaksanız incirleri ılık suda 15 ila 20 dakika bekletin. Kahvaltıda yiyecekseniz yumuşatmaya gerek yoktur.",
 "### Kuru incir nasıl saklanır?",
 "Serin ve kuru bir yerde, ağzı kapalı bir kapta saklayın. Sıcak aylarda buzdolabında daha uzun dayanır. Yüzeyde beyaz bir tabaka görürseniz bu genellikle incirin kendi şekerinin dışarı çıkmasıdır.",
], [
 "Naturel kuru incir kahvaltıda, tatlılarda ve atıştırmalık olarak kullanılır.",
 "### Kuru incir kahvaltıda neyle yenir?",
 "Beyaz peynir, ceviz ve tahinle aynı tabakta sunulur.",
 "### İncir tatlısı nasıl yapılır?",
 "Kuru incirler suda yumuşatılır, sapları kesilip içlerine ceviz konur. Şekerli suda pişirilir, üzerine kaymak ya da dövülmüş ceviz eklenerek servis edilir.",
 "### İri incir de var mı?",
 "Var. Daha iri taneli incir için İncir Duble ürünümüze bakabilirsiniz.",
])
KAYNAK["incir-naturel"] = [PAKET + " (Aydın Nazilli, ahşap tabak ve defne yaprağı, katkısız, İncir Duble ayrı ürün)", "Aydın'ın Türkiye incir üretimindeki payı (%57,3): turkiyeturizmansiklopedisi.com/aydin-inciri; %68 (TÜİK): aydinticaretborsasi.org.tr 29. sayı", "Beyaz tabakanın şeker kristali olması" + ACIK]

T["kayisi-sari-klasik"] = u("Kayısı Sarı Klasik", [
 "Kayısı sarı klasik, Malatya kayısısının kükürtle sarartılmış kurusudur. Kükürtleme, kayısının kururken kararmasını önler, rengi parlak turuncu kalır. Malatya, dünya kuru kayısı üretiminin yaklaşık yüzde 70'ini tek başına karşılar.",
 "### Sarı kayısı ile gün kurusu arasındaki fark ne?",
 "Sarı kayısı kükürtlenerek kurutulur, rengi açık ve parlaktır. Gün kurusu kükürtlenmeden güneşte kurutulur, rengi koyu kahverengidir. Kükürtsüz kayısı için Kayısı Günkurusu ürünümüze bakabilirsiniz.",
 "### Kuru kayısı nasıl yumuşatılır?",
 "Tatlı ya da komposto için kayısıları ılık suda yarım saat bekletin.",
], [
 "Sarı kayısı atıştırmalık olarak, kayısı tatlısında ve kompostoda kullanılır.",
 "### Kayısı tatlısı nasıl yapılır?",
 "Yumuşatılan kayısılar şekerli suda pişirilir. Soğuduktan sonra ortası açılıp içine kaymak ya da ceviz konarak servis edilir.",
 "### Kuru kayısı kahvaltıda kullanılır mı?",
 "Kullanılır. Doğranıp yulafa, granolaya ve yoğurda eklenir. Kek ve kurabiye hamuruna da katılır.",
 "### Kuru kayısı nasıl saklanır?",
 "Ağzı kapalı bir kapta, serin ve kuru bir yerde saklayın.",
])
KAYNAK["kayisi-sari-klasik"] = [PAKET + " (Malatya, kükürtle sarartılmış, parlak turuncu, gün kurusu ayrı ürün)", "Malatya dünya kuru kayısı üretiminin ~%70'i: kalkinmakutuphanesi.gov.tr FKA kayısı araştırma raporu", "Kükürtlemenin rengi koruması: malatyamagazam.com kuru-kayisi-uretimi; arastirma.tarimorman.gov.tr TEPGE kayısı yayını 297"]

T["cir-kayisi"] = u("Çir Kayısı", [
 "Çir kayısı, çekirdeği çıkarılıp ikiye bölünerek güneşte kurutulmuş kayısıdır. İnce ve yassı olduğu için suda bütün kayısıdan daha çabuk yumuşar. Rengi koyu, tadı yoğun ve hafif ekşidir.",
 "### Çir kayısıdan hoşaf nasıl yapılır?",
 "Çirleri bir gece suda bekletin. Ertesi gün aynı suyla birlikte kaynatın, şekerle tatlandırıp soğutun.",
 "### Çir kayısı yıkanır mı?",
 "Yıkanır. Güneşte kurutulduğu için kullanmadan önce soğuk suda kısa süre yıkayın.",
], [
 "Çir kayısı en çok hoşaf ve kompostoda kullanılır. Atıştırmalık olarak da yenir.",
 "### Kompostoya başka neler eklenir?",
 "Kuru üzüm, erik kurusu ve elma kurusuyla birlikte kaynatılır. Bir çubuk tarçın kokusunu tamamlar.",
 "### Çir kayısıyla reçel yapılır mı?",
 "Yapılır. Suda yumuşatılan çir şekerle pişirilerek kayısı reçeli ve marmelatı hazırlanır.",
 "### Bütün kuru kayısıdan farkı ne?",
 "Çir ikiye bölünerek kurutulur, bütün kayısı tane hâlinde. Bütün kuru kayısı için Kayısı Günkurusu ürünümüze bakabilirsiniz.",
])
KAYNAK["cir-kayisi"] = [PAKET + " (çekirdeği çıkarılıp ikiye bölünerek güneşte kurutulmuş, hoşaf/komposto/atıştırmalık, günkurusu ayrı ürün)", "Hoşaf ve komposto hazırlığı" + ACIK]

T["hurma-medine-mebrum-kucuk"] = u("Hurma Medine Mebrum Küçük", [
 "Hurma Medine Mebrum küçük, Medine hurması olarak da bilinen Mebrum çeşidinin küçük taneli olanıdır. Tadı ve dokusu iri Mebrum ile aynıdır; tanesi uzunca, kabuğu incedir.",
 "### Küçük ve iri Mebrum arasındaki fark ne?",
 "Yalnızca tane boyutu farklıdır. İri taneli olanı için Hurma Medine Mebrum Özel ürünümüze bakabilirsiniz.",
 "### Hurma nasıl saklanır?",
 "Ağzı kapalı bir kapta, serin bir yerde saklayın. Sıcak aylarda buzdolabı tanelerin kurumasını yavaşlatır.",
], [
 "Küçük Mebrum hurması atıştırmalık olarak, iftarda ve kahve yanında sunulur.",
 "### Hurma kahvaltıda nasıl yenir?",
 "Tahin ya da kaymakla birlikte kahvaltı tabağına konur. Çekirdeği çıkarılıp içine ceviz yerleştirilerek de sunulur.",
 "### Hurma tatlılarda kullanılır mı?",
 "Kullanılır. Çekirdeği çıkarılıp doğranarak kek, kurabiye ve smoothie'ye eklenir.",
 "### Başka hurma çeşitleri var mı?",
 "Var. İri ve yumuşak Medjul için Hurma Medjul Özel, Acve için Hurma Acve Özel XL ürünümüze bakabilirsiniz.",
])
KAYNAK["hurma-medine-mebrum-kucuk"] = [PAKET + " (Mebrum'un küçük taneli olanı, tadı iri ile aynı, iri ayrı ürün)", "Mebrum'un Medine hurması olarak bilinmesi: önceki onaylı metin; 'Medine'de yetişir' ifadesi doğrulanamadığı için yazılmadı"]

T["hurma-medjul-ozel"] = u("Hurma Medjul Özel", [
 "Hurma Medjul özel, iri, yumuşak ve etli taneleriyle bilinen bir hurma çeşididir. Kabuğu ince ve hafif kırışıktır, içi yumuşak ve karamelimsi tatlıdır.",
 "### Medjul hurma nasıl saklanır?",
 "Yumuşak ve nemli bir hurma olduğu için ağzı kapalı bir kapta, serin bir yerde saklayın. Sıcak havada buzdolabına koyun.",
 "### Medjul hurmanın çekirdeği nasıl çıkarılır?",
 "Hurmayı boyuna hafifçe kesin, çekirdeği parmağınızla çıkarın. Tane bütün kalır, içine ceviz ya da badem koyabilirsiniz.",
], [
 "Medjul hurma tek başına yenir, iri ve yumuşak olduğu için ev yapımı tatlılarda da kullanılır.",
 "### Medjul hurmayla şekersiz tatlı yapılır mı?",
 "Yapılır. Çekirdeği çıkarılmış hurmayı robotta ceviz ya da badem ve kakaoyla çekin, toplar hâline getirin.",
 "### İftarda ve ikramda nasıl sunulur?",
 "Çekirdeği çıkarılıp içi cevizle doldurulmuş olarak ya da sade olarak kahve yanında sunulur.",
 "### Diğer hurmalarımız hangileri?",
 "Daha küçük ve kuru tanelisi için Hurma Medine Mebrum Özel, Acve için Hurma Acve Özel XL ürünümüze bakabilirsiniz.",
])
KAYNAK["hurma-medjul-ozel"] = [PAKET + " (iri, yumuşak, etli; Mebrum ve Acve ayrı ürün)", "Fas kökeni bilgisi doğrulanamadığı için çıkarıldı", "Enerji topu tarifi" + ACIK]

T["uzum-salkim"] = u("Salkım Kuru Üzüm", [
 "Salkım kuru üzüm, salkımından ayrılmadan kurutulmuş çekirdekli siyah üzümdür. Taneler sapında kaldığı için ikram tabağında salkım olarak sunulabilir.",
 "### Salkım üzüm yıkanır mı?",
 "Yemeden önce salkımı süzgeçte soğuk suyla hafifçe yıkayın ve kurulayın. Uzun süre suda bekletirseniz taneler dağılabilir.",
 "### Salkım üzüm nasıl saklanır?",
 "Kurumaması için ağzı kapalı bir kapta, serin bir yerde saklayın. Nemli yerde kalırsa taneler birbirine yapışır ve salkım dağılır.",
], [
 "Salkım kuru üzüm en çok ikram tabağında kullanılır. Görüntüsü sofrada ve hediye sepetinde öne çıkar.",
 "### Kahvaltıda nasıl sunulur?",
 "Peynir ve cevizle birlikte kahvaltı tabağına salkım olarak konur.",
 "### Hoşaf yapılır mı?",
 "Yapılır. Taneler saptan ayrılıp yıkanır, suyla kaynatılıp soğutularak hoşaf hazırlanır.",
 "### Başka siyah üzümler var mı?",
 "Var. Antep Karası ve Kilis Karası XL ürünlerimize bakabilirsiniz.",
 "### Hediye sepetinde nasıl kullanılır?",
 "Salkım hâli sepetin üst kısmına konduğunda kuru incir ve kayısıyla birlikte dolu bir görüntü verir.",
])
KAYNAK["uzum-salkim"] = [PAKET + " (salkımından ayrılmadan kurutulmuş çekirdekli siyah üzüm, ikram; Antep ve Kilis karası ayrı ürün)", "Yıkama ve hoşaf" + ACIK]

# ---------- Bakliyat ve tahıl ----------
T["bakla"] = u("Kuru Bakla", [
 "Kuru bakla, olgunlaşıp kurutulmuş bakla tanesidir. Taze bakla kabuğuyla sebze olarak pişirilir; kuru bakla ise tarlada kuruyan tanelerden elde edilir ve fava ile zeytinyağlıların malzemesidir.",
 "### Kuru bakla kaç saat ıslatılır?",
 "Pişirmeden önce bir gece suda bekletin. Islatma suyunu dökün, taze suyla haşlayın.",
 "### Kuru baklanın kabuğu soyulur mu?",
 "Fava için soyulur. Islatılan baklanın kabuğu yumuşar ve parmakla bastırınca kolayca çıkar.",
], [
 "Kuru bakla Ege ve Akdeniz mutfağında en çok fava yapımında kullanılır.",
 "### Fava nasıl yapılır?",
 "Kabuğu soyulan bakla soğanla birlikte dağılana kadar haşlanır. Zeytinyağı ve limonla ezilip kaba dökülür, soğuyunca dilimlenir ve üzerine dereotu serpilir.",
 "### Zeytinyağlı kuru bakla nasıl pişirilir?",
 "Islatılan bakla soğan, havuç ve zeytinyağıyla birlikte suyunu çekene kadar pişirilir, soğuk servis edilir.",
 "### Kuru bakla çorbada kullanılır mı?",
 "Kullanılır. Haşlanıp ezilerek bakla çorbası yapılır.",
])
KAYNAK["bakla"] = [PAKET + " (olgunlaşıp kurutulmuş tane, fava ve zeytinyağlı, bir gece ıslatma)", "Fava hazırlanışı" + ACIK]

T["basmati-pirinc"] = u("Basmati Pirinç", [
 "Basmati pirinç, uzun ve ince taneli, kokulu bir pirinç çeşididir. Piştiğinde taneler boyuna uzar ve birbirine yapışmaz. Tane tane pilav ve biryani için uygundur.",
 "### Basmati pirinç yıkanır mı?",
 "Yıkanır. Pirinci suyu duruncaya kadar birkaç kez yıkayın, sonra 20 ila 30 dakika suda bekletip süzün. Bu, tanelerin yapışmasını azaltır.",
 "### Basmati pirince ne kadar su konur?",
 "Islatılmış basmati için 1 ölçü pirince yaklaşık 1,5 ölçü su yeterlidir. Kısık ateşte suyunu çekince ocaktan alın ve kapağı kapalı 10 dakika demlendirin.",
], [
 "Basmati pirinç tane tane pilav ve Asya yemekleri için kullanılır.",
 "### Basmati hangi yemeklerin yanına yakışır?",
 "Tavuk, et sote ve köri gibi soslu yemeklerin yanında sunulur. Biryanide temel malzemedir.",
 "### Basmati ile pirinç salatası yapılır mı?",
 "Yapılır. Haşlanıp soğutulan basmati sebze ve limonlu sosla salata olarak hazırlanır.",
 "### Yerli pilavlık pirinç de var mı?",
 "Var. Baldo pirinç için Pirinç Baldo Özel XL ürünümüze bakabilirsiniz.",
 "### Basmati nasıl saklanır?",
 "Ağzı kapalı bir kapta, serin ve kuru bir yerde saklayın. Kokusunu korumak için baharat dolabından uzak tutun.",
])
KAYNAK["basmati-pirinc"] = [PAKET + " (uzun ince taneli, kokulu, yapışmaz, pilav ve biryani, Baldo ayrı ürün)", "Yıkama, ıslatma ve 1:1,5 su oranı" + ACIK]

T["bugday"] = u("Buğday", [
 "Buğday, kabuğu ayrılmış bütün buğday tanesidir. Keşkek, çorba ve pilavda kullanılır. Keşkek geleneği 2011'de UNESCO İnsanlığın Somut Olmayan Kültürel Mirası Temsili Listesi'ne alınmıştır.",
 "### Buğday pişirmeden önce ıslatılır mı?",
 "Islatılır. Bir gece suda bekletirseniz pişme süresi kısalır.",
 "### Keşkek nasıl yapılır?",
 "Islatılan buğday etle birlikte uzun süre, et dağılana kadar pişirilir. Sonra tahta kaşık ya da tokmakla dövülerek koyu bir kıvama getirilir, üzerine kızdırılmış tereyağı dökülür.",
], [
 "Buğday en çok keşkekte kullanılır. Haşlanmış hâli çorbaya, pilava ve salataya da girer.",
 "### Buğday çorbada nasıl kullanılır?",
 "Haşlanan buğday yayla çorbası gibi yoğurtlu çorbalara eklenir.",
 "### Buğday pilavı nasıl yapılır?",
 "Haşlanan buğday tereyağında soğanla kavrulur, biraz sıcak su eklenerek demlendirilir.",
 "### Aşure için hangi buğday alınmalı?",
 "Aşure için Buğday Aşurelik Döğme ürünümüze bakabilirsiniz.",
 "### Haşlanmış buğday saklanır mı?",
 "Saklanır. Haşladığınız buğdayı soğutup kapalı bir kapta buzdolabında birkaç gün tutabilir, çorba ve salatada parça parça kullanabilirsiniz.",
])
KAYNAK["bugday"] = [PAKET + " (kabuğu ayrılmış bütün tane, keşkek/çorba/pilav, aşurelik ayrı ürün)", "Keşkek UNESCO 2011: ich.unesco.org/en/RL/ceremonial-keskek-tradition-00388", "Keşkek yapımı" + ACIK]

T["bugday-hediklik"] = u("Buğday Hediklik", [
 "Buğday hediklik, haşlanarak hedik yapılan bütün buğday tanesidir. Kabuğu soyulmadığı için haşlandığında tanesi dağılmaz, diri kalır. Koruyucu ya da katkı maddesi kullanmıyoruz.",
 "### Hediklik buğday nasıl haşlanır?",
 "Buğdayı bir gece suda bekletin. Ertesi gün bol suyla, taneler yumuşayıp hafifçe açılana kadar kısık ateşte haşlayın ve süzün.",
 "### Aşurelik buğdaydan farkı ne?",
 "Hediklik buğdayın kabuğu soyulmamıştır. Kabuğu soyulmuş buğday için Buğday Aşurelik Döğme ürünümüze bakabilirsiniz.",
], [
 "Hediklik buğday en çok diş hediğinde kullanılır. Bebeğin ilk dişi çıktığında hazırlanıp komşulara dağıtılır.",
 "### Diş hediği nasıl hazırlanır?",
 "Haşlanan buğday nohut, ceviz ve nar taneleriyle karıştırılır, üzerine şeker ve tarçın serpilir.",
 "### Aşurede kullanılır mı?",
 "Kullanılır. Tanesinin diri kalması istenen aşure tariflerinde tercih edilir.",
 "### Buğday salatası yapılır mı?",
 "Yapılır. Haşlanıp soğutulan buğday yeşillik, nar ekşisi ve zeytinyağıyla salata olarak hazırlanır.",
])
KAYNAK["bugday-hediklik"] = [PAKET + " (bütün buğday, hedik, katkısız, diş hediği/aşure/salata, aşurelik döğme ayrı ürün)", "Diş hediği geleneği ve malzemeleri" + ACIK]

T["bulgur-pilavlik-kepekli-tam-bugday"] = u("Bulgur Pilavlık Kepekli Tam Buğday", [
 "Kepekli tam buğday bulguru, kepeği ayrılmamış buğdaydan yapılan pilavlık bulgurdur. Bulgur, buğdayın haşlanıp kurutulduktan sonra kırılmasıyla elde edilir. Kepek kaldığı için rengi sarı bulgura göre koyu, tadı daha belirgindir. Koruyucu ya da katkı maddesi kullanmıyoruz.",
 "### Kepekli bulgur pilavı nasıl pişirilir?",
 "Tereyağında soğanı kavurun, isterseniz bir kaşık salça ekleyin. Bulguru ekleyip birkaç dakika çevirin. 1 ölçü bulgura 2 ölçü sıcak su koyup kısık ateşte suyunu çekene kadar pişirin, 10 dakika demlendirin.",
 "### Sarı bulgurdan daha uzun mu pişer?",
 "Biraz daha uzun pişer. Kepek tabakası suyu daha yavaş çeker; gerekirse yarım su bardağı daha su ekleyin.",
], [
 "Kepekli bulgur koyu renkli, tane tane bir pilav verir. Salatada ve dolmada da kullanılır.",
 "### Kepekli bulgur salatada kullanılır mı?",
 "Kullanılır. Haşlanıp soğutulan bulgur yeşillik, nar ekşisi ve zeytinyağıyla salata yapılır.",
 "### Dolma içinde pirinç yerine konur mu?",
 "Konur. Biber ve kabak dolmasında pirinç yerine kullanılabilir.",
 "### Sarı pilavlık bulgur da var mı?",
 "Var. Sarı pilavlık bulgur için Bulgur Pilavlık Altın İri ürünümüze bakabilirsiniz.",
 "### Kepekli bulgur çorbaya konur mu?",
 "Konur. Bir avuç kepekli bulgur sebze ve yoğurtlu çorbalara eklenerek çorbayı koyulaştırır.",
])
KAYNAK["bulgur-pilavlik-kepekli-tam-bugday"] = [PAKET + " (kepeği ayrılmamış buğday, koyu renk, katkısız, pilav ve salata, Altın İri ayrı ürün)", "Bulgurun haşlanıp kurutulup kırılması ve 1:2 su oranı" + ACIK]

T["kinoa"] = u("Kinoa", [
 "Kinoa, tahıl gibi pişirilen küçük tohumlardır. Tohumların yüzeyinde saponin denen acımsı bir tabaka bulunur; pişirmeden önce soğuk suda iyice yıkanması bu yüzden önerilir.",
 "### Kinoa nasıl yıkanır?",
 "İnce gözlü bir süzgece koyun ve soğuk akan suyun altında, köpük kalmayana kadar elinizle karıştırarak yıkayın.",
 "### Kinoa nasıl pişirilir?",
 "1 ölçü kinoaya 2 ölçü su koyun. Kaynayınca kısık ateşte kapağı kapalı yaklaşık 15 dakika pişirin, ocaktan alıp 5 dakika demlendirin ve çatalla kabartın.",
], [
 "Kinoa bulgur ve pirinç yerine salatada, pilavda ve garnitürde kullanılır.",
 "### Kinoa salatası nasıl yapılır?",
 "Pişip soğuyan kinoa doğranmış domates, salatalık, maydanoz ve taze soğanla karıştırılır, limon ve zeytinyağıyla tatlandırılır.",
 "### Kinoa pilav yerine kullanılır mı?",
 "Kullanılır. Et, tavuk ve sebze yemeklerinin yanında pilav gibi sunulur.",
 "### Kinoa kahvaltıda yenir mi?",
 "Yenir. Sütle pişirilerek meyveli bir kahvaltı lapası yapılır.",
 "### Pişmiş kinoa saklanır mı?",
 "Saklanır. Soğutup kapalı bir kapta buzdolabında birkaç gün tutabilir, salatalara parça parça ekleyebilirsiniz.",
])
KAYNAK["kinoa"] = [PAKET + " (tahıl gibi pişirilen küçük tohum, salata ve pilav, önce soğuk suda yıkama)", "Saponin ve yıkama: foodandstyle.com how-to-cook-quinoa", "1:2 oran ve 15 dk: detoxinista.com how-to-cook-quinoa"]

T["sehriyeli-bulgur"] = u("Şehriyeli Bulgur", [
 "Şehriyeli bulgur, pilavlık bulgurun şehriye ile hazır karıştırılmış hâlidir. Şehriyeli bulgur pilavının iki malzemesi bir arada gelir.",
 "### Şehriyeli bulgur pilavı nasıl yapılır?",
 "Tereyağında doğranmış soğanı kavurun, şehriyeli bulguru ekleyip şehriye renk alana kadar çevirin. İsterseniz salça ekleyin. 1 ölçü bulgura 2 ölçü sıcak su koyup kısık ateşte pişirin ve 10 dakika demlendirin.",
 "### Şehriye ayrıca kavrulur mu?",
 "Bulgurla birlikte tereyağında çevirmeniz yeterlidir. Şehriye hafif kızardığında pilava hem renk hem kavrulmuş tat verir.",
], [
 "Şehriyeli bulgur pilavı et ve sebze yemeklerinin yanında sunulur.",
 "### Hangi yemeklerin yanında servis edilir?",
 "Kuru fasulye, et sote, tavuk ve türlü gibi sulu yemeklerin yanında sunulur.",
 "### Sebzeli bulgur pilavı yapılır mı?",
 "Yapılır. Soğanla birlikte biber ve domates kavrulur, haşlanmış nohut eklenerek pilav pişirilir.",
 "### Sade bulgur da var mı?",
 "Var. Şehriyesiz pilavlık bulgur için Bulgur Pilavlık Altın İri ürünümüze bakabilirsiniz.",
 "### Pilavın tane tane olması için ne yapılır?",
 "Suyu sıcak ekleyin ve pişerken kapağı açıp karıştırmayın. Suyunu çekince ocaktan alıp kapağın altına bir kâğıt havlu koyarak demlendirin.",
])
KAYNAK["sehriyeli-bulgur"] = [PAKET + " (pilavlık bulgur ve şehriye hazır karışım, tereyağında kavrulup pilav, Altın İri ayrı ürün)", "Pilav tarifi ve oran" + ACIK, "Not: eski metindeki 'şehriye önceden kavrulmuştur' bilgisi satıcı verisinde olmadığı için çıkarıldı"]

# ---------- Bal ve şekerleme ----------
T["corek-otu-bali"] = u("Çörek Otu Balı", [
 "Çörek otu balı, kovanları çörek otu tarlalarında bulunan arıların bu çiçeklerden yaptığı baldır. İçine çörek otu tohumu eklenmez; koyu rengi ve kendine özgü tadı çiçekten gelir. 630 g'lık kavanozda gönderilir.",
 "### Çörek otu balının tadı nasıldır?",
 "Çiçek balına göre daha koyu renkli ve tadı daha belirgindir. Hafif bir acımsılık hissedilebilir.",
 "### Bal kristalleşirse ne yapılır?",
 "Kristalleşme balda olağan bir değişimdir. Kavanozu kapağı açık olarak ılık su dolu bir kaba koyun ve suyu 40 °C'yi geçirmeden bal akışkanlaşana kadar bekletin.",
], [
 "Çörek otu balı kahvaltıda ve tatlandırmada kullanılır.",
 "### Kahvaltıda nasıl yenir?",
 "Ekmeğe sürülür, tereyağı ya da kaymakla birlikte yenir. Tahinle karıştırılarak tahin-bal yapılır.",
 "### Çaya ve yoğurda konur mu?",
 "Konur. Ilık çaya, süte ve yoğurda bir tatlı kaşığı eklenir. Çok sıcak içeceğe koymak yerine biraz ılımasını bekleyin.",
 "### Sade çiçek balı da var mı?",
 "Var. Süzme Çiçek Balı ürünümüze bakabilirsiniz.",
 "### Bal nasıl saklanır?",
 "Kavanozun kapağını kapalı tutun ve oda sıcaklığında, güneş almayan bir yerde saklayın. Buzdolabında kristalleşme hızlanır.",
])
KAYNAK["corek-otu-bali"] = [PAKET + " (çörek otu tarlalarında kovanlar, tohum eklenmez, tadı çiçekten, 630 g, çiçek balı ayrı ürün)", "Kristalleşme ve 35-40 °C'de çözme: serdaruzun.com balin-sekerlenmesi; fethiyebalevi.com balin-kristallesmesi"]

T["suzme-cicek-bali"] = u("Süzme Çiçek Balı", [
 "Süzme çiçek balı, petekten süzülerek kavanozlanan yerli çiçek balıdır. Arılar nektarı farklı kır çiçeklerinden topladığı için rengi ve tadı mevsime göre küçük farklar gösterebilir. 630 g'lık kavanozda gönderilir.",
 "### Süzme bal nasıl elde edilir?",
 "Arılar olgunlaşan balı peteğin gözlerinde mumla kapatır. Mum kapaklar açılır ve bal petekten süzülerek ayrılır, ardından kavanozlanır.",
 "### Çiçek balı neden donar?",
 "Bal serin ortamda kristalleşebilir; bu olağan bir değişimdir. Kavanozu ılık su dolu bir kaba koyup suyu 40 °C'yi geçirmeden bekletirseniz yeniden akışkan olur.",
], [
 "Süzme çiçek balı kahvaltıda ve tatlandırmada kullanılır.",
 "### Bal tatlı tariflerinde şeker yerine kullanılır mı?",
 "Kullanılır. Kek, kurabiye ve granolada şekerin bir kısmının yerine konabilir. Bal sıvı olduğu için tarifteki sıvıyı biraz azaltın.",
 "### Salata sosunda kullanılır mı?",
 "Kullanılır. Zeytinyağı, limon ve hardalla karıştırılarak ballı salata sosu yapılır.",
 "### Daha belirgin tatlı bir bal var mı?",
 "Var. Çörek otu tarlalarında üretilen bal için Çörek Otu Balı ürünümüze bakabilirsiniz.",
])
KAYNAK["suzme-cicek-bali"] = [PAKET + " (petekten süzülen yerli çiçek balı, 630 g, çörek otu balı ayrı ürün)", "Kristalleşme ve 40 °C: serdaruzun.com; fethiyebalevi.com", "Balı şeker yerine kullanırken sıvı azaltma" + ACIK]

T["kizamik-sekeri"] = u("Kızamık Şekeri", [
 "Kızamık şekeri, halk arasında lohusa şekeri olarak da bilinen kırmızı renkli, sert kalıp şekerdir. İçinde baharat bulunur. Suda eritilerek lohusa şerbeti yapılır.",
 "### Lohusa şerbeti nasıl yapılır?",
 "Kızamık şekerini suyla birlikte tencereye koyun ve ara ara karıştırarak eritin. Çubuk tarçın ve karanfil ekleyip bir süre kaynatın. İsterseniz toz şekerle tatlılığını artırın.",
 "### Ne kadar suya ne kadar şeker konur?",
 "Tariflerde 500 g kızamık şekeri için genellikle 3 litreden fazla su kullanılır. Az suyla başlayıp tadına bakarak açmanız en kolayıdır.",
], [
 "Kızamık şekeri lohusa şerbetinin temel malzemesidir. Şerbet doğum sonrası ziyaretlerde ikram edilir.",
 "### Lohusa şerbeti ne zaman ikram edilir?",
 "Doğum sonrası ziyaretlerde, bebek karşılamalarında ve mevlitlerde ikram edilir.",
 "### Lohusa şerbeti sıcak mı soğuk mu içilir?",
 "İkisi de olur. Kışın sıcak, yazın soğutularak servis edilir.",
 "### Kızamık şekeri nasıl saklanır?",
 "Nem çekmemesi için ağzı kapalı bir kapta, kuru bir yerde saklayın. Nem alan şeker yüzeyden yumuşar ve yapışır.",
 "### Şerbete başka neler eklenir?",
 "Bazı tariflerde tarçın ve karanfilin yanına bir parça zencefil ya da muskat da eklenir.",
])
KAYNAK["kizamik-sekeri"] = [PAKET + " (lohusa şekeri, kırmızı sert kalıp şeker, içinde baharat, lohusa şerbeti)", "Şerbet tarifi (kızamık şekeri, su, tarçın, karanfil, toz şeker): hurriyet.com.tr lohusa-serbeti (41106609); minimoda.com.tr lohusa-serbeti-tarifi (500 g şeker, 20 su bardağı su)", "Kullanıcı cevabı 2026-12-01: içerik bilinmiyor, ürün taslak kalacak; baharat türü yazılmadı"]

T["leblebi-sekeri"] = u("Leblebi Şekeri", [
 "Leblebi şekeri, şekerle kaplanmış leblebidir. Dışı sert şeker kabuğu, içi çıtır leblebidir. Bayram ve misafir ikramlarında sunulur.",
 "### Leblebi şekeri nasıl yapılır?",
 "Leblebiler dönen kazanlara konur, üzerlerine şeker şurubu azar azar dökülür. Leblebiler döndükçe şurup eşit yayılıp kurur. İşlem kat kat tekrarlanarak sert kabuk oluşur.",
 "### Leblebi şekeri nasıl saklanır?",
 "Nem şeker kabuğunu yumuşatır. Ağzı kapalı bir kapta, serin ve kuru bir yerde saklayın.",
], [
 "Leblebi şekeri şekerlikte ve kuruyemiş tabağında ikram edilir.",
 "### Bayramda nasıl sunulur?",
 "Bayram ziyaretlerinde şekerlikte, akide ve badem şekeriyle birlikte sunulur.",
 "### Düğün ve nişanda kullanılır mı?",
 "Kullanılır. Tül keselere ve nikah şekeri kutularına konur.",
 "### Bademli hâli var mı?",
 "Var. Badem Şekeri ürünümüze bakabilirsiniz.",
 "### Leblebi şekeri kaç gün dayanır?",
 "Kuru ve kapalı kapta saklandığında uzun süre dayanır. Paketin üzerindeki son tüketim tarihine göre tüketin.",
 "### Kuruyemiş tabağında kullanılır mı?",
 "Kullanılır. Beyaz rengi kuruyemiş tabağına renk katar, fındık ve fıstıkla birlikte sunulur.",
])
KAYNAK["leblebi-sekeri"] = [PAKET + " (şekerle kaplanmış leblebi, bayram ve misafir ikramı, badem şekeri ayrı ürün)", "Draje kaplama (dönen kazanda şurupla kat kat kaplama)" + ACIK]

# ---------- Salça ----------
T["biber-salca-tatli-kavanoz"] = u("Biber Salça Tatlı (Cam Kavanoz)", [
 "Tatlı biber salçası, yaz aylarında toplanan tatlı kırmızı biberlerden yapılır. Biberler ayıklanıp çekilir, biber ezmesi buharda yoğunlaştırılır. Çok az tuz kullanılır. Bu ürün yaklaşık 1,1 kg'lık cam kavanozda gönderilir; içeriği plastik kutudaki tatlı biber salçasıyla aynıdır.",
 "### Tatlı biber salçası acı mıdır?",
 "Acı değildir. Tatlı kırmızı biberden yapıldığı için yemeğe renk ve biber tadı verir, acılık katmaz. Acı sevenler için Biber Salça Acı (Cam Kavanoz) ürünümüz var.",
 "### Neden cam kavanoz?",
 "Cam koku ve renk almaz. Salça bitince kavanozu yıkayıp yeniden kullanabilirsiniz. Plastik kutu için Biber Salça Tatlı ürünümüze bakabilirsiniz.",
], [
 "Tatlı biber salçası acı istemeyen yemeklerde domates salçasının yanında ya da onun yerine kullanılır.",
 "### Tatlı biber salçası hangi yemeklere konur?",
 "Etli ve sebzeli tencere yemeklerine, pilava, çorbaya, köfte ve içli köfte harcına eklenir. Çocukların yiyeceği yemeklerde acısız renk verir.",
 "### Kahvaltıda nasıl kullanılır?",
 "Zeytinyağı, kırık ceviz ve biraz kimyonla karıştırılıp ekmeğe sürülür.",
 "### Kavanoz açıldıktan sonra nelere dikkat edilir?",
 "Salçada tuz çok az olduğu için kavanoz buzdolabında durmalı. Salçayı her seferinde kuru, tahta ya da plastik bir kaşıkla alın; üstünü ince bir zeytinyağı tabakasıyla örtmek havayla temasını keser.",
])
KAYNAK["biber-salca-tatli-kavanoz"] = [PAKET + " (tatlı kırmızı biber, çok az tuz, ~1,1 kg cam kavanoz, plastik kutuyla aynı içerik, saklama)", SALCA]

T["sivri-biber-salcasi"] = u("Sivri Biber Salçası", [
 "Sivri biber salçası, sivri biberlerden yapılan bir biber salçasıdır. Acı ve tatlı seçenekleri vardır. Biberler ayıklanıp ezilir ve buharda yoğunlaştırılır. 1 kg ve 500 g'lık gıdaya uygun plastik kutularda gönderilir.",
 "### Sivri biber salçası kırmızı biber salçasından nasıl ayrılır?",
 "Kırmızı biber salçası olgun kırmızı biberden yapılır. Sivri biber salçası sivri biberin kendine özgü, daha keskin tadını taşır.",
 "### Acı mı tatlı mı seçmeliyim?",
 "Yemeğe acılık katmak istiyorsanız acı seçeneği, yalnızca biber tadı istiyorsanız tatlı seçeneği alın.",
], [
 "Sivri biber salçası yemeklere ve kahvaltılıklara sivri biber tadı vermek için kullanılır.",
 "### Sivri biber salçası hangi yemeklerde kullanılır?",
 "Kıymalı yemeklerde, sulu sebze yemeklerinde, menemende ve soslarda kullanılır.",
 "### Sivri biber salçasıyla ezme yapılır mı?",
 "Yapılır. Ceviz, nar ekşisi ve zeytinyağıyla karıştırılarak kahvaltılık ya da meze ezmesi hazırlanır.",
 "### Açılan salça nasıl saklanır?",
 "Açtıktan sonra buzdolabında saklayın, kuru ve metal olmayan bir kaşık kullanın. Yüzeye biraz zeytinyağı gezdirmek havayla teması keser.",
])
KAYNAK["sivri-biber-salcasi"] = [PAKET + " (sivri biber, acı ve tatlı, 1 kg/500 g plastik kutu)", SALCA]

# ---------- Peynir, zeytin, turşu, süt ----------
T["dil-peyniri"] = u("Dil Peyniri", [
 "Dil peyniri, şirden mayasıyla mayalanan ve lif lif ayrılan bir peynirdir. İnek sütünden yapılır; içinde süt, şirden mayası ve az miktarda kaya tuzu bulunur. Vakumlu paketlenir.",
 "### Dil peyniri nasıl yapılır?",
 "Süt mayalanır, pıhtı kesilir ve suyu süzülerek teleme elde edilir. Teleme sıcak suda haşlanıp uzatılarak çekilir; peynire lifli yapısını veren bu çekme işlemidir. Türk Gıda Kodeksi Peynir Tebliği dil peynirini telemesi haşlanan peynirler arasında sayar.",
 "### Dil peyniri neden lif lif ayrılır?",
 "Haşlanan hamur uzatılıp katlandıkça peynir proteini aynı yönde sıralanır. Peyniri elinizle çektiğinizde bu yönde ince liflere ayrılır.",
], [
 "Dil peyniri ısıtınca eriyip uzar. Bu yüzden kahvaltının yanında tost, pide ve börekte de kullanılır.",
 "### Dil peyniri kahvaltıda nasıl sunulur?",
 "Elle lif lif ayrılarak tabağa konur, domates ve zeytinle sunulur.",
 "### Dil peyniri hangi tariflerde erir?",
 "Tost, pide, gözleme ve börek içinde erir ve uzar. Fırında makarna ve patates yemeklerinin üzerine de konur.",
 "### Açılan dil peyniri nasıl saklanır?",
 "Vakum açıldıktan sonra kurumaması için kapalı bir kapta, buzdolabında saklayın.",
])
KAYNAK["dil-peyniri"] = [PAKET + " (şirden mayası, inek sütü, süt + şirden mayası + az kaya tuzu, vakumlu)", PEYNIR + " md.4(1)(dd): dil peyniri telemesi haşlanan peynirler arasında", "Protein liflerinin çekmeyle yönlenmesi (pasta filata)" + ACIK]

T["yesil-zeytin-cekirdekli"] = u("Yeşil Zeytin Çekirdekli (Acı Suyunda)", [
 "Çekirdekli yeşil zeytin, kendi acı suyunda olgunlaştırılan bütün yeşil zeytindir. 1 litrelik kaplarda, kendi suyuyla gönderilir.",
 "### Zeytinin suyu neden acı?",
 "Taze zeytin dalından toplandığında çok acıdır. Tuzlu suda beklerken bu acılık zamanla suya geçer, zeytin yenecek hâle gelir. Bu yüzden suya acı su denir.",
 "### Zeytinin tadı nasıl hafifletilir?",
 "Daha hafif bir tat için suyunu süzün, zeytinleri temiz suda bekletin ve suyu birkaç kez değiştirin.",
], [
 "Çekirdekli yeşil zeytin kahvaltıda ve mezelerde kullanılır. Antep usulü zeytin piyazının da malzemesidir.",
 "### Antep usulü zeytin piyazı nasıl yapılır?",
 "Zeytinlerin çekirdeği çıkarılıp doğranır. Ceviz, nar ekşisi, biber salçası, zeytinyağı ve ince kıyılmış yeşillikle karıştırılır.",
 "### Açılan zeytin nasıl saklanır?",
 "Zeytinlerin kendi suyunun içinde kalmasına dikkat edin ve kabı buzdolabında saklayın.",
 "### Çekirdeksiz olanı var mı?",
 "Var. Yeşil Zeytin Çekirdeksiz (Acı Suyunda) ürünümüze bakabilirsiniz.",
])
KAYNAK["yesil-zeytin-cekirdekli"] = [PAKET + " (kendi acı suyunda, 1 litre kap, tadı hafifletme notu, çekirdeksiz ayrı ürün)", "Zeytin acılığının salamurada suya geçmesi (oleuropein)" + ACIK, "Zeytin piyazı malzemeleri: önceki onaylı metin"]

T["havuclu-tursu"] = u("Havuçlu Turşu", [
 "Havuçlu turşu, havuç, beyaz lahana, salatalık, acur ve domatesle yapılan karışık bir turşudur. Havuç ağırlıklı olduğu için rengi turuncu, dokusu çıtırdır. 3,5 litrelik kapta gönderilir.",
 "### Havuçlu turşu nasıl kurulur?",
 "Sebzeler yıkanıp doğranır, kaplara yerleştirilir ve tuzlu suyla kapatılır. Sebzeler salamurada bekledikçe ekşir ve turşuya dönüşür.",
 "### Açılan turşu nasıl saklanır?",
 "Kabı açtıktan sonra buzdolabında saklayın. Sebzelerin turşu suyunun içinde kalması çıtırlığını korur. Turşuyu temiz ve kuru bir çatalla alın.",
], [
 "Havuçlu turşu kebap ve etli yemeklerin yanında sunulur.",
 "### Havuçlu turşu hangi yemeklerin yanına yakışır?",
 "Kebap, döner, ızgara, pilav ve kuru fasulyenin yanında sunulur.",
 "### Turşu suyu içilir mi?",
 "İçilir. Suyu ayrıca bardağa alınıp yemekle birlikte içilir.",
 "### Antep turşuları da var mı?",
 "Var. Diğer turşular için Turşu koleksiyonumuza bakabilirsiniz.",
 "### Turşu kahvaltıda yenir mi?",
 "Yenir. Özellikle yumurtalı ve peynirli kahvaltılarda yanına birkaç parça konur.",
 "### Turşu çorba ya da yemekte kullanılır mı?",
 "Turşu suyu bazı ev yemeklerinde ve ezmelerde ekşilik için birkaç kaşık eklenir.",
])
KAYNAK["havuclu-tursu"] = [PAKET + " (havuç, beyaz lahana, salatalık, acur, domates; 3,5 L; kebap yanında)", "Salamura ve fermantasyon" + ACIK]

T["sut-tozu"] = u("Tam Yağlı Süt Tozu", [
 "Tam yağlı süt tozu, suyu buharlaştırılarak toz hâline getirilmiş tam yağlı süttür. Yağı ayrılmadığı için tadı tam yağlı süte yakındır. Pasta ve hamur tariflerinde kullanılır.",
 "### Süt tozu suyla nasıl karıştırılır?",
 "Tozu önce az miktarda ılık suyla macun gibi açın, sonra kalan suyu ekleyerek karıştırın. Böylece topaklanmaz.",
 "### Süt tozu nasıl saklanır?",
 "Nem çekip topaklandığı için ağzı sıkı kapanan bir kapta, kuru ve serin bir yerde saklayın. Kaşığı kuru kullanın.",
], [
 "Süt tozu kek, kurabiye, ekmek ve sütlü tatlılarda kullanılır.",
 "### Süt tozu hamura ne katar?",
 "Ekmek ve kek hamuruna eklendiğinde kabuğun daha iyi kızarmasına ve içinin yumuşak olmasına yardım eder.",
 "### Sütlü tatlılarda nasıl kullanılır?",
 "Muhallebi, sütlaç ve ev yapımı dondurmada kıvamı koyulaştırmak için birkaç kaşık eklenir.",
 "### Kahveye konur mu?",
 "Konur. Kahveye, salebe ve sıcak çikolataya süt yerine eklenebilir.",
])
KAYNAK["sut-tozu"] = [PAKET + " (suyu buharlaştırılmış tam yağlı süt, kek/kurabiye/ekmek/sütlü tatlı)", "Hamurda kızarma (laktoz, Maillard) ve kıvam" + ACIK, "Not: '1 litreye 130 g' oranı doğrulanamadığı için çıkarıldı"]

# ---------- Yöresel yemek ----------
T["occe-mucver-kizartma"] = u("Öcce", [
 "Öcce, maydanoz ve taze soğanla hazırlanan, kızartılarak pişirilen bir Antep mücveridir. İçinde un ve yumurta bulunur. Taze yapılıp soğuduktan sonra 25 adetlik kutuda gönderilir.",
 "### Öcce kabaklı mücverden nasıl ayrılır?",
 "Öccenin harcında kabak yoktur. Harcın büyük kısmı maydanoz ve taze soğandır, un ve yumurta onları bir arada tutar.",
 "### Öcce nasıl ısıtılır?",
 "Tavada ya da fırında birkaç dakika ısıtın. Mikrodalgada ısıtırsanız dışı yumuşar.",
], [
 "Öcce Gaziantep'te kahvaltıda ve meze olarak sunulur.",
 "### Öcce kahvaltıda nasıl yenir?",
 "Isıtılıp sıcak olarak, çayla birlikte kahvaltı sofrasına konur.",
 "### Öcce meze olarak neyle sunulur?",
 "Sarımsaklı yoğurtla birlikte meze tabağında sunulur.",
 "### Öcceden dürüm yapılır mı?",
 "Yapılır. Lavaşın içine öcce, domates, yeşillik ve yoğurt konup sarılır.",
 "### Öcce nasıl saklanır?",
 "Taze bir ürün olduğu için kutuyu buzdolabında saklayın ve kısa sürede tüketin.",
 "### Öcce soğuk yenir mi?",
 "Yenir, ama ısıtıldığında dışı yeniden çıtırlaşır ve yeşilliklerin kokusu belirginleşir.",
])
KAYNAK["occe-mucver-kizartma"] = [PAKET + " (maydanoz, taze soğan, un, yumurta; kızartma; 25 adet; kahvaltı ve yoğurtla meze)", "Kullanıcı cevabı 2026-12-01: patates yok. Ürün taslak kalacak"]

T["eksili-ufak-kofte"] = u("Ekşili Ufak Köfte", [
 "Ekşili ufak köfte, Gaziantep yemeği ekşili köfte için hazırlanan bulgurlu küçük köftelerdir. Yemeğin en çok emek isteyen kısmı olan köfteler hazırlanıp gönderilir, yemeği evde pişirirsiniz.",
 "### Ekşili köfte nasıl pişirilir?",
 "Parça et ve bir gece önceden ıslatılmış nohut haşlanır. Salça ve sarımsak eklenip su kaynayınca köfteler atılır. Köfteler pişince yemek limon suyuyla ekşitilir.",
 "### Köfteler pişirilene kadar nasıl saklanır?",
 "Kısa sürede pişirin. Bekleyecekse buzdolabında saklayın.",
], [
 "Ekşili ufak köfte Antep mutfağında sulu bir ana yemek olarak sofraya gelir.",
 "### Ekşili köfte nasıl servis edilir?",
 "Üzerine tereyağında kızdırılmış kuru nane gezdirilerek sıcak servis edilir.",
 "### Tarifin tamamı nerede?",
 "Adım adım tarif için Antep yemekleri tarifleri sayfamıza bakabilirsiniz.",
 "### Benzer bir ürün var mı?",
 "Var. Yoğurtlu Antep yemeği için Yuvalama ürünümüze bakabilirsiniz.",
 "### Kaç kişilik yemek çıkar?",
 "1 kg köfte bir aile tenceresi için yeterlidir. Köfteleri tencereye koyduğunuz et ve nohut miktarına göre bölebilirsiniz.",
])
KAYNAK["eksili-ufak-kofte"] = [PAKET + " (bulgurlu küçük köfte, köfteler gönderilir yemek evde pişer, tarif sayfası, Yuvalama benzer ürün)", "Pişirme (et, nohut, salça, sarımsak, limon): kulturportali.gov.tr/turkiye/gaziantep/neyenir/eksili-ufak-kofte", "Köftede kıyma olduğu önceki metinde vardı; satıcı açıklaması yalnız 'bulgurlu' diyor, kıyma yazılmadı"]

T["fistikli-sekerli-borek"] = u("Fıstıklı Şekerli Börek", [
 "Fıstıklı şekerli börek, içine Antep peyniri, çekilmiş boz fıstık ve şeker konan tatlı bir Antep böreğidir. Peynirin tuzu ile şekerin tatlılığı bir arada hissedilir. 20 adetlik paketlerde gönderilir.",
 "### Fıstıklı şekerli börek nasıl ısıtılır?",
 "Fırında ya da tavada birkaç dakika ısıtın. Isınınca peynir yumuşar ve fıstığın kokusu belirginleşir.",
 "### Boz fıstık nedir?",
 "Antep fıstığının olgunlaşmadan, kabuğu henüz açılmamışken toplanan yeşil içli hâlidir. Tatlılarda rengi ve kokusu için tercih edilir.",
], [
 "Fıstıklı şekerli börek kahvaltıda ya da tatlı olarak sunulur.",
 "### Kahvaltıda nasıl sunulur?",
 "Isıtılıp sıcak olarak, demli çayla birlikte sunulur.",
 "### Tatlı yerine ikram edilir mi?",
 "Edilir. Yemekten sonra ya da çay saatinde tatlı tabağında sunulur.",
 "### Fıstıksız şekerli börek var mı?",
 "Var. Peynirli Börek Şekerli ürünümüze bakabilirsiniz.",
 "### Börekler nasıl saklanır?",
 "Taze bir ürün olduğu için buzdolabında saklayın ve kısa sürede tüketin. Isıtmadan önce oda sıcaklığına gelmesini beklerseniz içi daha eşit ısınır.",
])
KAYNAK["fistikli-sekerli-borek"] = [PAKET + " (Antep peyniri, çekilmiş boz fıstık, şeker; 20 adet; kahvaltı ve tatlı; fıstıksız ayrı ürün)", "Boz fıstığın erken hasat edilen yeşil içli fıstık olması" + ACIK]

T["lor-boregi"] = u("Lor Böreği", [
 "Lor böreği, katları arasına lor peyniri konan bir Antep böreğidir. İç harçta lorun yanında mevsim yeşillikleri ile pul biber ve tuz gibi temel baharatlar bulunur. 20 adetlik paketlerde gönderilir.",
 "### Lor peyniri nedir?",
 "Lor, peynir yapımında ayrılan peynir altı suyunun ısıtılmasıyla elde edilen yumuşak bir peynirdir. Türk Gıda Kodeksi Peynir Tebliği loru olgunlaştırılmadan tüketilen peynir altı suyu peynirleri arasında tanımlar.",
 "### Lor böreği nasıl ısıtılır?",
 "Fırında ya da tavada birkaç dakika ısıtıp sıcak servis edin.",
], [
 "Lor böreği hafif bir börektir; kahvaltıda ve çay saatinde sunulur.",
 "### Lor böreği yanında ne sunulur?",
 "Domates, salatalık, zeytin ve ayranla sunulur.",
 "### Çay saatinde ikram edilir mi?",
 "Edilir. İkindi çayında ve misafir ağırlamada börek tabağında sunulur.",
 "### Başka börekleriniz var mı?",
 "Var. Peynirli Börek Şekerli ve Zeytinli Börek ürünlerimize bakabilirsiniz.",
 "### Lor böreği nasıl saklanır?",
 "Paketi açınca börekleri kapalı bir kaba alıp buzdolabına koyun, birkaç gün içinde yiyin. Fırında ısıtılan lor böreğinin katları yeniden çıtırlaşır.",
])
KAYNAK["lor-boregi"] = [PAKET + " (lor peyniri, 20 adet, kahvaltı ve çay saati, diğer börekler)", PEYNIR + " md.4(1)(ş): peyniraltı suyu peynirleri, olgunlaştırılmadan tüketilen lor", "Kullanıcı cevabı 2026-12-01: iç harçta mevsim yeşillikleri, pul biber, tuz gibi temel baharatlar"]

# ---------- Diğer ----------
T["asma-yapragi"] = u("Asma Yaprağı", [
 "Asma yaprağı, salamurada hazırlanmış sarmalık genç asma yapraklarıdır. 500 g'lık vakumlu pakette gönderilir. Yıkanıp tuzu alındıktan sonra zeytinyağlı ve etli sarmada kullanılır.",
 "### Salamura yaprağın tuzu nasıl alınır?",
 "Yaprakları paketten çıkarıp soğuk suda yıkayın. Sonra kaynar suya atıp 2 ila 3 dakika bekletin ve süzün. Tuzlu gelirse işlemi bir kez tekrarlayın.",
 "### Yaprak sararken hangi yüzü kullanılır?",
 "Damarlı yüzü içe gelecek şekilde yaprağı açın, sapını kesin, harcı sap tarafına koyup sarın.",
], [
 "Salamura asma yaprağı sarmanın temel malzemesidir.",
 "### Zeytinyağlı sarma nasıl yapılır?",
 "Pirinç, soğan, kuş üzümü, dolmalık fıstık ve baharatla hazırlanan iç harç yapraklara sarılır. Zeytinyağı ve suyla kısık ateşte pişirilir, soğuk servis edilir.",
 "### Etli sarma nasıl yapılır?",
 "Kıyma, pirinç ve salçalı harç yapraklara sarılır, tencerede pişirilir ve yoğurtla sıcak servis edilir.",
 "### Hazır sarma da var mı?",
 "Var. Zeytinyağlı Sarma ürünümüze bakabilirsiniz.",
])
KAYNAK["asma-yapragi"] = [PAKET + " (salamura genç asma yaprağı, 500 g vakum, yıkanıp tuzu alınır, zeytinyağlı ve etli sarma, hazır sarma ayrı ürün)", "Tuz alma ve sarma tekniği" + ACIK]

T["antep-fistik-kiracagi-sari-dokme"] = u("Antep Fıstık Kıracağı (Pirinç Döküm)", [
 "Antep fıstık kıracağı, kabuğu açılmamış fıstıkları kırmak için kullanılan pirinç (sarı) döküm bir el aletidir. Pirinç, bakır ve çinko alaşımıdır; ağır ve sağlamdır. 1 adet gönderilir.",
 "### Fıstık kıracağı nasıl kullanılır?",
 "Kabuğu açılmamış (çıtlamamış) fıstığı aletin ağzına yerleştirin ve sıkın. Kabuk ayrılır, iç kısım bütün kalır.",
 "### Pirinç kıracak nasıl temizlenir?",
 "Kuru bir bezle silin. Yıkadıysanız hemen kurulayın. Zamanla kararan yüzey pirinç parlatıcısıyla eski parlaklığına döner.",
], [
 "Fıstık kıracağı kabuklu fıstık ikramında tabağın yanına konur.",
 "### Neden kıracak gerekir?",
 "Kabuklu Antep fıstığının bir kısmı kabuğu açılmamış gelir. Bu fıstıkları elle açmak zordur; kıracak kabuğu kolayca ayırır.",
 "### Başka kabuklar kırılır mı?",
 "Küçük ve sert kabuklu kuruyemişlerde de kullanılabilir.",
 "### Hediye olarak verilir mi?",
 "Verilir. Antep fıstığı hediye kutularının yanında sık tercih edilir. Fıstık çeşitlerimiz için Antep Fıstığı Çeşitleri koleksiyonumuza bakabilirsiniz.",
])
KAYNAK["antep-fistik-kiracagi-sari-dokme"] = [PAKET + " (kabuğu açılmamış fıstık için pirinç döküm el aleti, 1 adet)", "Pirincin bakır-çinko alaşımı olması" + ACIK]

if __name__ == "__main__":
    print("SORUN:", y.kontrol(T, KAYNAK) or "yok")
    print("BENZER:", y.benzerlik(T)[:10])
    print({h: (v["pw"], v["uw"]) for h, v in T.items()})
