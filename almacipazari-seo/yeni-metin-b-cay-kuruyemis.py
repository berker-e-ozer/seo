# B grubu: bitki çayı, çay, kahve, kuruyemiş (kuşburnu örnek dosyasında). 2026-12-01.
import importlib.util, pathlib
d = pathlib.Path(__file__).parent
s = importlib.util.spec_from_file_location("y", d / "yeni-metin-ortak.py"); y = importlib.util.module_from_spec(s); s.loader.exec_module(y)
u = y.urun
T, KAYNAK = {}, {}
PAKET = "Satıcı verisi: ürün açıklamasındaki tanım ve paket bilgisi (taslak-metinler-duz-2026-11-30.txt)"
NEVSEHIR = "Nevşehir kabak çekirdeği coğrafi işaretli üründür: aa.com.tr 'Nevşehir kabak çekirdeğinin üretimi coğrafi işaretle arttı' (3357432); ntb.org.tr basın bülteni"

T["altin-otu"] = u("Altın Otu", [
 "Altın otu, halk arasında ölmez çiçek denen Helichrysum bitkisinin kurutulmuş sarı çiçekleridir. Demet hâlinde gönderilir. Çiçekler kuruduğunda da rengini ve şeklini korur; bitki çayı olarak demlenir.",
 "### Altın otu çayı nasıl demlenir?",
 "Demetten çiçekleri ayırın ve bir bardak kaynamış suya bir tatlı kaşığı kadar koyun. Bardağın ya da demliğin üzerini kapatıp 5 ila 7 dakika bekletin, sonra süzün.",
 "### Altın otu kaynatılır mı?",
 "Kaynatmak yerine kaynamış suda demlemek yeterlidir. Çiçekler ince olduğu için kokusu suya kısa sürede geçer.",
], [
 "Altın otu çayı açık sarı renkli, hafif ve otsu tadı olan bir çaydır. Sade ya da başka bitkilerle karıştırılarak içilir.",
 "### Altın otu neyle karıştırılır?",
 "Ihlamur, adaçayı ya da kuşburnuyla birlikte demlenebilir. Kuşburnuyla karıştırıldığında çayın rengi koyulaşır ve tadına ekşilik gelir.",
 "### Soğuk içilir mi?",
 "İçilir. Demlenen çayı soğutup limon dilimi ve buzla servis edebilirsiniz.",
 "### Altın otu çayı nasıl tatlandırılır?",
 "Tadı hafif olduğu için bir tatlı kaşığı bal ya da pekmez yeterlidir.",
])
KAYNAK["altin-otu"] = [PAKET + " (Helichrysum, ölmez çiçek, kurutulmuş çiçek, bitki çayı, hafif otsu tat)", "Demleme ölçüsü ve süresi: önceki onaylı metin (derin-metin-b), genel bitki çayı demleme uygulaması"]

T["hibiskus"] = u("Hibiskus", [
 "Hibiskus, Hibiscus sabdariffa bitkisinin kurutulmuş kırmızı çiçek kaplarıdır (kaliks). Çay, çiçeğin yapraklarından değil, çiçek döküldükten sonra etlenen bu kaplardan yapılır. Mısır'da karkade adıyla bilinir.",
 "### Hibiskus çayı nasıl demlenir?",
 "Bir bardak kaynamış suya bir tatlı kaşığı hibiskus koyun ve 5 dakika demleyin. Daha uzun beklerse ekşiliği artar.",
 "### Soğuk demleme yapılır mı?",
 "Yapılır. Hibiskusu soğuk suya koyup buzdolabında birkaç saat bekletin, süzüp buz ve taze naneyle içebilirsiniz.",
], [
 "Hibiskus çayı koyu kırmızı renkli ve ekşimsi tadı olan bir çaydır. Sıcak da soğuk da içilir.",
 "### Hibiskus neyle karıştırılır?",
 "Tarçın, zencefil ya da kuşburnuyla birlikte demlenir. Elma kurusu eklemek ekşiliği yumuşatır.",
 "### Hibiskus şerbeti nasıl yapılır?",
 "Koyu demlenmiş hibiskus süzülür, şekerle birkaç dakika kaynatılıp soğutulur. Soğuk suyla açılarak içilir.",
 "### Hibiskus tatlılarda kullanılır mı?",
 "Kullanılır. Koyu demi muhallebi ve jöleye kırmızı renk ve hafif ekşilik verir.",
])
KAYNAK["hibiskus"] = [PAKET + " (Hibiscus sabdariffa, kurutulmuş kırmızı çiçek kapları, koyu kırmızı ekşimsi çay, sıcak/soğuk)", "Kaliks ve karkade adı: en.wikipedia.org/wiki/Roselle_(plant) [ansiklopedik genel bilgi, sayfa ayrıca açılmadı]; demleme ve şerbet: önceki onaylı metin"]

