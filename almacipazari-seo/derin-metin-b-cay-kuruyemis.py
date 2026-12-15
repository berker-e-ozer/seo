# B grubu: bitki çayı, çay, kahve ve kuruyemiş. 2026-11-30.
# Kaynak: mevcut onaylı metin + kullanıcı bilgileri (Nevşehir kabak çekirdeği, Giresun pikola, az tuzlu yer fıstığı 1-2 g/100 g,
# lüks çerez içeriği) + genel ürün bilgisi (siyah çay işleme adımları, hibiskus kaliks hasadı, leblebi kavurma, menengiç
# meyvesinin rengi; yasarbey.com/arzum.com.tr menengiç notları, cotanaksatis.com pikola 7-9 mm).
# Menengiç Kahvesi Toz bilerek yok: tozun içeriği (yalnız menengiç mi, süt tozu/nohut unu var mı) kullanıcıya soruldu.
import importlib.util, pathlib
d = pathlib.Path(__file__).parent
s = importlib.util.spec_from_file_location("o", d / "derin-metin-ortak.py"); o = importlib.util.module_from_spec(s); s.loader.exec_module(o)
u = o.urun
B = {}

B["altin-otu"] = u("Altın Otu", [
 "Altın otu, halk arasında ölmez çiçek olarak bilinen **Helichrysum** bitkisinin sarı çiçekleridir. Çiçekler kuruduğunda da sarı rengini ve şeklini korur; adını buradan alır.",
 "### Çiçeklenme Döneminde Toplama",
 "Çiçek başları, tam açıldıkları yaz aylarında saplarıyla birlikte toplanır.",
 "### Gölgede Kurutma ve Ayıklama",
 "Toplanan çiçekler rengini kaybetmemesi için güneş görmeyen, havadar bir yerde kurutulur. Kuruyan çiçekler kalın saplardan ve yabancı otlardan ayıklanıp paketlenir. Demlendiğinde açık sarı renkli, hafif otsu bir çay olur."], [
 "Altın otu, hafif ve otsu tadıyla sade ya da başka bitki çaylarıyla karıştırılarak içilir.",
 "### Sıcak Demleme",
 "Bir tatlı kaşığı altın otu bir bardak kaynamış suya konur, kapağı kapatılarak 5-7 dakika demlenir ve süzülür.",
 "### Soğuk Olarak",
 "Demlenen çay soğutulup limon ve buzla içilir.",
 "### Karışımlarda",
 "Ihlamur, adaçayı ya da kuşburnuyla karıştırılarak demlenebilir.",
 "### Tatlandırma",
 "Tadı hafif olduğu için bal ya da pekmezle tatlandırılarak da içilir.",
 "Altın otu, sarı çiçekleri kuruduğunda da rengini koruyan, hafif otsu bir bitki çayıdır."])

B["hibiskus"] = u("Hibiskus", [
 "Hibiskus çayı, **Hibiscus sabdariffa** bitkisinin çiçeğinden değil, çiçek döküldükten sonra kalan **etli, kırmızı çiçek kaplarından (kaliks)** yapılır. Mısır'da ve Kuzey Afrika'da karkade adıyla bilinir.",
 "### Kaliks Hasadı",
 "Çiçek döküldükten sonra büyüyüp etlenen kırmızı kaplar elle toplanır. İçlerindeki tohum kapsülü ayrılır.",
 "### Kurutma ve Ayıklama",
 "Kaliksler güneşte ya da gölgede kurutulur. Kuruyan kaplar koyu bordo bir renk alır ve sertleşir; sap ve tohum parçalarından ayıklanarak paketlenir. Demlendiğinde koyu kırmızı renkli, **ekşimsi** bir çay olur."], [
 "Hibiskus, ekşimsi tadı ve koyu kırmızı rengiyle sıcak ya da soğuk içilir.",
 "### Sıcak Demleme",
 "Bir tatlı kaşığı hibiskus bir bardak kaynamış suda 5 dakika demlenir. Uzun bekletildikçe ekşiliği artar.",
 "### Soğuk Demleme",
 "Soğuk suya konup buzdolabında birkaç saat bekletilir; süzülüp buz ve nane ile içilir.",
 "### Karışımlarda",
 "Tarçın, zencefil ya da kuşburnuyla karıştırılarak demlenir.",
 "### Şerbet ve Tatlılarda",
 "Demi şekerle kaynatılarak şerbet yapılır; renginden dolayı muhallebi ve jöle tariflerinde kullanılır.",
 "Hibiskus çayı, koyu kırmızı rengi ve ekşimsi tadıyla bilinir."])

