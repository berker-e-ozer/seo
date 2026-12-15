# C grubu: kuru meyve, bakliyat/tahıl, bal ve şekerleme, salça/peynir/zeytin/turşu, yöresel yemek, kuruluk, diğer. 2026-11-30.
# Kaynak: mevcut onaylı metin + kullanıcı bilgileri (Nazilli inciri, Malatya kayısısı, benmari ve az tuz, 1,1 kg kavanoz,
# 630 g bal, kaşar inek sütü ve 2 yıl, şirden mayası, öcce/börek/köfte içerikleri) + genel ürün bilgisi.
# Ekşili köfte pişirme: kulturportali.gov.tr/turkiye/gaziantep/neyenir/eksili-ufak-kofte (et, nohut, salça, sarımsak, limon).
# Mebrum: "Medine bölgesinde yetişen" ifadesi kaldırıldı; çeşidin Medine'de yetiştiği doğrulanamadı.
# Bilerek yok (kullanıcıya soruldu): Menengiç Kahvesi Toz, Yaprak Helva, Leblebili Yaprak Helva (içerik bilinmiyor).
import importlib.util, pathlib
d = pathlib.Path(__file__).parent
s = importlib.util.spec_from_file_location("o", d / "derin-metin-ortak.py"); o = importlib.util.module_from_spec(s); s.loader.exec_module(o)
u = o.urun
C = {}

# ---------- Kuru meyve ----------
C["incir-naturel"] = u("İncir Naturel", [
 "İncir naturel, **Aydın'ın Nazilli ilçesinin köylerinden** gelen kuru incirdir. Büyük Menderes havzası, Türkiye'de kuru incirin en çok yetiştiği bölgedir.",
 "### Ağaçta Olgunlaşma ve Toplama",
 "İncirler yaz sonunda ağaçta olgunlaşıp kendiliğinden yere düşer. Yerden toplanan incirler sergilere serilir.",
 "### Güneşte Kurutma",
 "Sergilerde güneşte birkaç gün kurutulan incirler ara ara çevrilir. Kuruyan incirin kabuğu koyulaşır, içi yumuşak kalır.",
 "### Seçme ve Paketleme",
 "Kuru incirler boyutuna ve kalitesine göre seçilir, **ahşap tabaklara defne yapraklarıyla** dizilerek paketlenir."], [
 "Naturel kuru incir, kahvaltıda, tatlılarda ve atıştırmalık olarak kullanılır.",
 "### Kahvaltıda",
 "Beyaz peynir, ceviz ve tahinle birlikte kahvaltı tabağında sunulur.",
 "### İncir Tatlısında",
 "Suda yumuşatılır, şekerle pişirilip içine ceviz konarak sütlü ya da şerbetli incir tatlısı yapılır.",
 "### Komposto ve Hoşafta",
 "Diğer kuru meyvelerle birlikte kaynatılarak hoşaf yapılır.",
 "### Atıştırmalık Olarak",
 "Tek başına ya da kuruyemişle gün içinde yenir.",
 "Naturel incir, defne yapraklı ahşap tabakta gönderilen Nazilli kuru inciridir."])

C["kayisi-sari-klasik"] = u("Kayısı Sarı Klasik", [
 "Kayısı sarı klasik, **Malatya** kayısısının kükürtle sarartılmış kurusudur. Malatya, dünyada kuru kayısı üretiminin merkezlerinden biridir. Kükürtleme, kayısının kururken kararmasını önler ve parlak turuncu rengini korur.",
 "### Toplama",
 "Kayısılar yaz başında ağaçta olgunlaşınca toplanır.",
 "### Kükürtleme",
 "Toplanan kayısılar kapalı odalarda kükürt dumanına tutulur. Bu işlem meyvenin renginin bozulmasını önler.",
 "### Güneşte Kurutma",
 "Kayısılar sergilerde güneşte kurutulur, ardından boyutuna göre seçilerek paketlenir. Kükürtsüz, güneşte kendi hâlinde kurutulan kayısı ayrı bir üründür (günkurusu)."], [
 "Sarı kayısı, parlak rengi ve yumuşak dokusuyla atıştırmalık olarak ve tatlılarda kullanılır.",
 "### Atıştırmalık Olarak",
 "Tek başına ya da ceviz, fındıkla birlikte yenir.",
 "### Kayısı Tatlısında",
 "Suda yumuşatılıp şekerle pişirilir, içine ceviz ya da kaymak konarak kayısı tatlısı yapılır.",
 "### Komposto ve Hoşafta",
 "Suda kaynatılarak hoşaf ve komposto hazırlanır.",
 "### Kahvaltı ve Pastalarda",
 "Doğranarak yulaf, granola, kek ve kurabiyelere eklenir.",
 "Sarı kayısı, kükürtle sarartıldığı için parlak turuncu rengini koruyan Malatya kayısısıdır."])

C["cir-kayisi"] = u("Çir Kayısı", [
 "Çir, kayısının **çekirdeği çıkarılıp ikiye bölünerek güneşte kurutulmuş** hâlidir. Bütün kurutulan kayısıdan farkı, ince ve yassı yapısıdır; bu yüzden daha çabuk kurur ve suda daha çabuk yumuşar.",
 "### Toplama ve Bölme",
 "Olgunlaşan kayısılar toplanır, ikiye bölünerek çekirdekleri çıkarılır.",
 "### Güneşte Kurutma",
 "Bölünen kayısılar kesik yüzleri yukarı bakacak şekilde sergilere dizilir ve güneşte kurutulur. Kuruyan çirin rengi koyulaşır, tadı yoğunlaşır.",
 "### Ayıklama",
 "Kuruyan çirler ayıklanarak paketlenir."], [
 "Çir kayısı, özellikle hoşaf ve kompostoda tercih edilen ince bir kuru kayısıdır.",
 "### Hoşafta",
 "Bir gece suda bekletilir, aynı suyla kaynatılıp şekerle tatlandırılarak hoşaf yapılır.",
 "### Kompostoda",
 "Kuru üzüm, erik ve elma kurusuyla karıştırılarak komposto hazırlanır.",
 "### Atıştırmalık Olarak",
 "Tek başına ya da kuruyemişle yenir.",
 "### Tatlı ve Reçellerde",
 "Suda yumuşatılıp kayısı reçeli, marmelat ve tatlı soslarında kullanılır.",
 "Çir kayısı, ikiye bölünüp güneşte kurutulmuş ince bir kuru kayısıdır."])