T["lavanta"] = u("Lavanta", [
 "Lavanta, Lavandula bitkisinin kurutulmuş çiçekleridir. Kokusu çok belirgindir, bu yüzden mutfakta ve çayda az miktarda kullanılır.",
 "### Lavanta çayı nasıl demlenir?",
 "Bir bardak sıcak suya yarım tatlı kaşığı lavanta koyun, 3 ila 5 dakika demleyip süzün. Fazla lavanta ya da uzun demleme çayın tadını acılaştırır.",
 "### Lavanta başka bitkilerle demlenir mi?",
 "Demlenir. Papatya, melisa ya da ıhlamurla karıştırıldığında lavantanın kokusu yumuşar.",
], [
 "Lavanta bitki çayı olarak demlenir ya da tatlılara bir tutam eklenir. Kokusu baskın olduğu için tariflerde ölçüyü az tutun.",
 "### Lavanta tatlılarda nasıl kullanılır?",
 "Bir tutam lavantayı şekerle havanda ezin. Bu lavantalı şekeri kurabiye, kek ve limonataya ekleyin.",
 "### Lavanta koku kesesinde kullanılır mı?",
 "Kullanılır. Kuru çiçekleri küçük bez keselere doldurup dolap ve çekmecelere koyabilirsiniz.",
 "### Lavanta nasıl saklanır?",
 "Kokusunu korumak için ağzı kapalı bir kavanozda, ışık almayan bir yerde saklayın.",
])
KAYNAK["lavanta"] = [PAKET + " (kurutulmuş lavanta çiçeği, bitki çayı, belirgin koku, tatlıda az miktar)", "Demleme ölçüsü ve kısa demleme: önceki onaylı metin; lavantalı şeker yaygın mutfak uygulaması"]

T["mor-reyhan-cayi"] = u("Mor Reyhan Çayı", [
 "Mor reyhan çayı, mor yapraklı fesleğenin kurutulmuş yaprak ve çiçeklerinden hazırlanan bir bitki çayıdır. Yemeklik mor reyhandan farkı, çay için yaprakların çiçekli uçlarla birlikte ayrılmasıdır.",
 "### Mor reyhan çayı nasıl demlenir?",
 "Bir bardak sıcak suya bir tatlı kaşığı mor reyhan koyun, 5 dakika demleyip süzün.",
 "### Demlenince rengi neden değişir?",
 "Mor yapraklar suya renk verir; çay demlendikçe mor-kırmızı bir renk alır. Limon damlattığınızda renk açılıp pembeleşir.",
], [
 "Mor reyhan çayı fesleğen kokulu bir bitki çayıdır. Sıcak içilir, soğutulunca şerbet gibi de içilir.",
 "### Mor reyhan çayından şerbet yapılır mı?",
 "Yapılır. Demlenen çayı soğutun, şeker ve limonla tatlandırıp buzla servis edin.",
 "### Mor reyhan çayı neyle karıştırılır?",
 "Nane, melisa ya da yeşil çayla birlikte demlenebilir. Naneyle karıştırıldığında yaz için ferah bir soğuk çay olur.",
 "### Limonataya eklenir mi?",
 "Eklenir. Soğumuş demi limonataya kattığınızda içecek pembe bir renk ve reyhan kokusu alır.",
])
KAYNAK["mor-reyhan-cayi"] = [PAKET + " (mor fesleğenin kurutulmuş yaprak ve çiçekleri, yemeklik hâli ayrı ürün)", "Antosiyaninin asitte pembeleşmesi (limonla renk değişimi): genel gıda kimyası, ör. en.wikipedia.org/wiki/Anthocyanin (pH'a bağlı renk) [ansiklopedik genel bilgi, sayfa ayrıca açılmadı]"]

T["turk-cayi-mayis-ozel-hasat-500-gr"] = u("Türk Çayı Mayıs Özel Hasat", [
 "Türk çayı mayıs özel hasat, Doğu Karadeniz'de yılın ilk sürgünlerinden toplanan yapraklardan yapılan siyah çaydır. Çay bitkisi kışı dinlenerek geçirir; mayısta çıkan ilk sürgünler yılın en taze yapraklarıdır. Paket 500 g'dır.",
 "### Türk çayı kaç dakika demlenir?",
 "Demliğe kişi başı bir tatlı kaşığı çay koyun, üzerine kaynar su ekleyin ve kısık ateşte 10 ila 15 dakika demleyin. Daha uzun beklerse çay acılaşır.",
 "### Demlik suyu ne zaman eklenir?",
 "Alttaki çaydanlıktaki su kaynadıktan sonra demliğe dökün. Kaynamamış su çayın rengini ve tadını tam açmaz.",
], [
 "Mayıs hasadı Türk çayı ince belli bardakta, demli ya da açık içilir.",
 "### Demli ve açık çay nasıl ayarlanır?",
 "Bardağa önce demlikten çay koyun, sonra çaydanlıktaki sıcak suyla açın. Demin oranını artırdıkça çay koyulaşır.",
 "### Türk çayı nasıl saklanır?",
 "Kokusunu korumak için ağzı sıkı kapanan, ışık almayan bir kutuda ve nemden uzak saklayın. Baharat ve kahveyle aynı dolapta durursa onların kokusunu alabilir.",
 "### Seylan çayından farkı ne?",
 "Türk çayı Doğu Karadeniz'de yetişir ve demlikte uzun demlenir. Seylan çayı Sri Lanka'dan gelir; Seylan Çayı Klasik ürünümüze bakabilirsiniz.",
])
KAYNAK["turk-cayi-mayis-ozel-hasat-500-gr"] = [PAKET + " (Doğu Karadeniz, yılın ilk sürgünleri, siyah çay, 500 g, Seylan çayı ayrı ürün)", "Demleme süresi 10-12 dk ve mayıs hasadı: siyahcay.com cay-demlemenin-puf-noktalari; hurriyet.com.tr cay-kac-dakikada-demlenir (41872106)"]