B["kusburnu"] = u("Kuşburnu", [
 "Kuşburnu, yabani gülün (Rosa canina) küçük, kırmızı meyvesidir. Gül çiçekleri döküldükten sonra yerlerinde oluşan bu meyveler sonbaharda olgunlaşır. Meyvenin içinde ince tüylerle sarılı küçük çekirdekler bulunur.",
 "### Olgunlukta Toplama",
 "Meyveler sonbaharda, rengi koyu kırmızıya döndüğünde dikenli dallardan toplanır.",
 "### Kurutma",
 "Toplanan meyveler saplarından ayıklanır ve güneşte ya da havadar bir yerde kurutulur. Kuruyan meyve sertleşir, rengi koyulaşır. Meyveler **bütün olarak** paketlenir; kullanırken hafifçe ezilmesi tadın suya daha iyi geçmesini sağlar."], [
 "Kuşburnu, hafif ekşi tadıyla özellikle kış aylarında çay olarak içilir.",
 "### Çay Olarak",
 "Bir yemek kaşığı kuşburnu hafifçe ezilir, bir bardak suda 10 dakika kaynatılıp demlenir. İçindeki tüyler nedeniyle ince süzgeçten süzülmesi önerilir.",
 "### Soğuk Olarak",
 "Demlendikten sonra soğutulup buzla içilir.",
 "### Marmelatta",
 "Suda bekletilip kaynatılır, ezilip süzgeçten geçirilerek çekirdek ve tüylerinden ayrılır; şekerle pişirilerek kuşburnu marmelatı yapılır.",
 "### Karışımlarda",
 "Hibiskus, tarçın ve elma kurusuyla karıştırılarak demlenir.",
 "Kuşburnu, hafif ekşi tadıyla kış aylarında çay ve marmelat olarak kullanılan bir yabani meyvedir."])

B["lavanta"] = u("Lavanta", [
 "Lavanta, mor çiçekli ve güçlü kokulu bir bitkidir (Lavandula). Ürün, bitkinin **kurutulmuş çiçek tomurcuklarından** oluşur. Kokuyu veren yağlar en çok bu tomurcuklarda bulunur.",
 "### Hasat",
 "Çiçek başakları yaz ortasında, çiçekler tamamen açılmadan biraz önce, kokunun en yoğun olduğu dönemde biçilir.",
 "### Kurutma ve Ayıklama",
 "Biçilen başaklar demetler hâlinde gölgede, havadar bir yerde kurutulur. Kuruyan başaklar ovularak çiçekler saplarından ayrılır, elenip paketlenir. Kokusu güçlü olduğu için mutfakta az miktarda kullanılır."], [
 "Lavanta, güçlü kokusu nedeniyle çay olarak ve tatlılarda çok az miktarda kullanılır.",
 "### Demleme",
 "Yarım tatlı kaşığı lavanta bir bardak sıcak suda 3-5 dakika demlenir. Fazla miktar ya da uzun demleme tadı acılaştırır.",
 "### Karışımlarda",
 "Papatya, melisa ya da ıhlamurla karıştırılarak demlenir.",
 "### Tatlı ve Kurabiyede",
 "Bir tutam lavanta şekerle ezilerek kurabiye, kek ve limonataya eklenir.",
 "### Koku Kesesi",
 "Kurutulmuş çiçekler küçük bez keselere doldurularak dolap ve çekmecelere konur.",
 "Lavanta, güçlü kokulu çiçekleri az miktarla kullanılan bir bitkidir."])

B["mor-reyhan-cayi"] = u("Mor Reyhan Çayı", [
 "Mor reyhan çayı, fesleğenin mor yapraklı çeşidinin **yaprak ve çiçekli uçlarından** hazırlanır. Yemeklik mor reyhandan farkı, çaya uygun şekilde çiçekli uçların ayrılmış olmasıdır.",
 "### Toplama",
 "Bitkinin yaprakları ve çiçek açmaya başlayan uçları, kokusunun yoğun olduğu yaz aylarında toplanır.",
 "### Gölgede Kurutma ve Ayıklama",
 "Toplanan uçlar rengini ve kokusunu korumak için gölgede kurutulur. Kuruyan reyhan kalın saplardan ayıklanır ve demlemeye uygun boyutta paketlenir. Demlendiğinde mor-kırmızı renkli, fesleğen kokulu bir çay olur."], [
 "Mor reyhan çayı, fesleğen kokusunu taşıyan, sıcak ve soğuk içilebilen bir bitki çayıdır.",
 "### Sıcak Demleme",
 "Bir tatlı kaşığı mor reyhan bir bardak sıcak suda 5 dakika demlenip süzülür.",
 "### Soğuk Olarak ve Şerbette",
 "Demlenen çay soğutulur, limon ve şekerle tatlandırılarak reyhan şerbeti gibi içilir.",
 "### Karışımlarda",
 "Nane, melisa ya da yeşil çayla karıştırılarak demlenir.",
 "### Limonatada",
 "Soğumuş demi limonataya eklendiğinde içeceğe renk ve koku verir.",
 "Mor reyhan çayı, fesleğenin kokusunu taşıyan bir bitki çayıdır."])