C["hurma-medine-mebrum-kucuk"] = u("Hurma Medine Mebrum Küçük", [
 "Mebrum, Türkiye'de **Medine hurması** adıyla bilinen, ince kabuklu, uzunca taneli ve kahverengi-kırmızı renkli bir hurma çeşididir. Bu ürün Mebrum hurmasının **küçük taneli** olanıdır; tadı ve dokusu iri Mebrum ile aynıdır.",
 "### Hasat",
 "Hurmalar palmiye ağacında salkım hâlinde olgunlaşır ve olgunluğa erdiğinde salkımlarla toplanır.",
 "### Ayıklama ve Boylama",
 "Toplanan hurmalar ayıklanır, ardından tane büyüklüğüne göre ayrılır. Küçük taneler bu ürünü oluşturur.",
 "### Paketleme",
 "Hurmalar şeker şurubu ya da koruyucu eklenmeden paketlenir."], [
 "Küçük Mebrum hurması, iri Mebrum ile aynı tadı daha küçük tanede sunar.",
 "### Atıştırmalık Olarak",
 "Tek başına ya da ceviz, bademle birlikte yenir.",
 "### İftar ve İkramda",
 "İftar sofralarında ve kahve yanında sunulur.",
 "### Kahvaltıda",
 "Kahvaltı tabağında, tahin ya da kaymakla yenir.",
 "### Tatlı ve Smoothie'de",
 "Çekirdeği çıkarılıp doğranarak ev yapımı tatlılara ve smoothie'ye eklenir.",
 "Küçük Mebrum hurması, Medine hurması olarak bilinen Mebrum çeşidinin küçük taneli olanıdır."])

C["hurma-medjul-ozel"] = u("Hurma Medjul Özel", [
 "Medjul (Medjool), **iri, yumuşak ve etli** taneleriyle bilinen bir hurma çeşididir. Kökeni Fas'a dayanır. Tanesi diğer hurmalara göre büyük, kabuğu ince ve hafif kırışıktır; içi karamelimsi ve yumuşaktır.",
 "### Hasat",
 "Hurmalar palmiye ağacında salkımlar hâlinde olgunlaşır ve olgunlaştıkça elle toplanır.",
 "### Ayıklama ve Boylama",
 "Toplanan hurmalar ayıklanır, tane büyüklüğüne göre ayrılır; iri taneler bu ürünü oluşturur.",
 "### Paketleme",
 "Hurmalar şeker şurubu ya da koruyucu eklenmeden paketlenir. Yumuşak oldukları için serin yerde, sıcak yaz aylarında buzdolabında saklanmaları önerilir."], [
 "Medjul hurma, iri ve yumuşak tanesiyle atıştırmalık ve tatlı tariflerinde kullanılır.",
 "### Atıştırmalık Olarak",
 "Tek başına ya da çekirdeği çıkarılıp içine ceviz, badem konarak yenir.",
 "### İftar ve İkramda",
 "İftar sofralarında ve kahve yanında sunulur.",
 "### Ev Yapımı Tatlılarda",
 "Yumuşak dokusu sayesinde robottan geçirilerek şekersiz enerji topları ve tatlı tabanları yapılır.",
 "### Smoothie ve Kahvaltıda",
 "Smoothie, yulaf ve kahvaltı kaselerinde tatlandırıcı olarak kullanılır.",
 "Medjul hurma, iri ve yumuşak taneli bir hurma çeşididir."])

C["uzum-salkim"] = u("Salkım Kuru Üzüm", [
 "Salkım kuru üzüm, çekirdekli siyah üzümün **salkımından ayrılmadan** kurutulmuş hâlidir. Taneler sapında kaldığı için hem görünüşü korunur hem de ikram tabağında salkım olarak sunulabilir.",
 "### Hasat",
 "Üzüm salkımları bağda tam olgunlaştığında, şeker oranı en yüksek olduğu dönemde kesilir.",
 "### Salkımla Kurutma",
 "Kesilen salkımlar bozulmadan, sergilere serilerek ya da asılarak kurutulur. Kuruma sırasında taneler büzülür, rengi koyulaşır ve tadı yoğunlaşır.",
 "### Ayıklama ve Paketleme",
 "Kuruyan salkımlar çürük ve dağılmış tanelerden ayıklanır ve salkım hâlinde paketlenir."], [
 "Salkım kuru üzüm, ikram tabağında salkımıyla sunulan çekirdekli siyah üzümdür.",
 "### Çerez ve İkramda",
 "Salkım hâlinde kuruyemiş ve kuru meyve tabağında sunulur.",
 "### Kahvaltıda",
 "Peynir ve cevizle birlikte kahvaltı tabağına eklenir.",
 "### Hoşafta",
 "Taneleri saptan ayrılıp yıkanarak hoşaf yapılır.",
 "### Hediyede",
 "Kuru meyve sepetlerinde ve hediye kutularında kullanılır.",
 "Salkım kuru üzüm, salkımıyla kurutulup gönderilen çekirdekli siyah üzümdür."])

# ---------- Bakliyat ve tahıl ----------
C["bakla"] = u("Kuru Bakla", [
 "Kuru bakla, bakla bitkisinin (Vicia faba) **olgunlaşıp kurutulmuş tanesidir**. Taze bakla kabuğuyla sebze olarak pişirilir; kuru bakla ise tanenin tarlada tam olgunlaşıp kurumasıyla elde edilir.",
 "### Tarlada Olgunlaşma",
 "Bakla bitkisi kabukları kararıp kuruyana kadar tarlada bırakılır.",
 "### Harman",
 "Kuruyan bitkiler biçilir ve harmanlanarak taneler kabuklarından ayrılır.",
 "### Ayıklama ve Paketleme",
 "Taneler toz, taş ve kırık tanelerden ayıklanıp paketlenir. Sert bir bakliyat olduğu için pişirmeden önce bir gece suda bekletilmesi önerilir."], [
 "Kuru bakla, Ege ve Akdeniz mutfağında özellikle fava ve zeytinyağlı yemeklerde kullanılır.",
 "### Favada",
 "Bir gece suda bekletilir, soğanla birlikte yumuşayana kadar haşlanır. Zeytinyağı ve limonla ezilip soğutularak fava yapılır; üstüne dereotu serpilir.",
 "### Zeytinyağlı Yemeklerde",
 "Haşlanıp soğan, havuç ve zeytinyağıyla pişirilerek zeytinyağlı kuru bakla yapılır.",
 "### Etli Yemeklerde",
 "Etle birlikte tencere yemeklerinde kullanılır.",
 "### Çorbalarda",
 "Haşlanıp ezilerek bakla çorbası yapılır.",
 "Kuru bakla, fava ve zeytinyağlıların temel malzemesidir."])