T["menengic-kahvesi-macun"] = u("Menengiç Kahvesi Macun", [
 "Menengiç kahvesi macun, kavrulup dövülmüş menengiçten yapılan koyu kıvamlı bir kahve macunudur. Menengiç, Güneydoğu Anadolu'da yabani yetişen menengiç ağacının küçük meyvesidir; adında kahve geçse de kahve çekirdeği içermez. Macun 630 g'lık kavanozda gönderilir.",
 "### Menengiç kahvesi nasıl pişirilir?",
 "Bir fincan süt için bir tatlı kaşığı macunu cezveye koyun. Kısık ateşte sürekli karıştırarak köpürene kadar ısıtın, taşmadan ocaktan alın.",
 "### Suyla da pişirilir mi?",
 "Pişirilir. Süt yerine suyla yapılan menengiç kahvesi daha hafif olur. Sütle pişirecekseniz macunu bir miktar fazla koyabilirsiniz.",
], [
 "Menengiç kahvesi Güneydoğu'da sütle pişirilerek içilir. Kavrulmuş menengicin reçinemsi kokusu kahveye geçer.",
 "### Kavanozun üstünde yağ olması normal mi?",
 "Normaldir. Menengiç yağlı bir meyvedir, macun beklerken yağ üste çıkabilir. Kullanmadan önce kuru bir kaşıkla karıştırın.",
 "### Menengiç kahvesi neyle ikram edilir?",
 "Türk kahvesi gibi lokum, kurabiye ya da fıstıklı tatlıların yanında sunulur.",
 "### Macun nasıl saklanır?",
 "Kavanozun ağzını kapalı tutun ve serin bir yerde saklayın. Her seferinde kuru kaşık kullanın.",
])
KAYNAK["menengic-kahvesi-macun"] = [PAKET + " (kavrulup dövülmüş menengiç, koyu kıvam, sütle pişirilir, 630 g kavanoz)", "Sütle pişirme ve sütte fazla macun: haber7.com menengic-kahvesi-nedir (3483635); sofrahub.com antep-menengic-kahvesi; azotede.com antep-menengic-kahvesi (kahve çekirdeği içermez)"]

T["menengic"] = u("Menengiç", [
 "Menengiç (çitlembik), yabani menengiç ağacının (Pistacia terebinthus) kavrulmuş küçük meyvesidir. Antep fıstığıyla aynı cinsten gelir. Kavrulduğu için doğrudan çitlenerek yenir.",
 "### Menengiç nasıl yenir?",
 "Ay çekirdeği gibi dişle kırılıp içi yenir. Kabuğu ince ve kavrulduğu için çıtırdır.",
 "### Menengiç tanesinden kahve yapılır mı?",
 "Yapılır. Tane menengiç havanda dövülür ya da güçlü bir değirmende yağı çıkana kadar öğütülür; elde edilen macun sütle pişirilir. Hazır macun için Menengiç Kahvesi Macun ürünümüze bakabilirsiniz.",
], [
 "Menengiç Güneydoğu'da çay ve kahve yanında çerez olarak yenir. Kavrulmuş hâlinin kendine özgü reçinemsi bir kokusu vardır.",
 "### Antep usulü karışık çerezde menengiç var mı?",
 "Var. Menengiç leblebi, kendir ve kabak çekirdeğiyle karıştırılarak Antep usulü karışık çerez yapılır. Hazır karışım için Karışık Antep Çerezi ürünümüze bakabilirsiniz.",
 "### Menengiç nasıl saklanır?",
 "Yağlı bir meyve olduğu için ağzı kapalı bir kapta, serin ve kuru bir yerde saklayın.",
 "### Menengiç ikramda nasıl sunulur?",
 "Küçük bir kasede, çay ve kahvenin yanında kuruyemiş tabağına eklenir.",
])
KAYNAK["menengic"] = [PAKET + " (yabani menengiç ağacının kavrulmuş meyvesi, çitlenerek yenir, macun ve Antep çerezi ayrı ürün)", "Pistacia terebinthus ve Pistacia cinsi: en.wikipedia.org/wiki/Pistacia_terebinthus [ansiklopedik genel bilgi, sayfa ayrıca açılmadı]", "Kavrulup dövülerek kahve yapımı: azotede.com antep-menengic-kahvesi"]