B["turk-cayi-mayis-ozel-hasat-500-gr"] = u("Türk Çayı Mayıs Özel Hasat", [
 "Türk çayı, Doğu Karadeniz'de yetişen çay bitkisinin (Camellia sinensis) yapraklarından yapılan siyah çaydır. Yılın ilk hasadı mayıs ayında yapılır. Kışı dinlenerek geçiren bitkinin bu ilk sürgünleri, **genç ve taze yapraklardan** oluşur.",
 "### İlk Sürgünlerin Toplanması",
 "Mayıs ayında, kış sonrası çıkan ilk taze sürgünler toplanır.",
 "### Soldurma ve Kıvırma",
 "Toplanan yapraklar serilerek nemini kısmen kaybetmesi için soldurulur. Ardından kıvrılarak hücreleri açılır.",
 "### Oksidasyon ve Kurutma",
 "Kıvrılan yapraklar havayla temas ederek oksitlenir; yaprak kararır ve siyah çayın rengi, tadı bu aşamada oluşur. Son olarak kurutulur ve elenerek paketlenir."], [
 "Mayıs hasadı Türk çayı, demlikte demlenip ince belli bardakta içilir.",
 "### Demleme",
 "Demliğe kişi başı bir tatlı kaşığı çay konur. Kaynayan su eklenir ve kısık ateşte 15-20 dakika demlenir.",
 "### Kahvaltıda",
 "Türk kahvaltısının yanında demli ya da açık olarak içilir.",
 "### Gün Boyu ve İkramda",
 "Misafir ağırlamada ve sohbetlerde ince belli bardakta sunulur.",
 "### Saklama",
 "Kokusunu korumak için ağzı kapalı, ışık almayan bir kapta ve nemden uzak saklanır.",
 "Mayıs hasadı çay, yılın ilk taze sürgünlerinden yapılan Türk çayıdır."])

B["menengic-kahvesi-macun"] = u("Menengiç Kahvesi Macun", [
 "Menengiç kahvesi, Güneydoğu Anadolu'da yabani olarak yetişen menengiç (çitlembik) ağacının meyvelerinden yapılır. Adında kahve geçse de kahve çekirdeği içermez. Meyveler olgunlaştıkça kırmızıdan yeşile, sonra koyu renge döner.",
 "### Toplama ve Kurutma",
 "Olgunlaşan meyveler ağaçtan toplanır ve kurutulur.",
 "### Kavurma ve Dövme",
 "Kuruyan meyveler kavrulur. Kavrulan menengiç dövülerek ya da öğütülerek ezilir; meyvenin kendi yağı açığa çıktıkça **yağlı, koyu kıvamlı bir macun** oluşur. Macun 630 g'lık kavanozlarda gönderilir. Üstünde yağ ayrışması olabilir, bu doğaldır; kullanmadan önce karıştırılır."], [
 "Menengiç kahvesi macunu, Güneydoğu'da sütle pişirilerek içilen geleneksel bir kahvedir.",
 "### Sütle Pişirme",
 "Bir tatlı kaşığı macun bir fincan sütle cezveye konur. Kısık ateşte sürekli karıştırılarak köpürene kadar ısıtılır, taşmadan alınır.",
 "### Suyla Pişirme",
 "Süt yerine suyla da pişirilebilir; tadı daha hafif olur. İsteğe göre şeker eklenir.",
 "### İkramda",
 "Türk kahvesi gibi lokum, kurabiye ya da Antep fıstıklı tatlılarla sunulur.",
 "### Saklama",
 "Kavanozun ağzı kapalı ve serin bir yerde saklanır; kuru bir kaşık kullanılır.",
 "Menengiç kahvesi macunu, kavrulup dövülmüş menengiçten yapılan, sütle pişirilen bir kahvedir."])

B["menengic"] = u("Menengiç", [
 "Menengiç (çitlembik), Güneydoğu Anadolu'da dağlık alanlarda yabani yetişen **menengiç ağacının (Pistacia terebinthus)** küçük, yuvarlak meyvesidir. Antep fıstığıyla aynı aileden gelir; yabani fıstık olarak da anılır.",
 "### Toplama",
 "Meyveler olgunlaşıp rengi koyulaştığında ağaçtan toplanır.",
 "### Kurutma ve Kavurma",
 "Toplanan menengiçler kurutulur, sap ve yapraklardan ayıklanır. Ardından kavrulur. Kavrulan menengiç koyu renk alır, kabuğu çıtırlaşır ve kendine özgü reçinemsi bir koku kazanır. Kavrulmuş olarak paketlenir."], [
 "Kavrulmuş menengiç, Güneydoğu'da çerez olarak çitlenen ve kahvesi yapılan bir meyvedir.",
 "### Çerez Olarak",
 "Ay çekirdeği gibi çitlenerek yenir; kabuğu ince ve çıtırdır.",
 "### Karışık Çerezde",
 "Leblebi, kendir ve kabak çekirdeğiyle karıştırılarak Antep usulü karışık çerez yapılır.",
 "### Kahve Yapımında",
 "Havanda dövülerek ya da güçlü bir değirmende öğütülerek ev yapımı menengiç kahvesi hazırlanabilir.",
 "### İkramda",
 "Çay ve kahve yanında çerez tabağında sunulur.",
 "Kavrulmuş menengiç, Güneydoğu'nun çerez olarak çitlenen yabani fıstığıdır."])