C["basmati-pirinc"] = u("Basmati Pirinç", [
 "Basmati, Hindistan ve Pakistan'da Himalaya eteklerinde yetişen **uzun ve ince taneli, kokulu** bir pirinç çeşididir. Adı Hintçede \"kokulu\" anlamına gelir. Piştiğinde taneler boyuna uzar ve birbirine yapışmaz.",
 "### Hasat ve Harman",
 "Çeltik tarlada olgunlaşınca biçilir ve harmanlanarak taneler saplarından ayrılır.",
 "### Kabuk Ayırma ve Parlatma",
 "Çeltiğin dış kabuğu ayrılır, ardından kepek tabakası alınarak beyaz pirinç elde edilir.",
 "### Seçme",
 "Kırık taneler ayıklanır; uzun taneler seçilerek paketlenir."], [
 "Basmati pirinç, tane tane pilav ve Asya yemekleri için kullanılır.",
 "### Pişirme",
 "Pirinç suyu duruncaya kadar yıkanır, 20-30 dakika suda bekletilir. 1 ölçü pirince yaklaşık 1,5 ölçü su konur, kısık ateşte pişirilip demlendirilir.",
 "### Pilav ve Garnitürde",
 "Tane tane pilav ve et, tavuk yemeklerinin yanında garnitür olarak sunulur.",
 "### Biryani ve Körilerde",
 "Biryani, köri ve Hint yemeklerinin yanında kullanılır.",
 "### Salatalarda",
 "Haşlanıp soğutularak pirinç salatası yapılır.",
 "Basmati pirinç, uzun taneli ve kokulu pilav için tercih edilen bir pirinçtir."])

C["bugday"] = u("Buğday", [
 "Buğday, **kabuğu ayrılmış bütün buğday tanesidir**. Anadolu'da en çok keşkek için kullanılır. Keşkek geleneği 2011 yılında UNESCO İnsanlığın Somut Olmayan Kültürel Mirası Temsili Listesi'ne alınmıştır.",
 "### Temizleme",
 "Hasat edilen buğday tanesi toz, taş ve yabancı tohumlardan temizlenir.",
 "### Kabuk Ayırma",
 "Taneler hafifçe nemlendirilip dövülerek ya da makinede işlenerek dış kabuğundan ayrılır. Bu işlem pişirme süresini kısaltır ve buğdayın keşkekte daha iyi dağılmasını sağlar.",
 "### Ayıklama ve Paketleme",
 "Kabuğu ayrılan buğday elenip ayıklanarak paketlenir."], [
 "Buğday, keşkek başta olmak üzere çorba ve pilavda kullanılan bütün buğday tanesidir.",
 "### Keşkekte",
 "Bir gece suda bekletilir. Etle birlikte uzun süre pişirilir, ardından tahta kaşıkla dövülerek keşkek yapılır; üstüne kızdırılmış tereyağı dökülür.",
 "### Yoğurtlu Çorbalarda",
 "Haşlanıp yoğurtlu çorbalara ve yayla çorbasına eklenir.",
 "### Buğday Pilavında",
 "Haşlanan buğday tereyağında soğanla kavrularak pilav yapılır.",
 "### Salatalarda",
 "Haşlanıp soğutularak buğday salatası hazırlanır.",
 "Buğday, keşkek, çorba ve pilavda kullanılan kabuğu ayrılmış bütün buğday tanesidir."])

C["bugday-hediklik"] = u("Buğday Hediklik", [
 "Hediklik buğday, **kabuğu soyulmamış bütün buğday tanesidir**. Haşlanarak hedik yapılır. Hedik, Anadolu'da bebeğin ilk dişi çıktığında hazırlanan ve konu komşuya dağıtılan geleneksel bir ikramdır.",
 "### Temizleme",
 "Hasat edilen buğday taneleri toz, taş ve yabancı tohumlardan temizlenir.",
 "### Ayıklama",
 "Kırık ve cılız taneler ayıklanır; dolgun ve bütün taneler seçilir.",
 "### Paketleme",
 "Kabuğu soyulmadan, bütün olarak paketlenir. Kabuklu olduğu için haşlandığında tanesi dağılmaz ve diri kalır."], [
 "Hediklik buğday, haşlanarak tane tane yenen geleneksel yemeklerde kullanılır.",
 "### Diş Hediğinde",
 "Bir gece suda bekletilip yumuşayana kadar haşlanır. Nohut, ceviz, nar ve şekerle karıştırılarak diş hediği yapılır.",
 "### Hedik İkramlarında",
 "Haşlanan buğday üzerine şeker ve tarçın serpilerek ikram edilir.",
 "### Aşurede",
 "Aşurede tanesi diri kalsın istenen tariflerde kullanılır.",
 "### Buğday Salatasında",
 "Haşlanıp soğutularak nar ekşili ve yeşillikli buğday salatası yapılır.",
 "Hediklik buğday, haşlanarak hedik ve aşure yapılan kabuklu bütün buğdaydır."])

C["bulgur-pilavlik-kepekli-tam-bugday"] = u("Bulgur Pilavlık Kepekli Tam Buğday", [
 "Bulgur, buğdayın **haşlanıp kurutulduktan sonra kırılmasıyla** yapılır. Kepekli tam buğday bulgurunda, sarı bulgurdan farklı olarak **kepek tabakası ayrılmaz**; bu yüzden rengi daha koyu, tadı daha belirgindir.",
 "### Haşlama",
 "Temizlenen buğday büyük kazanlarda tanenin içine kadar pişene dek haşlanır.",
 "### Kurutma",
 "Haşlanan buğday serilerek kurutulur.",
 "### Kırma ve Eleme",
 "Kuruyan buğday, kepeği ayrılmadan iri kırılır ve elenerek pilavlık boyda taneler ayrılır."], [
 "Kepekli bulgur, koyu renkli ve tane tane bir pilav isteyenler için kullanılır.",
 "### Pilavda",
 "Tereyağında soğan ve isteğe göre domates ya da biber salçasıyla kavrulur, 1 ölçü bulgura 2 ölçü sıcak su eklenerek pişirilir ve demlendirilir. Kepekli olduğu için sarı bulgura göre biraz daha uzun pişer.",
 "### Salatalarda",
 "Haşlanıp soğutularak yeşillikli ve nar ekşili salatalarda kullanılır.",
 "### Dolma İçinde",
 "Biber ve kabak dolmasının içinde pirinç yerine kullanılabilir.",
 "### Çorbalarda",
 "Sebze ve yoğurtlu çorbalara eklenir.",
 "Kepekli bulgur, tam buğdaydan yapılan koyu renkli pilavlık bulgurdur."])