T["kabak-cekirdegi-cig"] = u("Kabak Çekirdeği Çiğ", [
 "Kabak çekirdeği çiğ, Nevşehir'den getirilen, kavrulmamış ve tuzlanmamış kabuklu kabak çekirdeğidir. Nevşehir kabak çekirdeği coğrafi işaretle tescilli bir üründür. Koruyucu ya da katkı maddesi kullanmıyoruz.",
 "### Çiğ kabak çekirdeği evde nasıl kavrulur?",
 "Tuzlu isterseniz çekirdekleri tuzlu suda kısa süre bekletip süzün. Fırın tepsisine tek kat serin, orta ısıda ara ara karıştırarak kabuklar hafif renk alana kadar kavurun.",
 "### Tavada kavurulur mu?",
 "Kavrulur. Az miktarı yağsız tavada kısık ateşte sürekli karıştırarak birkaç dakikada kavurabilirsiniz.",
], [
 "Çiğ kabak çekirdeği, tuzunu ve kavrulma derecesini kendiniz ayarlamak istediğinizde tercih edilir.",
 "### Kavrulmuş çekirdek almak varken neden çiğ alınır?",
 "Tuzsuz ya da az tuzlu, açık ya da koyu kavrulmuş çekirdeği kendi damak tadınıza göre hazırlayabilirsiniz. Hazır kavrulmuş iri çekirdek için Kabak Çekirdeği Süper Seçme ürünümüze bakabilirsiniz.",
 "### Çiğ kabak çekirdeği tariflerde kullanılır mı?",
 "Kullanılır. Kabuğu ayrılan içler ekmek hamuruna, granolaya ve salataya eklenir.",
 "### Çiğ çekirdek nasıl saklanır?",
 "Serin, kuru ve ağzı kapalı bir kapta saklayın.",
])
KAYNAK["kabak-cekirdegi-cig"] = [PAKET + " (Nevşehir, kavrulmamış kabuklu, katkısız, evde kavurma, Süper Seçme ayrı ürün)", NEVSEHIR]

T["kabak-cekirdegi-super-secme"] = u("Kabak Çekirdeği Süper Seçme", [
 "Kabak çekirdeği süper seçme, Nevşehir'den getirilen iri taneli kabak çekirdeğidir. Kavrulmuş tuzlu, kavrulmuş tuzsuz ve çiğ seçenekleri vardır. Koruyucu ya da katkı maddesi kullanmıyoruz.",
 "### Süper seçme ne demek?",
 "Çekirdekler elekten geçirilir, iri ve dolgun taneler ayrılır. Boş ve kırık taneler ayıklanır.",
 "### Hangi seçeneği almalıyım?",
 "Çerez olarak hemen yemek için kavrulmuş tuzlu ya da tuzsuzu, evde kendiniz kavurmak için çiğ seçeneği alın.",
], [
 "Süper seçme kabak çekirdeğinin tanesi iri olduğu için kolay çitlenir. Nevşehir kabak çekirdeği coğrafi işaretle tescillidir.",
 "### Kavrulmuş kabak çekirdeği nasıl saklanır?",
 "Paketi açtıktan sonra ağzı kapalı bir kavanoza alın. Hava alan çekirdek çabuk yumuşar.",
 "### Kabak çekirdeği ikramda nasıl sunulur?",
 "Kuruyemiş tabağında, çay ve sohbet saatlerinde tek başına ya da başka çerezlerle birlikte sunulur.",
 "### Kabuksuz kabak çekirdeği var mı?",
 "Var. Kabuğu ayrılmış çiğ iç için Kabak Çekirdeği İçi ürünümüze bakabilirsiniz.",
])
KAYNAK["kabak-cekirdegi-super-secme"] = [PAKET + " (Nevşehir, iri tane, kavrulmuş tuzlu/tuzsuz ve çiğ seçenekleri, katkısız)", NEVSEHIR]

T["kabak-cekirdegi-ici"] = u("Kabak Çekirdeği İçi", [
 "Kabak çekirdeği içi, beyaz kabuğu ayrılmış, çiğ yeşil kabak çekirdeğidir. Kavrulmamış ve tuzlanmamıştır; kabuk soymadan doğrudan tariflerde kullanılır.",
 "### Kabak çekirdeği içi kavrulur mu?",
 "İsterseniz kavrulur. Kuru tavada orta ateşte 2 ila 3 dakika karıştırın; çekirdekler şişip hafif çıtırdamaya başlayınca ocaktan alın.",
 "### Kabak çekirdeği içi nasıl saklanır?",
 "Yağ oranı yüksek olduğu için ağzı kapalı bir kapta, serin ve kuru bir yerde saklayın. Sıcak havada buzdolabında daha uzun dayanır.",
], [
 "Kabak çekirdeği içinin hafif fındıksı bir tadı vardır. Kahvaltıda, salatada ve hamur işlerinde kullanılır.",
 "### Kabak çekirdeği içi nerelere eklenir?",
 "Yoğurdun, yulafın ve granolanın üzerine serpilir. Kavrulmuş hâli salata ve çorbaların üzerine eklenir.",
 "### Ekmek hamuruna katılır mı?",
 "Katılır. Ekmek, poğaça ve kraker hamuruna karıştırılır ya da pişmeden önce üzerine serpilir.",
 "### Kabak çekirdeğiyle sos yapılır mı?",
 "Yapılır. Fesleğen, sarımsak ve zeytinyağıyla dövülerek pesto benzeri bir sos hazırlanır.",
])
KAYNAK["kabak-cekirdegi-ici"] = [PAKET + " (kabuğu ayrılmış çiğ yeşil çekirdek, salata, yulaf, ekmek hamuru)", "Tavada kavurma (şişip çıtırdama): genel mutfak uygulaması; yağlı tohumların serin saklanması: genel bilgi"]