B["kabak-cekirdegi-cig"] = u("Kabak Çekirdeği Çiğ", [
 "Kabak çekirdeği, çekirdeği için yetiştirilen çerezlik kabaklardan çıkarılır. Bu ürünün çekirdekleri **Nevşehir'den** gelir. Nevşehir ve çevresi, Türkiye'de çerezlik kabak çekirdeğinin en çok yetiştiği yerlerdendir.",
 "### Hasat ve Çekirdek Çıkarma",
 "Kabaklar sonbaharda tarlada olgunlaşınca yarılır ve çekirdekler içlerinden ayrılır.",
 "### Yıkama ve Kurutma",
 "Çekirdekler kabak lifinden arındırılmak için yıkanır, güneşte serilerek kurutulur.",
 "### Ayıklama",
 "Kuruyan çekirdekler boş ve kırık tanelerden ayıklanır. **Kavrulmadan ve tuzlanmadan**, çiğ olarak paketlenir."], [
 "Çiğ kabak çekirdeği, evde istenen tuz ve kavrulma derecesinde hazırlamak isteyenler için uygundur.",
 "### Evde Kavurma",
 "Çekirdekler isteğe göre tuzlu suyla ıslatılır, fırın tepsisine serilip orta ısıda ara ara karıştırılarak kavrulur.",
 "### Tavada Kavurma",
 "Az miktar, yağsız tavada kısık ateşte sürekli karıştırılarak kavrulabilir.",
 "### Tariflerde",
 "Kabuğu ayrılarak ekmek, granola ve salatalarda kullanılır.",
 "### Saklama",
 "Çiğ çekirdek serin, kuru ve ağzı kapalı bir kapta saklanır.",
 "Çiğ kabak çekirdeği, evde kavurmak isteyenler için Nevşehir'den gelen kabuklu çekirdektir."])

B["kabak-cekirdegi-super-secme"] = u("Kabak Çekirdeği Süper Seçme", [
 "Kabak çekirdeği süper seçme, **Nevşehir'den** gelen çerezlik kabak çekirdeklerinin en iri tanelerinden oluşur. Tuzlu kavrulmuş, tuzsuz kavrulmuş ve çiğ seçenekleri vardır.",
 "### Hasat ve Kurutma",
 "Kabaklar sonbaharda olgunlaşınca yarılır, çekirdekler çıkarılıp yıkanır ve güneşte kurutulur.",
 "### Seçme",
 "Kuruyan çekirdekler elekten geçirilir; **iri ve dolgun taneler** ayrılır, boş ve kırık taneler ayıklanır.",
 "### Kavurma",
 "Kavrulmuş seçeneklerde çekirdekler uygun ateşte kavrulur. Tuzlu seçenekte çekirdekler kavurmadan önce tuzlanır. Çiğ seçenek kavrulmadan paketlenir."], [
 "Süper seçme kabak çekirdeği, iri tanesiyle çitlemesi kolay bir çerezdir.",
 "### Çay ve Sohbet Saatlerinde",
 "Akşam çayında, maç ve film izlerken çitlenerek yenir.",
 "### İkramda",
 "Misafir ve bayram ikramlarında kuruyemiş tabağında sunulur.",
 "### Tariflerde",
 "Kabuğu ayrılarak salata, ekmek ve granolaya eklenir.",
 "### Çiğ Seçenekle",
 "Çiğ seçenek alınarak evde istenen tuz ve kavrulma derecesinde kavrulabilir.",
 "Süper seçme kabak çekirdeği, Nevşehir çekirdeğinin iri tanelerinden ayrılmış bir çerezdir."])

B["kabak-cekirdegi-ici"] = u("Kabak Çekirdeği İçi", [
 "Kabak çekirdeği içi, kabak çekirdeğinin **beyaz kabuğu ayrılmış yeşil iç kısmıdır**. Kabuk soyma zahmeti olmadan doğrudan tariflerde kullanılır.",
 "### Çekirdeklerin Çıkarılması",
 "Olgunlaşan kabaklardan çıkarılan çekirdekler yıkanıp kurutulur.",
 "### Kabuk Ayırma",
 "Kuruyan çekirdeklerin kabuğu ayrılır, yeşil içler kabuk parçalarından temizlenir.",
 "### Paketleme",
 "İçler **kavrulmadan ve tuzlanmadan**, çiğ olarak paketlenir. Yağ oranı yüksek olduğu için serin ve kuru yerde, ağzı kapalı saklanması önerilir."], [
 "Kabak çekirdeği içi, hafif fındıksı tadıyla kahvaltılıklarda, salatalarda ve hamur işlerinde kullanılır.",
 "### Kahvaltıda",
 "Yoğurt, yulaf ve granolanın üstüne serpilir.",
 "### Salata ve Çorbalarda",
 "Kuru tavada birkaç dakika kavrulup salataların ve çorbaların üstüne eklenir.",
 "### Ekmek ve Hamur İşlerinde",
 "Ekmek, poğaça ve kraker hamuruna katılır ya da üstüne serpilir.",
 "### Soslarda",
 "Fesleğen ve zeytinyağıyla dövülerek pesto benzeri soslarda kullanılır.",
 "Çiğ kabak çekirdeği içi, kabuksuz olduğu için doğrudan tariflerde kullanılan yeşil bir çekirdektir."])