C["kinoa"] = u("Kinoa", [
 "Kinoa, Güney Amerika'da And Dağları'nda yetişen bir bitkinin **küçük tohumlarıdır**. Tahıl olmasa da tahıl gibi pişirilip kullanılır. Tohumların dış yüzeyinde acımsı tat veren doğal bir tabaka bulunur.",
 "### Hasat ve Harman",
 "Bitkinin tohum başakları olgunlaşınca biçilir, kurutulur ve harmanlanarak tohumlar ayrılır.",
 "### Yıkama ve Temizleme",
 "Tohumların yüzeyindeki acımsı tabaka yıkama ve sürtme ile büyük ölçüde giderilir.",
 "### Kurutma ve Paketleme",
 "Temizlenen tohumlar kurutularak paketlenir. Kalan acılığı gidermek için pişirmeden önce soğuk suda iyice yıkanması önerilir."], [
 "Kinoa, bulgur ve pirinç yerine pilav, salata ve garnitürde kullanılır.",
 "### Pişirme",
 "Süzgeçte soğuk suyla iyice yıkanır. 1 ölçü kinoaya 2 ölçü su konur, kısık ateşte yaklaşık 15 dakika pişirilip demlendirilir.",
 "### Salatada",
 "Haşlanıp soğutulduktan sonra sebze, yeşillik ve limonlu sosla salata yapılır.",
 "### Pilav ve Garnitürde",
 "Et, tavuk ve sebze yemeklerinin yanında pilav olarak sunulur.",
 "### Kahvaltı ve Çorbada",
 "Sütle pişirilerek kahvaltılık lapa yapılır ya da çorbalara eklenir.",
 "Kinoa, haşlanıp salata ve pilavda kullanılan küçük tanelerdir."])

C["sehriyeli-bulgur"] = u("Şehriyeli Bulgur", [
 "Şehriyeli bulgur, pilavlık bulgurun **kavrulmuş arpa şehriye ile karıştırılmış** hâlidir. Şehriyeli bulgur pilavı için gereken iki malzeme hazır olarak bir arada gelir.",
 "### Bulgurun Hazırlanması",
 "Buğday haşlanır, kurutulur ve pilavlık boyda kırılıp elenir.",
 "### Şehriyenin Kavrulması",
 "Arpa şehriye kızarıp rengi koyulaşana kadar kavrulur. Kavrulmuş şehriye pilava hem renk hem tat verir.",
 "### Karıştırma ve Paketleme",
 "Bulgur ve kavrulmuş şehriye karıştırılarak paketlenir. Şehriye önceden kavrulduğu için pişirme sırasında ayrıca kavurmaya gerek kalmaz."], [
 "Şehriyeli bulgur, en çok bulgur pilavında ve yemek yanında kullanılır.",
 "### Pilavda",
 "Tereyağında soğanla birlikte birkaç dakika çevrilir, isteğe göre salça eklenir. 1 ölçü bulgura 2 ölçü sıcak su konup kısık ateşte pişirilir ve demlendirilir.",
 "### Etli Yemeklerin Yanında",
 "Kuru fasulye, et sote ve tavuk yemeklerinin yanında sunulur.",
 "### Sebzeli Pilavda",
 "Biber, domates ve nohut eklenerek sebzeli bulgur pilavı yapılır.",
 "### Dolma ve Sarmada",
 "Pratik dolma içlerinde pirinç yerine kullanılabilir.",
 "Şehriyeli bulgur, pilav için şehriyesi hazır karıştırılmış bulgurdur."])

# ---------- Bal ve şekerleme ----------
C["corek-otu-bali"] = u("Çörek Otu Balı", [
 "Çörek otu balı, kovanları **çörek otu tarlalarına** yerleştirilen arıların, çörek otu çiçeklerinden topladığı nektarla yaptığı baldır. İçine çörek otu tohumu eklenmez; koyu rengi ve kendine özgü tadı çiçekten gelir.",
 "### Kovanların Tarlaya Taşınması",
 "Çörek otu çiçek açtığında kovanlar tarlaların yanına yerleştirilir. Arılar bu dönemde nektarı ağırlıklı olarak çörek otu çiçeklerinden toplar.",
 "### Olgunlaşma ve Hasat",
 "Arılar nektarı petekte olgunlaştırıp gözleri mumla kapatır. Olgunlaşan petekler kovandan alınır.",
 "### Süzme ve Kavanozlama",
 "Peteklerin mum kapakları açılır, bal süzülerek ayrılır ve 630 g'lık kavanozlara doldurulur."], [
 "Çörek otu balı, kahvaltıda ve tatlandırmada kullanılan, tadı belirgin bir baldır.",
 "### Kahvaltıda",
 "Ekmeğe sürülür, tereyağı ya da kaymakla yenir.",
 "### Tatlandırmada",
 "Yoğurda, ılık çaya ve sütlü içeceklere eklenir.",
 "### Tahinle",
 "Tahinle karıştırılarak kahvaltılık tahin-bal yapılır.",
 "### Kristalleşme",
 "Bal zamanla kristalleşebilir; bu doğaldır. Kavanoz ılık suda bekletilerek yeniden akışkan hâle getirilir.",
 "Çörek otu balı, arıların çörek otu çiçeğinden yaptığı, tadı belirgin bir baldır."])

C["suzme-cicek-bali"] = u("Süzme Çiçek Balı", [
 "Süzme çiçek balı, arıların çeşitli kır çiçeklerinden topladığı nektarla yaptığı **yerli** baldır. Tek bir bitkiye bağlı olmadığı için tadı ve rengi, arıların o mevsim ziyaret ettiği çiçeklere göre küçük farklar gösterir.",
 "### Nektar ve Olgunlaşma",
 "Arılar çiçeklerden topladıkları nektarı petekte olgunlaştırır, nemini düşürür ve gözleri mumla kapatır.",
 "### Hasat",
 "Mumla kapanmış, olgunlaşmış petekler kovandan alınır.",
 "### Süzme ve Kavanozlama",
 "Peteklerin mum kapakları açılır, bal petekten süzülerek ayrılır ve 630 g'lık kavanozlara doldurulur."], [
 "Süzme çiçek balı, kahvaltıda ve tatlandırmada kullanılan yerli baldır.",
 "### Kahvaltıda",
 "Ekmeğe sürülür, tereyağı ve kaymakla yenir.",
 "### Tatlandırmada",
 "Yoğurda, ılık çaya, sütlü içeceklere ve salata soslarına eklenir.",
 "### Tatlı Tariflerinde",
 "Kek, kurabiye ve granola tariflerinde şekerin bir kısmının yerine kullanılır.",
 "### Kristalleşme",
 "Bal zamanla kristalleşebilir; bu doğaldır. Kavanoz ılık suda bekletilerek yeniden akışkan hâle getirilir.",
 "Süzme çiçek balı, kır çiçeklerinden yapılan, kahvaltı ve tatlandırmada kullanılan yerli baldır."])