T["findikici-kavrulmus-pikola"] = u("Fındıkiçi Kavrulmuş Pikola", [
 "Pikola, Giresun'da yetişen küçük ve yuvarlak taneli bir fındık çeşididir. Adı İtalyanca küçük anlamına gelen piccolo kelimesinden gelir; tane çapı genellikle 9 mm'nin altındadır. Bu ürün kavrulmuş fındık içidir. Koruyucu ya da katkı maddesi kullanmıyoruz.",
 "### Kavrulmuş fındığın zarı neden azdır?",
 "Kavurma sırasında fındığın üzerindeki kahverengi zar kurur ve büyük ölçüde ayrılır. Kalan zarı avucunuzda ovarak temizleyebilirsiniz.",
 "### Kavrulmuş fındık nasıl saklanır?",
 "Ağzı kapalı bir kavanozda, serin ve kuru bir yerde saklayın. Uzun süre saklayacaksanız buzdolabına koyun.",
], [
 "Kavrulmuş pikola doğrudan çerez olarak yenir. Küçük tanesi sayesinde tatlılarda doğramadan kullanılır.",
 "### Pikola fındık hangi tatlılarda kullanılır?",
 "Kek, kurabiye, brownie ve ev yapımı çikolatada bütün olarak kullanılır. Doğramaya gerek kalmaz.",
 "### Ev yapımı fındık ezmesi yapılır mı?",
 "Yapılır. Kavrulmuş fındığı robotta birkaç dakika çekin; önce un gibi olur, sonra yağını bırakıp ezmeye döner.",
 "### İri fındık arayanlar ne almalı?",
 "Çiğ ve iri Giresun fındığı için Fındıkiçi Giresun Çiğ ürünümüze bakabilirsiniz.",
])
KAYNAK["findikici-kavrulmus-pikola"] = [PAKET + " (Giresun, küçük yuvarlak tane, kavrulmuş iç, katkısız, Giresun Çiğ ayrı ürün)", "Piccolo adı ve 9 mm altı çap: instagram.com/p/DXZEJhFDTy6; önceki kaynak cotanaksatis.com pikola 7-9 mm"]

T["ay-cekirdegi-ici-cig"] = u("Ay Çekirdeği İçi Çiğ", [
 "Ay çekirdeği içi çiğ, kabuğu ayrılmış, kavrulmamış ve tuzsuz ayçiçeği çekirdeğidir. Kabuk ayıklamadan doğrudan tariflerde kullanılır ya da evde kavrulur.",
 "### Çiğ ay çekirdeği içi nasıl kavrulur?",
 "Kuru tavada kısık ateşte sürekli karıştırarak 3 ila 4 dakika kavurun. Hafif renk alıp kokusu çıkınca ocaktan alın, isterseniz biraz tuz serpin.",
 "### Çiğ ay çekirdeği nasıl saklanır?",
 "Yağlı olduğu için ağzı kapalı bir kapta, ışık ve sıcaktan uzak saklayın.",
], [
 "Çiğ ay çekirdeği içi salatadan ekmeğe kadar birçok tarifte kullanılır.",
 "### Ay çekirdeği içi hangi tariflere eklenir?",
 "Salata, yoğurt ve yulafın üzerine serpilir. Ekmek, simit ve kraker hamuruna katılır.",
 "### Ev yapımı granola için uygun mu?",
 "Uygundur. Yulaf, bal ve kuru meyveyle karıştırıp fırında kızartarak granola ya da bar hazırlayabilirsiniz.",
 "### Kabuklu ay çekirdeği de var mı?",
 "Var. İri taneli siyah çekirdek için Ay Çekirdek Siyah Tuzsuz, Dakota XL ürünümüze bakabilirsiniz.",
])
KAYNAK["ay-cekirdegi-ici-cig"] = [PAKET + " (kabuksuz, çiğ ve tuzsuz, kabuklu Dakota XL ayrı ürün)", "Tavada kavurma ve granola: genel mutfak uygulaması"]

T["ay-cekirdek-siyah-tuzlu-dakota-xl"] = u("Ay Çekirdek Siyah Tuzlu, Dakota XL", [
 "Dakota XL, iri taneli siyah ay çekirdeğidir. XL, tanelerin en iri boyda ayrıldığını gösterir. Bu ürün aynı çekirdeğin tuzlu kavrulmuş hâlidir.",
 "### Tuzlu ay çekirdeği nasıl hazırlanır?",
 "Çekirdekler temizlenip boyutuna göre elenir, iri taneler ayrılır. Ardından tuzlanıp kavrulur; tuz kabuğun üzerine tutunur ve çekirdek çitlenirken hissedilir.",
 "### Paketi açtıktan sonra nasıl saklanır?",
 "Ağzı kapalı bir kavanoza alın. Hava alan çekirdek nem çeker ve çıtırlığını kaybeder.",
], [
 "Tuzlu Dakota XL, iri tanesi sayesinde kolay çitlenir. Çay, maç ve film saatlerinin çerezidir.",
 "### Tuzsuz seçeneği var mı?",
 "Var. Aynı çekirdeğin tuzsuz kavrulmuş hâli için Ay Çekirdek Siyah Tuzsuz, Dakota XL ürünümüze bakabilirsiniz.",
 "### İkramda nasıl sunulur?",
 "Kuruyemiş tabağında ya da ayrı bir kasede, yanına kabuklar için boş bir tabak konarak sunulur.",
 "### Kabuksuz ay çekirdeği var mı?",
 "Var. Tariflerde kullanmak için Ay Çekirdeği İçi Çiğ ürünümüze bakabilirsiniz.",
])
KAYNAK["ay-cekirdek-siyah-tuzlu-dakota-xl"] = [PAKET + " (Dakota XL iri siyah tane, tuzlu kavrulmuş, tuzsuz ayrı ürün)", "Eleme ve tuzlama adımları: önceki onaylı metin (derin-metin-b)"]