B["findikici-kavrulmus-pikola"] = u("Fındıkiçi Kavrulmuş Pikola", [
 "Pikola, **Giresun'da** yetişen, küçük ve yuvarlak taneli bir fındık çeşididir. Tane çapı genellikle 9 mm'nin altındadır. Kabuğu ince, aroması belirgindir.",
 "### Hasat ve Kurutma",
 "Fındıklar yaz sonunda dallardan toplanır, harman yerlerinde serilerek kurutulur ve dış zuruflarından ayrılır.",
 "### Kırma",
 "Kurutulan fındıklar kırılarak sert kabuklarından ayrılır.",
 "### Kavurma",
 "Fındık içleri kavrulur. Kavurma sırasında için üzerindeki kahverengi zar büyük ölçüde ayrılır, fındık açık kahve bir renk ve kavrulmuş tadını alır. Soğutulup paketlenir."], [
 "Kavrulmuş pikola fındık, küçük tanesi ve belirgin aromasıyla çerez olarak da tatlılarda da kullanılır.",
 "### Çerez Olarak",
 "Kavrulmuş olduğu için doğrudan yenir.",
 "### Tatlı ve Hamur İşlerinde",
 "Küçük tanesi sayesinde doğramadan kek, kurabiye, brownie ve çikolatalarda bütün olarak kullanılır.",
 "### Fındık Ezmesinde",
 "Robottan geçirilerek ev yapımı fındık ezmesi hazırlanır.",
 "### Kahvaltıda",
 "Yulaf, granola ve yoğurdun üstüne eklenir.",
 "Pikola fındık, küçük ve yuvarlak tanesiyle bilinen bir Giresun fındığıdır."])

B["ay-cekirdegi-ici-cig"] = u("Ay Çekirdeği İçi Çiğ", [
 "Ay çekirdeği içi, ayçiçeği çekirdeklerinin **kabuğu ayrılmış iç kısmıdır**. Bu ürün kavrulmamış ve tuzsuzdur; tariflerde doğrudan ya da evde kavrularak kullanılır.",
 "### Hasat ve Kurutma",
 "Ayçiçeği başları olgunlaşıp kurumaya başladığında hasat edilir. Çekirdekler tablalardan ayrılıp kurutulur.",
 "### Kabuk Ayırma",
 "Kuruyan çekirdeklerin kabuğu ayrılır; içler kabuk parçalarından elenerek temizlenir.",
 "### Paketleme",
 "İçler **kavrulmadan ve tuzlanmadan** paketlenir. Yağ oranı yüksek olduğu için serin ve kuru yerde, ağzı kapalı saklanması önerilir."], [
 "Çiğ ay çekirdeği içi, kahvaltıdan hamur işlerine kadar birçok tarifte kullanılır.",
 "### Salata ve Kahvaltıda",
 "Salata, yoğurt ve yulafın üstüne serpilir.",
 "### Ekmek ve Hamur İşlerinde",
 "Ekmek, simit ve kraker hamuruna katılır ya da üstüne serpilir.",
 "### Evde Kavurma",
 "Kuru tavada kısık ateşte karıştırılarak birkaç dakika kavrulur, isteğe göre tuz eklenir.",
 "### Granola ve Barlarda",
 "Yulaf, bal ve kuru meyveyle karıştırılarak ev yapımı granola ve bar hazırlanır.",
 "Çiğ ay çekirdeği içi, kabuksuz ve tuzsuz olduğu için doğrudan tariflerde kullanılır."])