C["kizamik-sekeri"] = u("Kızamık Şekeri", [
 "Kızamık şekeri, halk arasında **lohusa şekeri** olarak da bilinen, kırmızı renkli, sert kalıp şekerdir. İçinde baharat bulunur ve suda eritilerek geleneksel lohusa şerbeti yapılır.",
 "### Şurubun Pişirilmesi",
 "Şeker, baharatlarla birlikte kaynatılarak koyu bir şurup hâline getirilir.",
 "### Renk Verme",
 "Şuruba kızamık şekerinin bilinen kırmızı rengi verilir.",
 "### Kalıplama",
 "Pişen şurup kalıplara dökülür ve soğuyarak sertleşir. Sertleşen şeker kalıplardan çıkarılıp paketlenir."], [
 "Kızamık şekeri, suda eritilerek geleneksel lohusa şerbeti yapılır.",
 "### Lohusa Şerbetinde",
 "Kızamık şekeri su ve isteğe göre ek şekerle kaynatılır. Çubuk tarçın ve karanfil eklenerek pişirilir, sıcak ya da soğuk ikram edilir.",
 "### Doğum Ziyaretlerinde",
 "Lohusa ziyaretlerinde, mevlitlerde ve bebek karşılamalarında şerbet olarak ikram edilir.",
 "### Kış Aylarında",
 "Sıcak olarak, tarçınlı bir kış içeceği gibi içilir.",
 "### Saklama",
 "Nem çekmemesi için ağzı kapalı kapta, kuru yerde saklanır.",
 "Kızamık şekeri, lohusa şerbeti yapımında kullanılan geleneksel bir şekerdir."])

C["leblebi-sekeri"] = u("Leblebi Şekeri", [
 "Leblebi şekeri, **leblebinin şeker şurubuyla kat kat kaplanmasıyla** yapılan bir draje şekerlemedir. Dışı sert ve beyaz bir şeker kabuğu, içi çıtır leblebidir. Badem şekerinin leblebili hâli gibi düşünülebilir.",
 "### Leblebinin Hazırlanması",
 "Kavrulmuş leblebiler elenip kırık tanelerden ayıklanır; kaplamaya bütün taneler alınır.",
 "### Şekerle Kaplama",
 "Leblebiler dönen kazanlara konur. Üzerlerine şeker şurubu azar azar dökülür; leblebiler döndükçe şurup eşit şekilde yayılır ve kurur. İşlem kat kat tekrarlanarak sert şeker kabuğu oluşturulur.",
 "### Kurutma ve Paketleme",
 "Kaplanan şekerler kurutulup paketlenir."], [
 "Leblebi şekeri, bayram ve misafir ikramlarında sunulan geleneksel bir şekerlemedir.",
 "### Bayram İkramında",
 "Bayram ziyaretlerinde şekerlikte sunulur.",
 "### Düğün ve Nişanlarda",
 "Nikah şekeri ve tül keselerde ikram olarak kullanılır.",
 "### Çay ve Kahve Yanında",
 "Kahve ve çay yanında birkaç tane ikram edilir.",
 "### Çerez Tabağında",
 "Kuruyemiş tabağına renk katmak için eklenir.",
 "Leblebi şekeri, şekerle kaplanmış çıtır leblebidir."])

# ---------- Salça, peynir, zeytin, turşu ----------
def salca(ad, tur, plastik):
    return u(ad, [
     f"{tur.capitalize()} biber salçası, **yaz aylarında toplanan {tur} kırmızı biberlerden** yapılır. Bu ürün yaklaşık 1,1 kg'lık cam kavanozda gönderilir; içerik {plastik} ile aynıdır.",
     "### Biberlerin Hazırlanması",
     "Biberler yıkanır, sapları ve çekirdekleri ayıklanır, ardından çekilerek ezme hâline getirilir.",
     "### Benmari Usulüyle Koyulaştırma",
     "Salçalarımızın hepsinde olduğu gibi ezme **benmari usulüyle**, yani su banyosunda koyulaştırılır. Salça doğrudan ateş görmediği için dibi tutmaz ve yanık tadı almaz. **Çok az tuz** kullanılır.",
     "### Kavanozlama",
     "Koyulaşan salça cam kavanozlara doldurulur."], [
     f"{tur.capitalize()} biber salçası, yemeklere renk ve biber tadı vermek için kullanılır.",
     "### Tencere Yemeklerinde",
     "Sebze ve et yemeklerine, kuru fasulye ve nohut yemeğine eklenir.",
     "### Kıymalı Harçlarda",
     "Lahmacun, içli köfte, çiğ köfte ve kıymalı börek harcında kullanılır.",
     "### Kahvaltıda",
     "Zeytinyağıyla karıştırılıp ekmeğe sürülür ya da menemene eklenir.",
     "### Saklama",
     "Az tuzlu olduğu için açıldıktan sonra buzdolabında saklanır, kuru ve metal olmayan kaşık kullanılır. Yüzeye biraz zeytinyağı gezdirmek havayla teması keser.",
     f"{tur.capitalize()} biber salçası, cam kavanozda gönderilen, benmari usulüyle yapılmış az tuzlu bir salçadır."])
C["biber-salca-aci-kavanoz"] = salca("Biber Salça Acı (Cam Kavanoz)", "acı", "plastik kutuda satılan acı biber salçası")
C["biber-salca-tatli-kavanoz"] = salca("Biber Salça Tatlı (Cam Kavanoz)", "tatlı", "plastik kutuda satılan tatlı biber salçası")