T["bademici-cig-kabuksuz"] = u("Bademiçi Çiğ Kabuksuz", [
 "Bademiçi çiğ kabuksuz, kahverengi zarı soyulmuş, beyaz renkli çiğ badem içidir. Zar soyma işi bitmiş olarak gelir; tatlıda ve pilavda doğrudan kullanılır.",
 "### Bademin zarı nasıl soyulur?",
 "Badem içleri kısa süre sıcak suda bekletilir. Sıcak su zarı gevşetir, zar parmakla bastırınca bademin üzerinden kayarak çıkar. Bu üründe bu işlem yapılmıştır.",
 "### Zarlı ve zarsız badem arasındaki fark ne?",
 "Zarsız badem beyazdır ve süt, ezme gibi tariflerde renk vermez. Zarlı çiğ badem için Bademiçi Çiğ Yerli XL ürünümüze bakabilirsiniz.",
], [
 "Zarsız çiğ badem, beyaz rengi istenen tatlılarda ve pilavda kullanılır.",
 "### Badem sütü nasıl yapılır?",
 "Bir su bardağı bademi bir gece suda bekletin. Suyunu süzüp 3 ila 4 su bardağı temiz suyla robotta çekin ve tülbentten süzün. Zarsız olduğu için süt beyaz olur.",
 "### Hangi tatlılarda kullanılır?",
 "Badem ezmesi, acıbadem kurabiyesi ve keşkülde kullanılır.",
 "### Pilavda nasıl kullanılır?",
 "Tereyağında açık renk alana kadar kavrulup iç pilav, etli pilav ve tavuklu yemeklerin üzerine eklenir.",
])
KAYNAK["bademici-cig-kabuksuz"] = [PAKET + " (zarı soyulmuş beyaz çiğ badem, zarlı Yerli XL ayrı ürün)", "Sıcak suyla zar soyma (blanching) ve badem sütü: genel mutfak uygulaması, ör. en.wikipedia.org/wiki/Almond_milk [ansiklopedik genel bilgi, sayfa ayrıca açılmadı]"]

T["file-badem"] = u("File Badem", [
 "File badem, zarı soyulmuş badem içlerinin ince dilimlenmiş hâlidir. Dilimler ince ve eşit olduğu için süslemede düzgün görünür ve fırında çabuk kızarır. Kavrulmamıştır.",
 "### File badem nasıl kızartılır?",
 "Kuru tavada orta ateşte sürekli karıştırarak 2 ila 3 dakika kızartın. İnce olduğu için çabuk renk alır; açık altın rengine gelince hemen tavadan alın.",
 "### File badem fırına girer mi?",
 "Girer. Kurabiye ve tartın üzerine çiğ olarak serpilirse hamurla birlikte kızarır.",
], [
 "File badem pasta, kek ve tatlıların üzerini süslemek için kullanılır. Kahvaltıda ve salatada da işe yarar.",
 "### Pasta kenarı file bademle nasıl kaplanır?",
 "Kızartılmış file bademi avucunuza alıp kremalı pasta kenarına hafifçe bastırın.",
 "### Kahvaltıda nasıl kullanılır?",
 "Yulaf, granola, yoğurt ve meyve kaselerinin üzerine serpilir.",
 "### Yemekte kullanılır mı?",
 "Kullanılır. Kızartılmış file badem yeşil salatalara, pilava ve sebze yemeklerine serpilir. Bütün badem için Bademiçi Çiğ Yerli XL ürünümüze bakabilirsiniz.",
])
KAYNAK["file-badem"] = [PAKET + " (ince dilimlenmiş badem içi, pasta/kurabiye süsleme, yulaf, granola, salata; bütün badem ayrı ürün)", "Kavrulmamış olduğu bilgisi: önceki onaylı metin (derin-metin-b); kızartma süresi genel mutfak uygulaması"]

T["luks-karisik-cerez"] = u("Lüks Karışık Çerez", [
 "Lüks karışık çerezde kaju, badem, fındık ve Antep fıstığı bir arada bulunur. Leblebi ya da ay çekirdeği gibi dolgu çerezi yoktur. Paket 1 kg ve 500 g'dır.",
 "### Karışımın oranı her pakette aynı mı?",
 "Dört kuruyemiş her pakette bulunur. Kuruyemişler ayrı ayrı hazırlanıp karıştırıldığı için oranlar partiden partiye küçük farklar gösterebilir.",
 "### Lüks karışık çerez nasıl saklanır?",
 "Paketi açtıktan sonra ağzı kapalı bir kavanoza alın ve serin bir yerde saklayın.",
], [
 "Lüks karışık çerez, dört kuruyemişi tek tabakta sunmak isteyenler içindir.",
 "### Ne zaman ikram edilir?",
 "Misafir ağırlamada, bayram ve yılbaşı ikramlarında, çay ve kahve yanında sunulur.",
 "### Hediye kutusunda kullanılır mı?",
 "Kullanılır. Kuruyemiş kutularına ve hediye sepetlerine konur. Dört çeşit bir arada olduğu için ayrı ayrı paket hazırlamaya gerek kalmaz.",
 "### Antep usulü karışık çerezden farkı ne?",
 "Lüks karışımda kaju, badem, fındık ve Antep fıstığı vardır. Menengiç, kendir ve leblebi içeren karışım için Karışık Antep Çerezi ürünümüze bakabilirsiniz.",
])
KAYNAK["luks-karisik-cerez"] = [PAKET + " (kaju, badem, fındık, Antep fıstığı; 1 kg ve 500 g; Antep çerezi ayrı ürün)", "Dolgu çerezi olmaması ve oran farkı: önceki onaylı metin (kullanıcı bilgisi, derin-metin-b)"]