B["ay-cekirdek-siyah-tuzlu-dakota-xl"] = u("Ay Çekirdek Siyah Tuzlu, Dakota XL", [
 "Dakota, **iri taneli siyah** çerezlik ay çekirdeği cinsidir. XL, tanelerin en iri boyda ayrıldığını gösterir. Bu ürün aynı çekirdeğin **tuzlu kavrulmuş** hâlidir.",
 "### Hasat ve Kurutma",
 "Ayçiçeği başları olgunlaştığında hasat edilir; çekirdekler tablalardan ayrılıp kurutulur.",
 "### Temizleme ve Kalibreleme",
 "Kurutulan çekirdekler toz ve boş tanelerden temizlenir, ardından elekten geçirilerek iri (XL) taneler ayrılır.",
 "### Tuzlama ve Kavurma",
 "Seçilen çekirdekler tuzlanır ve kavrulur. Kavurma sırasında tuz kabuğun üzerine tutunur; çekirdek çitlenirken tuz tadı hissedilir."], [
 "Tuzlu Dakota XL, iri tanesi ve tuzlu kabuğuyla çitlemesi keyifli bir çerezdir.",
 "### Çay ve Sohbet Saatlerinde",
 "Akşam çayında ve sohbetlerde çitlenerek yenir.",
 "### Maç ve Film Keyfinde",
 "Maç, film ve dizi izlerken klasik bir çerezdir.",
 "### İkramda",
 "Misafir ikramlarında kuruyemiş tabağında sunulur.",
 "### Tuzsuz Seçenekle",
 "Tuz tüketimine dikkat edenler için aynı çekirdeğin tuzsuz kavrulmuş hâli ayrı üründe bulunur.",
 "Tuzlu Dakota XL, iri taneli siyah ay çekirdeğinin tuzlu kavrulmuş hâlidir."])

B["bademici-cig-kabuksuz"] = u("Bademiçi Çiğ Kabuksuz", [
 "Bademiçi çiğ kabuksuz, **kahverengi zarı soyulmuş**, beyaz renkli çiğ badem içidir. Tatlı ve pilavda zar soyma işine gerek bırakmaz.",
 "### Kırma",
 "Kurutulmuş bademler kırılarak sert kabuklarından ayrılır.",
 "### Zarın Soyulması",
 "Badem içleri kısa süre sıcak suda bekletilir. Bu işlem kahverengi zarı gevşetir; zar bademin üzerinden kayarak ayrılır. Geriye pürüzsüz, beyaz badem içi kalır.",
 "### Kurutma ve Paketleme",
 "Zarı soyulan bademler kurutulur. **Kavrulmadan ve tuzlanmadan**, çiğ olarak paketlenir."], [
 "Zarsız çiğ badem, beyaz rengi ve pürüzsüz yüzeyiyle tatlılarda ve pilavlarda doğrudan kullanılır.",
 "### Badem Ezmesi ve Tatlılarda",
 "Badem ezmesi, acıbadem kurabiyesi, keşkül ve sütlü tatlılarda kullanılır.",
 "### Pilav ve Yemeklerde",
 "Tereyağında kavrularak iç pilav, etli pilav ve tavuklu yemeklere eklenir.",
 "### Badem Sütünde",
 "Bir gece suda bekletilip suyla çekilerek badem sütü yapılır; zarsız olduğu için süt beyaz olur.",
 "### Badem Unu",
 "Kurutulup robottan geçirilerek ev yapımı badem unu hazırlanır.",
 "Kabuksuz çiğ badem, zarı soyulmuş olduğu için tatlı ve pilavda doğrudan kullanılır."])

B["file-badem"] = u("File Badem", [
 "File badem, **zarı soyulmuş badem içlerinin ince dilimler hâlinde kesilmesiyle** hazırlanır. Dilimler ince ve eşit kalınlıkta olduğu için süslemede düzgün görünür ve fırında çabuk kızarır.",
 "### Zarın Soyulması",
 "Badem içleri kısa süre sıcak suda bekletilerek kahverengi zarı gevşetilir ve soyulur.",
 "### Dilimleme",
 "Zarı soyulan bademler, henüz hafif nemliyken ince dilimlere kesilir. Nem, bademin dilimlenirken kırılmasını önler.",
 "### Kurutma",
 "Dilimler kurutularak paketlenir. Kavrulmamıştır; istenirse kullanmadan önce fırında ya da tavada hafifçe kızartılır."], [
 "File badem, dilimli olduğu için tatlı süslemesinde ve tariflerde doğrudan kullanılır.",
 "### Pasta ve Kek Süslemesinde",
 "Pasta kenarlarına ve kek üstüne serpilir.",
 "### Fırın Tatlılarında",
 "Kurabiye, tart ve çöreklerin üzerine serpilip fırında birlikte kızartılır.",
 "### Kahvaltıda",
 "Yulaf, granola, yoğurt ve meyve kaselerine eklenir.",
 "### Salata ve Yemeklerde",
 "Kuru tavada hafifçe kızartılıp yeşil salatalara, pilav ve sebze yemeklerine serpilir.",
 "File badem, ince dilimli yapısıyla süslemede ve tariflerde kullanılan badem içidir."])