C["sivri-biber-salcasi"] = u("Sivri Biber Salçası", [
 "Sivri biber salçası, **sivri biberlerden** yapılan bir biber salçasıdır. Acı ve tatlı seçenekleri vardır. Kırmızı biber salçasından farklı olarak sivri biberin kendine özgü, daha taze ve keskin tadını taşır.",
 "### Biberlerin Hazırlanması",
 "Sivri biberler yıkanır, sapları ayıklanır ve ezilerek çekilir.",
 "### Benmari Usulüyle Koyulaştırma",
 "Salçalarımızın hepsi gibi ezme **benmari usulüyle** (su banyosunda) koyulaştırılır. Salça doğrudan ateş görmediği için dibi tutmaz ve yanık tadı almaz.",
 "### Paketleme",
 "Koyulaşan salça 1 kg ve 500 g'lık gıdaya uygun plastik kutulara doldurulur."], [
 "Sivri biber salçası, yemeklere sivri biberin tadını vermek için kullanılır.",
 "### Yemeklerde",
 "Kıymalı yemeklere, sulu yemeklere, sebze yemeklerine ve soslara eklenir.",
 "### Kahvaltıda",
 "Zeytinyağıyla karıştırılarak ekmeğe sürülür ya da menemen ve yumurtaya eklenir.",
 "### Ezme ve Mezelerde",
 "Ceviz, nar ekşisi ve zeytinyağıyla karıştırılarak acı ezme ya da biberli meze yapılır.",
 "### Saklama",
 "Açıldıktan sonra buzdolabında saklanır; yüzeye biraz zeytinyağı gezdirmek havayla teması keser.",
 "Sivri biber salçası, acı ve tatlı seçenekleriyle sivri biberin tadını taşıyan bir salçadır."])

C["dil-peyniri"] = u("Dil Peyniri", [
 "Dil peyniri, **inek sütünden** yapılan, haşlanıp çekilerek **lif lif ayrılan** bir peynirdir. İçinde süt, **şirden mayası** (gerçek peynir mayası) ve az miktarda kaya tuzu bulunur.",
 "### Mayalama ve Telemenin Hazırlanması",
 "Süt, şirden mayasıyla mayalanır. Pıhtılaşan süt kesilir ve suyu süzülerek peynir hamuru (teleme) elde edilir.",
 "### Haşlama ve Çekme",
 "Teleme sıcak suda haşlanarak yumuşatılır. Yumuşayan hamur uzatılıp katlanarak çekilir; bu işlem peynire lifli yapısını verir.",
 "### Şekillendirme ve Paketleme",
 "Çekilen peynir şekillendirilir, az kaya tuzuyla tuzlanır ve soğutulduktan sonra vakumlu paketlenir."], [
 "Dil peyniri, lif lif ayrılan yapısı ve ısıtınca uzaması sayesinde hem kahvaltıda hem pişirmede kullanılır.",
 "### Kahvaltıda",
 "Lif lif ayrılarak kahvaltı tabağında sunulur.",
 "### Tost ve Pide'de",
 "Tost, pide ve lahmacun üstünde eriyerek uzar.",
 "### Börek ve Gözlemede",
 "Börek, gözleme ve poğaça içinde kullanılır.",
 "### Fırın Yemeklerinde",
 "Makarna, patates ve sebze graten yemeklerinin üzerine konur.",
 "### Saklama",
 "Açıldıktan sonra buzdolabında, kurumaması için kapalı kapta saklanır.",
 "Dil peyniri, lif lif ayrılan ve ısıtınca uzayan bir peynirdir."])

C["eski-kasar-peyniri-2-yillik"] = u("Eski Kaşar Peyniri (2 Yıllık)", [
 "Eski kaşar, kaşar peynirinin uzun süre bekletilerek olgunlaştırılmış hâlidir. Bu kaşar **inek sütünden** yapılır ve **2 yıl bekletilir**. Diğer eski kaşarımızdan daha uzun olgunlaştığı için tadı daha yoğun, dokusu daha serttir.",
 "### Mayalama ve Haşlama",
 "Süt mayalanır, pıhtı kesilip suyu süzülerek teleme elde edilir. Teleme sıcak suda haşlanıp yoğrularak kaşar hamuru yapılır.",
 "### Kalıplama ve Tuzlama",
 "Kaşar hamuru kalıplara basılır ve tuzlanır.",
 "### Uzun Olgunlaştırma",
 "Kalıplar serin ve nem dengesi korunan ortamda **2 yıl** bekletilir. Bu süre boyunca peynir suyunu kaybeder, sertleşir ve tadı keskinleşir."], [
 "2 yıllık eski kaşar, yoğun tadı nedeniyle az miktarla bile belirgin bir lezzet verir.",
 "### Kahvaltıda",
 "İnce dilimlenerek kahvaltı tabağında sunulur.",
 "### Peynir Tabağında",
 "Ceviz, üzüm, incir ve balla birlikte peynir tabağında yer alır.",
 "### Rendelenerek",
 "Sert dokusu sayesinde rendelenerek makarna, fırın yemekleri ve çorbaların üzerine serpilir.",
 "### Saklama",
 "Buzdolabında, kurumaması için streç film ya da kâğıda sarılı olarak saklanır.",
 "2 yıllık eski kaşar, inek sütünden yapılan, uzun bekletilmiş, tadı yoğun bir kaşardır."])

C["yesil-zeytin-cekirdekli"] = u("Yeşil Zeytin Çekirdekli (Acı Suyunda)", [
 "Çekirdekli yeşil zeytin, **kendi acı suyunda** olgunlaştırılan bütün yeşil zeytindir. Taze zeytin dalından toplandığında çok acıdır; bu acılık salamurada uzun süre bekletilerek giderilir.",
 "### Hasat",
 "Zeytinler henüz yeşil ve sertken dalından toplanır.",
 "### Salamurada Olgunlaştırma",
 "Toplanan zeytinler yıkanır ve tuzlu suda (salamura) bekletilir. Zaman içinde zeytinin acılığı suya geçer ve zeytin yenecek hâle gelir. Su, zeytinin acılığını taşıdığı için **acı su** olarak adlandırılır.",
 "### Kaplara Doldurma",
 "Çekirdekleri çıkarılmadan, bütün olarak kendi acı suyuyla 1 litrelik kaplara doldurulur."], [
 "Çekirdekli yeşil zeytin, kahvaltıda ve mezelerde kullanılır.",
 "### Kahvaltıda",
 "Kahvaltı tabağında doğrudan sunulur.",
 "### Zeytin Piyazında",
 "Çekirdeği çıkarılıp doğranarak ceviz, nar ekşisi, salça ve yeşillikle Antep usulü zeytin piyazı yapılır.",
 "### Meze ve Salatada",
 "Salatalara ve meze tabaklarına eklenir.",
 "### Tadını Hafifletmek İçin",
 "Daha hafif bir tat için suyu süzülür, zeytinler birkaç kez temiz suda bekletilip su değiştirilir.",
 "Çekirdekli yeşil zeytin, kendi acı suyunda gönderilen bütün yeşil zeytindir."])