T["kirik-leblebi"] = u("Kırık Leblebi", [
 "Kırık leblebi, kavurma ve eleme sırasında ikiye ayrılan leblebi taneleridir. Tadı bütün leblebiyle aynıdır. Leblebi, nohudun birkaç kez kavrulup dinlendirilmesiyle yapılır; bu aşamalarda bazı taneler ikiye ayrılır.",
 "### Leblebi nasıl yapılır?",
 "Nohutlar ayıklanıp nemlendirilir ve dinlendirilir. Sonra kavrulur, yeniden dinlendirilir ve tekrar kavrulur. Kavurma ve dinlendirme birkaç kez tekrarlandıkça nohut gevrekleşip leblebiye dönüşür. Eleme sırasında bütün ve kırık taneler ayrılır.",
], [
 "Kırık leblebi, öğütülecek tariflerde bütün leblebiye göre daha pratiktir.",
 "### Leblebi tozu nasıl yapılır?",
 "Kırık leblebiyi robotta ya da kahve değirmeninde un kıvamına gelene kadar çekin. Toz, ağzı kapalı bir kavanozda saklanır.",
 "### Leblebi tozu hangi tatlılarda kullanılır?",
 "Leblebi helvası, kurabiye ve sütlü tatlılarda kullanılır. Kurabiye hamurunda unun bir kısmının yerine konabilir.",
 "### Kırık leblebi çerez olarak yenir mi?",
 "Yenir. Tadı bütün leblebiyle aynıdır. Bütün tane için Leblebi Çıtır ürünümüze bakabilirsiniz.",
])
KAYNAK["kirik-leblebi"] = [PAKET + " (kavurma ve elemede ikiye ayrılan taneler, tadı aynı, leblebi tozu ve tatlı tarifleri; Leblebi Çıtır ayrı ürün)", "Kavurma ve dinlendirme aşamaları: corum.ktb.gov.tr leblebicilik (TR-58744); kureansiklopedi.com Çorum leblebisi; 2n14.com leblebi rehberi"]

T["makadamya-findigi"] = u("Makadamya Fındığı İçi", [
 "Makadamya fındığı içi, kabuğu çıkarılmış çiğ makadamyadır. Makadamya Avustralya kökenli bir ağacın meyvesidir ve kabuğu kuruyemişler arasında kırılması en zor olanlardandır. Yumuşak, tereyağımsı bir dokusu vardır.",
 "### Çiğ makadamya evde nasıl kavrulur?",
 "Fırın tepsisine serip orta ısıda 5 ila 8 dakika kavurun. Yağlı olduğu için çabuk renk alır; açık altın rengine gelince çıkarın.",
 "### Makadamya nasıl saklanır?",
 "Yağ oranı yüksek olduğu için ağzı kapalı bir kapta, serin bir yerde saklayın. Uzun süre için buzdolabı daha uygundur.",
], [
 "Makadamya çerez olarak tek başına ya da kuruyemiş karışımında yenir. Hafif tatlı tadı sayesinde kurabiye ve pastada da kullanılır.",
 "### Makadamya hangi tatlılara yakışır?",
 "Beyaz çikolatalı kurabiye, brownie ve pastalarda iri doğranarak kullanılır. Yumuşak olduğu için bıçakla kolay doğranır.",
 "### Kahvaltıda ve salatada kullanılır mı?",
 "Kullanılır. Doğranıp yulafa, yoğurda ve yeşil salatalara eklenir.",
 "### Kabuklu makadamya da var mı?",
 "Var. Kabuğu içinde gelen makadamya için Kabuklu Makadamya Fındığı ürünümüze bakabilirsiniz.",
])
KAYNAK["makadamya-findigi"] = [PAKET + " (kabuğu çıkarılmış çiğ makadamya, tereyağımsı doku, kabuklu ayrı ürün)", "Avustralya kökeni ve en sert kabuklardan olması: instagram.com/p/Dez9I3JE8p7 (Queensland üreticisi); facebook.com/AhualoaFarms (kırma basıncı)"]