B["luks-karisik-cerez"] = u("Lüks Karışık Çerez", [
 "Lüks karışık çerez, **kaju, badem, fındık ve Antep fıstığından** oluşan bir kuruyemiş karışımıdır. Leblebi, ay çekirdeği gibi dolgu çerezleri içermez; dört kuruyemiş bir arada sunulur.",
 "### Kuruyemişlerin Hazırlanması",
 "Karışımdaki her kuruyemiş ayrı ayrı hazırlanır ve ayıklanır. Kaju, kaju meyvesinin ucundaki kabuktan çıkarılan çekirdektir. Badem ve fındık sert kabuklarından ayrılır; Antep fıstığı kabuklu olarak hazırlanır.",
 "### Karıştırma ve Paketleme",
 "Hazırlanan kuruyemişler bir araya getirilip karıştırılır ve paketlenir. Karışım oranı partiden partiye küçük farklar gösterebilir."], [
 "Lüks karışık çerez, dört farklı kuruyemişi tek tabakta sunmak isteyenler için hazırlanmıştır.",
 "### Çay ve Kahve Yanında",
 "Akşam çayında ve kahve saatinde çerez olarak yenir.",
 "### Misafir İkramında",
 "Kuruyemiş tabağında, ayrı ayrı kuruyemiş almaya gerek kalmadan sunulur.",
 "### Bayram ve Özel Günlerde",
 "Bayram, düğün ve yılbaşı ikramlarında tercih edilir.",
 "### Hediyede",
 "Kuruyemiş kutularında ve hediye sepetlerinde kullanılır.",
 "Lüks karışık çerez, kaju, badem, fındık ve Antep fıstığını bir arada sunan bir karışımdır."])

B["kirik-leblebi"] = u("Kırık Leblebi", [
 "Kırık leblebi, leblebi üretimi sırasında **ikiye ayrılan ya da kırılan tanelerden** oluşur. Leblebi, nohudun birkaç aşamada dinlendirilip kavrulmasıyla yapılır; bu işlem sırasında bazı taneler doğal olarak kırılır.",
 "### Nohudun Hazırlanması",
 "Nohutlar ayıklanır, hafifçe nemlendirilip dinlendirilir. Bu aşama nohudun kavurmaya hazır hâle gelmesini sağlar.",
 "### Kavurma",
 "Dinlenen nohutlar kavrulur, tekrar dinlendirilir ve yeniden kavrulur. Böylece nohut gevrekleşir ve leblebiye dönüşür.",
 "### Eleme",
 "Kavrulan leblebiler elenir; bütün taneler ayrılırken ikiye ayrılan ve kırılan taneler **kırık leblebi** olarak toplanır. Tadı bütün leblebiyle aynıdır."], [
 "Kırık leblebi, öğütülecek tariflerde bütün leblebiye göre daha pratik bir seçenektir.",
 "### Leblebi Tozunda",
 "Robotta ya da kahve değirmeninde öğütülerek leblebi tozu yapılır.",
 "### Tatlı ve Kurabiyede",
 "Leblebi tozu; leblebi helvası, kurabiye ve sütlü tatlılarda kullanılır.",
 "### Çerez Olarak",
 "Bütün leblebi gibi çerez olarak yenir.",
 "### Karışımlarda",
 "Granola, bar ve kuruyemiş karışımlarına eklenir.",
 "Kırık leblebi, öğütülecek tarifler için uygun, tadı bütün leblebiyle aynı bir çerezdir."])

B["makadamya-findigi"] = u("Makadamya Fındığı İçi", [
 "Makadamya, Avustralya kökenli makadamya ağacının meyvesidir. Çok sert bir kabuğu vardır; bu ürün kabuğu çıkarılmış **çiğ içtir**. Yumuşak, tereyağımsı bir dokusu ve hafif tatlı bir tadı vardır.",
 "### Hasat ve Kurutma",
 "Olgunlaşan meyveler toplanır, dıştaki yeşil kabuk ayrılır. Sert kabuklu çekirdekler nemini kaybedene kadar kurutulur.",
 "### Kırma",
 "Kurutma sonrası sert kabuk özel makinelerle kırılır ve içler kabuktan ayrılır.",
 "### Ayıklama ve Paketleme",
 "İçler kabuk parçalarından ayıklanır, **kavrulmadan ve tuzlanmadan** paketlenir. Yağ oranı yüksek olduğu için serin ve kuru yerde saklanmalıdır."], [
 "Çiğ makadamya, yumuşak dokusu sayesinde çerez olarak da tatlılarda da kullanılır.",
 "### Çerez Olarak",
 "Tek başına ya da kuruyemiş karışımlarında yenir.",
 "### Kurabiye ve Pastalarda",
 "Beyaz çikolatalı kurabiye, brownie ve pastalarda iri doğranarak kullanılır.",
 "### Evde Kavurma",
 "Fırında orta ısıda birkaç dakika kavrulur; bu sırada çabuk renk aldığı için dikkatle izlenmelidir.",
 "### Salata ve Kahvaltıda",
 "Doğranarak salatalara, yulafa ve yoğurda eklenir.",
 "Çiğ makadamya, yağlı ve yumuşak dokusuyla bilinen bir kuruyemiştir."])