C["havuclu-tursu"] = u("Havuçlu Turşu", [
 "Havuçlu turşu, **havuç, beyaz lahana, salatalık, acur ve domatesle** yapılan karışık bir turşudur. Havuç ağırlıklı olduğu için rengi turuncu, dokusu çıtırdır.",
 "### Sebzelerin Hazırlanması",
 "Sebzeler yıkanır, havuç ve lahana doğranır, salatalık ve acur uygun boyda kesilir.",
 "### Salamura",
 "Doğranan sebzeler kaplara yerleştirilir ve tuzlu suyla (salamura) kapatılır.",
 "### Fermantasyon",
 "Sebzeler salamurada bekledikçe ekşir ve turşuya dönüşür. Bu sürede sebzeler çıtırlığını korurken turşu suyu da tadını alır. Turşu 3,5 litrelik kaplarda gönderilir."], [
 "Havuçlu turşu, kebap ve etli yemeklerin yanında sunulan karışık bir turşudur.",
 "### Kebap ve Etli Yemeklerde",
 "Kebap, döner ve ızgara yanında sunulur.",
 "### Pilav ve Kuru Fasulye Yanında",
 "Pilav, kuru fasulye ve nohut yemeğinin yanında yenir.",
 "### Turşu Suyu",
 "Suyu ayrıca bardakta içilir.",
 "### Saklama",
 "Kap açıldıktan sonra buzdolabında saklanır; sebzelerin turşu suyunun içinde kalması tazeliğini korur.",
 "Havuçlu turşu, havuç ağırlıklı, çıtır bir karışık turşudur."])

C["sut-tozu"] = u("Tam Yağlı Süt Tozu", [
 "Tam yağlı süt tozu, **suyu buharlaştırılarak toz hâline getirilmiş tam yağlı süttür**. Yağı alınmadığı için tadı ve kıvamı tam yağlı süte yakındır.",
 "### Sütün Hazırlanması",
 "Süt pastörize edilir ve yağı ayrılmadan kullanılır.",
 "### Koyulaştırma",
 "Süt, suyunun bir kısmı buharlaştırılarak koyulaştırılır.",
 "### Kurutma",
 "Koyulaşan süt sıcak hava ile kurutulur ve ince bir toz elde edilir. Toz soğutularak paketlenir. Nem çektiği için ağzı kapalı kapta, kuru yerde saklanmalıdır."], [
 "Süt tozu, uzun saklanması ve tariflerde ölçülü kullanımı sayesinde mutfakta pratik bir malzemedir.",
 "### Kek, Kurabiye ve Ekmekte",
 "Hamura eklendiğinde yumuşak doku ve daha iyi kızarma sağlar.",
 "### Sütlü Tatlılarda",
 "Muhallebi, sütlaç ve ev yapımı dondurmada kıvam artırmak için kullanılır.",
 "### Süt Olarak",
 "Yaklaşık 1 litre suya 130 g süt tozu karıştırılarak tam yağlı süt elde edilir.",
 "### Kahve ve Sıcak İçeceklerde",
 "Kahve, salep ve sıcak çikolataya krema yerine eklenir.",
 "Tam yağlı süt tozu, uzun saklanabilen ve tariflerde pratik kullanılan bir süt ürünüdür."])

# ---------- Yöresel yemek ----------
C["occe-mucver-kizartma"] = u("Öcce", [
 "Öcce (ökçe), Gaziantep mutfağının **otlu mücveridir**. Kabaklı mücverden farklı olarak kabak içermez; harcın temelini yeşillikler oluşturur. Bizim öccemiz **maydanoz, taze soğan, un ve yumurtayla** hazırlanır.",
 "### Harcın Hazırlanması",
 "Maydanoz ve taze soğan ince kıyılır. Un ve yumurtayla karıştırılarak kaşıkla dökülebilecek kıvamda bir harç hazırlanır.",
 "### Kızartma",
 "Harç kaşıkla kızgın yağa dökülür, iki yüzü kızarana kadar çevrilerek pişirilir. Dışı kızarır, içi yumuşak kalır.",
 "### Paketleme ve Gönderim",
 "Taze yapılan öcceler **soğuduktan sonra** 25 adetlik kutularda gönderilir. Dondurulmuş gönderim yapılmaz."], [
 "Öcce, Gaziantep'te kahvaltıda ve meze olarak sunulan otlu bir mücverdir.",
 "### Isıtma",
 "Tavada ya da fırında birkaç dakika ısıtılarak servis edilir.",
 "### Kahvaltıda",
 "Sıcak olarak, çay ile birlikte kahvaltı sofrasında sunulur.",
 "### Meze Olarak",
 "Sarımsaklı yoğurtla birlikte meze tabağında yer alır.",
 "### Dürüm ve Sandviçte",
 "Lavaş ya da ekmek arasına domates, yeşillik ve yoğurtla konarak dürüm yapılır.",
 "Öcce, maydanoz ve taze soğanla hazırlanan otlu bir Antep mücveridir."])

C["eksili-ufak-kofte"] = u("Ekşili Ufak Köfte", [
 "Ekşili ufak köfte, Gaziantep'in en bilinen ev yemeklerinden biridir. Yemeğin adını veren küçük köfteler **bulgur ve kıymayla** hazırlanır. Bu üründe yemeğin en çok emek isteyen kısmı olan köfteler hazırlanıp gönderilir; yemeği evde pişirirsiniz.",
 "### Köfte Harcı",
 "İnce bulgur ve kıyma yoğrularak köfte harcı hazırlanır.",
 "### Elde Yuvarlama",
 "Harçtan nohut büyüklüğünde küçük parçalar alınır ve tek tek elde yuvarlanır.",
 "### Paketleme ve Gönderim",
 "Köfteler taze hazırlanıp 1 kg'lık paketlerde VIP kargo ile gönderilir."], [
 "Ekşili ufak köfte, köfteler hazır geldiği için evde kısa sürede pişirilir.",
 "### Pişirme",
 "Parça et ve bir gece önceden ıslatılmış nohut haşlanır. Domates ve biber salçası, sarımsak eklenir; su kaynayınca köfteler atılır ve pişirilir. Son olarak limon suyu ya da nar ekşisiyle ekşisi verilir.",
 "### Servis",
 "Üzerine tereyağında kızdırılmış nane ve pul biber gezdirilerek sıcak servis edilir.",
 "### Saklama",
 "Köfteler kısa sürede pişirilmeli ya da pişirilene kadar buzdolabında saklanmalıdır.",
 "Ekşili ufak köfte, Gaziantep mutfağının köfteli, ekşili bir yemeğidir."])