T["makadamya-findigi-kabuklu"] = u("Kabuklu Makadamya Fındığı", [
 "Kabuklu makadamya, sert kabuğu içinde gönderilen makadamya fındığıdır. Makadamya kabuğu kırılması en zor kuruyemiş kabuklarındandır, bu yüzden kabuğun üzerinde açmayı kolaylaştıran bir çentik bulunur. Kabuk içinde kaldığı için tazeliğini uzun süre korur.",
 "### Kabuklu makadamya nasıl açılır?",
 "Çentiğe metal bir açacak ya da anahtar sokun ve çevirin. Kabuk ikiye ayrılır, iç kısım bütün olarak çıkar.",
 "### Kabuklu makadamya nasıl saklanır?",
 "Serin ve kuru bir yerde, ağzı kapalı bir kapta saklayın.",
], [
 "Kabuklu makadamya, kabuğu açıldıkça taze yenen bir kuruyemiştir. İçi yumuşak ve tereyağımsıdır; kabuğundan çıkan iç tariflerde de kabuksuz makadamya gibi kullanılır.",
 "### İkramda nasıl sunulur?",
 "Kuruyemiş tabağında, yanına açacak konarak sunulur. Kabuklu ceviz ve fıstıkla birlikte bir tabağa yakışır.",
 "### Hediyede kullanılır mı?",
 "Kullanılır. Kuruyemiş kutularında ve hediye sepetlerinde yer alır.",
 "### Kabuksuz makadamya var mı?",
 "Var. Tariflerde kullanmak için Makadamya Fındığı İçi ürünümüze bakabilirsiniz.",
])
KAYNAK["makadamya-findigi-kabuklu"] = [PAKET + " (sert kabuğu içinde, tazeliğini uzun korur, kabuksuz ayrı ürün)", "Kabuğun sertliği: facebook.com/AhualoaFarms; çentik: kullanıcı teyidi 2026-12-01 (kabukta çentik açık)"]

T["pikan-cevizi"] = u("Pikan Cevizi", [
 "Pikan cevizi, Kuzey Amerika kökenli pikan ağacının (Carya illinoinensis) meyvesidir. Cevize benzer ama tadı daha tatlı ve dokusu daha yumuşaktır. Bu ürün kabuğu ayrılmış pikan içidir.",
 "### Pikan cevizi kavrulur mu?",
 "İsterseniz kavrulur. Fırında orta ısıda 6 ila 8 dakika kavurduğunuzda tatlı tadı belirginleşir. Yağlı olduğu için yanmaması için izleyin.",
 "### Pikan cevizi nasıl saklanır?",
 "Ağzı kapalı bir kapta, serin bir yerde saklayın. Uzun süre için buzdolabına koyun.",
], [
 "Pikan cevizi en çok tatlılarda kullanılır. Pikan turtasının temel malzemesidir.",
 "### Pikan turtası nedir?",
 "Amerikan mutfağına ait, pikan cevizi, şeker ve yumurtayla hazırlanan bir turtadır. Cevizler tartın üzerine dizilerek pişirilir.",
 "### Pikan başka hangi tariflerde kullanılır?",
 "Kek, kurabiye ve brownie hamuruna doğranarak katılır. Hafifçe kavrulup peynirli ve meyveli salatalara eklenir.",
 "### Cevizden farkı ne?",
 "Pikan cevizden daha tatlıdır ve acılığı yoktur. Ceviz içi için Ceviziçi Özel ürünümüze bakabilirsiniz.",
])
KAYNAK["pikan-cevizi"] = [PAKET + " (cevize benzer, daha tatlı ve yumuşak, turta/kek/kurabiye/salata, Ceviziçi Özel ayrı ürün)", "Carya illinoinensis ve Kuzey Amerika kökeni: salviaparadise.com pecan-nut-carya-illinoinensis"]

T["yer-fistigi-ici-kavrulmus-az-tuzlu"] = u("Yer Fıstığı İçi Kavrulmuş, Az Tuzlu", [
 "Yer fıstığı içi, kabuğu ayrılmış, kavrulmuş ve az tuzlu yer fıstığıdır. 100 gramında yaklaşık 1 ila 2 g tuz bulunur. Yer fıstığı adını, meyvesinin toprak altında olgunlaşmasından alır.",
 "### Yer fıstığı toprak altında nasıl oluşur?",
 "Bitki çiçeklendikten sonra çiçek sapları uzayıp toprağa gömülür ve kabuklu fıstıklar toprak altında gelişir. Hasatta bitki sökülür, fıstıklar kurutulur.",
 "### Az tuzlu fıstık nasıl saklanır?",
 "Paketi açtıktan sonra ağzı kapalı bir kavanoza alın. Hava alan fıstık yumuşar.",
], [
 "Kavrulmuş yer fıstığı içi kabuk soymadan doğrudan yenir. Az tuzlu olduğu için tariflerde de kullanılabilir.",
 "### Ev yapımı fıstık ezmesi yapılır mı?",
 "Yapılır. Fıstıkları robotta birkaç dakika çekin. Az tuzlu olduğu için ayrıca tuz eklemenize genelde gerek kalmaz.",
 "### Yer fıstığı hangi yemeklere eklenir?",
 "İri doğranarak salatalara, erişte ve sebze sotelerine eklenir.",
 "### Kabuklu ya da pilavlık fıstık var mı?",
 "Var. Kabuklu olanı için Yer Fıstığı Kavrulmuş XL, pilav için Pilavlık Yer Fıstığı ürünümüze bakabilirsiniz.",
])
KAYNAK["yer-fistigi-ici-kavrulmus-az-tuzlu"] = [PAKET + " (kabuksuz, kavrulmuş, az tuzlu, 100 g'da 1-2 g tuz; kabuklu ve pilavlık ayrı ürün)", "Toprak altında olgunlaşma (geokarpi): en.wikipedia.org/wiki/Peanut [ansiklopedik genel bilgi, sayfa ayrıca açılmadı]"]

if __name__ == "__main__":
    print("SORUN:", y.kontrol(T, KAYNAK) or "yok")
    print("BENZER:", y.benzerlik(T)[:10])
    print({h: (v["pw"], v["uw"]) for h, v in T.items()})