B["makadamya-findigi-kabuklu"] = u("Kabuklu Makadamya Fındığı", [
 "Kabuklu makadamya, Avustralya kökenli makadamya ağacının meyvesinin **sert kabuğu içinde** gönderilen hâlidir. Makadamya kabuğu kuruyemişler arasında en serti olduğu için kabuğun üzerinde bir çentik açılır.",
 "### Hasat ve Kurutma",
 "Olgunlaşan meyveler toplanır, dıştaki yeşil kabuk ayrılır ve sert kabuklu çekirdekler kurutulur.",
 "### Çentik Açma",
 "Kurutulan çekirdeklerin sert kabuğuna ince bir çentik açılır. Bu çentik sayesinde kabuk evde bir anahtar ya da açacakla kolayca açılır.",
 "### Paketleme",
 "Çekirdekler kabuğuyla paketlenir. Kabuk içinde kaldığı için iç kısım havayla daha az temas eder ve tazeliğini daha uzun korur."], [
 "Kabuklu makadamya, kabuğu açılarak taze taze yenen bir kuruyemiştir.",
 "### Kabuğu Açma",
 "Çentiğe metal bir açacak ya da anahtar yerleştirilip çevrilir; kabuk ikiye ayrılır.",
 "### Çerez Olarak",
 "Kabuğu açıldıkça yenir; içi yumuşak ve tereyağımsıdır.",
 "### İkramda",
 "Kuruyemiş tabaklarında, kabuklu fıstık ve cevizle birlikte sunulur.",
 "### Hediyede",
 "Kuruyemiş kutularında ve hediye sepetlerinde kullanılır.",
 "Kabuklu makadamya, kabuğunda saklandığı için tazeliğini uzun süre koruyan bir kuruyemiştir."])

B["pikan-cevizi"] = u("Pikan Cevizi", [
 "Pikan cevizi, Kuzey Amerika kökenli **pikan ağacının (Carya illinoinensis)** meyvesidir. Cevizle aynı aileden gelir. İnce ve uzunca kabuğu, cevize göre daha tatlı ve yumuşak bir içi vardır.",
 "### Hasat ve Kurutma",
 "Sonbaharda olgunlaşan meyvelerin dış kabuğu açılır, cevizler ağaçtan düşer ve toplanır. Toplanan cevizler kurutulur.",
 "### Kırma ve İç Çıkarma",
 "Kurutulan cevizlerin ince kabuğu kırılır, içler kabuk ve iç zar parçalarından ayrılır.",
 "### Ayıklama ve Paketleme",
 "İçler ayıklanarak paketlenir. Yağ oranı yüksek olduğu için serin ve kuru yerde, ağzı kapalı saklanmalıdır."], [
 "Pikan cevizi, cevize göre daha tatlı tadıyla özellikle tatlılarda kullanılır.",
 "### Pikan Turtasında",
 "Amerikan mutfağının bilinen pikan turtasının temel malzemesidir.",
 "### Kek, Kurabiye ve Brownie'de",
 "İri doğranarak ya da bütün olarak hamura ve üstüne eklenir.",
 "### Çerez ve Kahvaltıda",
 "Tek başına, yoğurt ve yulafla ya da kahvaltı tabağında yenir.",
 "### Salatalarda",
 "Hafifçe kavrulup yeşil salatalara, peynirli ve meyveli salatalara eklenir.",
 "Pikan cevizi, cevize göre daha tatlı ve yumuşak tatlı bir kuruyemiştir."])

B["yer-fistigi-ici-kavrulmus-az-tuzlu"] = u("Yer Fıstığı İçi Kavrulmuş, Az Tuzlu", [
 "Yer fıstığı, adından da anlaşılacağı gibi **toprak altında olgunlaşan** bir baklagildir. Bitki çiçeklendikten sonra meyve sapları toprağa gömülür ve kabuklu fıstıklar toprak altında gelişir. Bu ürün, kabuğu ayrılmış, kavrulmuş ve **az tuzlu** yer fıstığı içidir.",
 "### Hasat ve Kurutma",
 "Bitkiler sökülür, fıstıklar tarlada kurutulur ve sapından ayrılır.",
 "### Kabuk Ayırma",
 "Kuruyan fıstıkların kabuğu kırılır, içler ayıklanır.",
 "### Kavurma ve Tuzlama",
 "İçler kavrulur ve az tuzlanır. 100 gramında yaklaşık 1-2 g tuz bulunur."], [
 "Kavrulmuş yer fıstığı içi, kabuk soymadan doğrudan yenen bir çerezdir.",
 "### Çerez Olarak",
 "Çay, maç ve film saatlerinde avuç avuç yenir.",
 "### Salata ve Asya Yemeklerinde",
 "İri doğranarak salatalara, erişte ve sebze sotelerine eklenir.",
 "### Tatlılarda",
 "Dondurma, kek ve çikolatalı tatlıların üstüne serpilir.",
 "### Fıstık Ezmesinde",
 "Robottan geçirilerek az tuzlu ev yapımı fıstık ezmesi hazırlanır.",
 "Kavrulmuş yer fıstığı içi, kabuksuz ve az tuzlu bir çerezdir."])

if __name__ == "__main__":
    for h, v in B.items(): print(f"{v['pw']:>4} {v['uw']:>4}  {v['ad']}  {' '.join(v['uyari'])}")