C["fistikli-sekerli-borek"] = u("Fıstıklı Şekerli Börek", [
 "Fıstıklı şekerli börek, Gaziantep'te kahvaltıda ve tatlı yerine yenen **tatlı-tuzlu** bir börektir. İçinde **Antep peyniri, çekilmiş boz fıstık ve şeker** bulunur. Peynirin tuzu, şekerin tatlılığı ve fıstığın aromasıyla dengelenir.",
 "### İç Harcın Hazırlanması",
 "Antep peyniri ufalanır, çekilmiş boz fıstık ve şekerle karıştırılır.",
 "### Hamur ve Şekillendirme",
 "Hamur açılır, iç harç konarak börekler şekillendirilir.",
 "### Fırında Pişirme ve Gönderim",
 "Börekler fırında pişirilir. Taze pişirilip **soğuduktan sonra** 20 adetlik paketlerde gönderilir. Dondurulmuş gönderim yapılmaz."], [
 "Fıstıklı şekerli börek, ısıtılarak kahvaltıda ya da tatlı olarak sunulur.",
 "### Isıtma",
 "Fırında ya da tavada birkaç dakika ısıtılır; peynir yumuşar, fıstık kokusu açılır.",
 "### Kahvaltıda",
 "Sıcak olarak, demli çay ile sunulur.",
 "### Tatlı Yerine",
 "Yemek sonrası tatlı olarak ikram edilir.",
 "### Misafir İkramında",
 "Çay saatlerinde ve misafir ağırlamada börek tabağında sunulur.",
 "Fıstıklı şekerli börek, Antep peyniri, boz fıstık ve şekerle yapılan tatlı-tuzlu bir Antep böreğidir."])

C["lor-boregi"] = u("Lor Böreği", [
 "Lor böreği, katları arasına **lor peyniri** konan bir Antep böreğidir. Lor, peynir yapımından kalan peynir altı suyunun ısıtılmasıyla elde edilen, yumuşak ve hafif bir peynirdir.",
 "### İç Harcın Hazırlanması",
 "Lor peyniri ufalanarak iç harç hazırlanır.",
 "### Hamur ve Şekillendirme",
 "Yufka katlarının arasına lor harcı yayılır ve börekler şekillendirilir.",
 "### Fırında Pişirme ve Gönderim",
 "Börekler fırında pişirilir. Taze pişirilip **soğuduktan sonra** 20 adetlik paketlerde gönderilir. Dondurulmuş gönderim yapılmaz."], [
 "Lor böreği, ısıtılarak kahvaltıda ve çay saatinde sunulur.",
 "### Isıtma",
 "Fırında ya da tavada birkaç dakika ısıtılarak sıcak servis edilir.",
 "### Kahvaltıda",
 "Sıcak olarak, demli çay ile kahvaltı sofrasında sunulur.",
 "### Çay Saatinde",
 "İkindi çayında ve misafir ağırlamada ikram edilir.",
 "### Yanında",
 "Ayran, domates, salatalık ve zeytinle birlikte sunulur.",
 "Lor böreği, lor peynirli hafif bir Antep böreğidir."])

# ---------- Kuruluk ve diğer ----------
C["asma-yapragi"] = u("Asma Yaprağı", [
 "Asma yaprağı, sarma için toplanan **genç asma yapraklarının salamurada** hazırlanmış hâlidir. Sarmalık yaprak ince, yumuşak ve damarları belirgin olmayan yapraklardan seçilir.",
 "### Toplama",
 "Yapraklar ilkbahar sonunda, asma henüz meyveye durmadan, ince ve yumuşakken toplanır.",
 "### Destelenme ve Salamura",
 "Toplanan yapraklar sapları kesilip üst üste destelenir, rulo yapılarak tuzlu suda (salamura) bekletilir. Salamura yaprağın yumuşak kalmasını ve uzun süre saklanmasını sağlar.",
 "### Vakumlu Paketleme",
 "Yapraklar 500 g'lık vakumlu paketlerde gönderilir."], [
 "Salamura asma yaprağı, sarmanın temel malzemesidir.",
 "### Hazırlık",
 "Paketten çıkan yapraklar soğuk suda yıkanır; tuzunu azaltmak için birkaç dakika kaynar sudan geçirilir.",
 "### Zeytinyağlı Sarmada",
 "Pirinç, soğan, kuş üzümü, dolmalık fıstık ve baharatlı iç harçla sarılarak zeytinyağlı sarma yapılır.",
 "### Etli Sarmada",
 "Kıyma, pirinç ve salçalı harçla sarılıp pişirilir, yoğurtla servis edilir.",
 "### Antep Usulü Sarmada",
 "Antep usulü yaprak sarmasında, sarmaların tencereye dizilmesi için de kullanılır.",
 "Salamura asma yaprağı, zeytinyağlı ve etli sarmanın temel malzemesidir."])

C["antep-fistik-kiracagi-sari-dokme"] = u("Antep Fıstık Kıracağı (Pirinç Döküm)", [
 "Antep fıstık kıracağı, **kabuğu açılmamış (çıtlamamış)** Antep fıstıklarını kırmak için kullanılan bir el aletidir. Bu ürün **pirinç (sarı) dökümdür**. Pirinç, bakır ve çinkodan oluşan, sağlam ve paslanmayan bir alaşımdır.",
 "### Döküm",
 "Eritilen pirinç kalıplara dökülerek aletin gövdesi şekillendirilir.",
 "### Temizleme ve Parlatma",
 "Kalıptan çıkan parçaların çapakları alınır, yüzeyi temizlenip parlatılır.",
 "### Kullanıma Hazırlama",
 "Alet, fıstığın ağız kısmına oturacak şekilde biçimlendirilir. Çıtlamamış fıstık, kabuk açılmadığı için elle açılamaz; kıracak bu fıstıkları kabuğu ezmeden açar."], [
 "Antep fıstık kıracağı, çıtlamamış fıstıkları açmak için kullanılır.",
 "### Kullanım",
 "Fıstık aletin ağzına yerleştirilir ve sıkılarak kabuk açılır; iç kısım zarar görmez.",
 "### Fıstık Tabağında",
 "Kabuklu fıstık ikramında, tabakta kalan çıtlamamış fıstıkları açmak için yanında bulundurulur.",
 "### Diğer Sert Kabuklarda",
 "Fındık ve küçük badem gibi sert kabukları kırmak için de kullanılabilir.",
 "### Hediyede",
 "Antep fıstığı hediye kutularıyla birlikte verilen geleneksel bir mutfak aletidir.",
 "Antep fıstık kıracağı, çıtlamamış fıstıkları açan pirinç döküm bir el aletidir."])

if __name__ == "__main__":
    for h, v in C.items(): print(f"{v['pw']:>4} {v['uw']:>4}  {v['ad']}  {' '.join(v['uyari'])}")
