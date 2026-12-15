# A grubu: baharat, tuz, tohum ve kuru biber (17 ürün). 2026-11-30.
# Kaynak: ürünün mevcut onaylı metni + genel ürün bilgisi (karabiber türlerinin işlenmesi, Seylan tarçını soyumu,
# Khewra tuz madeni, chia jel oluşumu vb.). Satıcıya özgü bilinmeyen bilgi (menşe, değirmen, tesis) yazılmadı.
import importlib.util, pathlib
d = pathlib.Path(__file__).parent
s = importlib.util.spec_from_file_location("o", d / "derin-metin-ortak.py"); o = importlib.util.module_from_spec(s); s.loader.exec_module(o)
u = o.urun
A = {}

A["beyaz-karabiber"] = u("Beyaz Karabiber", [
 "Beyaz karabiber, siyah karabiberle aynı bitkiden (Piper nigrum) gelir. Fark, tanenin toplandığı zamanda ve dış kabuğun soyulmasındadır. Siyah karabiber yeşilken toplanıp kabuğuyla kurutulur; beyaz karabiber için taneler dalında **tam olgunlaşana kadar** beklenir.",
 "### Islatma ve Kabuk Soyma",
 "Olgun taneler birkaç gün suda bekletilir. Bu sürede dış kabuk yumuşar ve tanenin üzerinden ayrılır. Kabuğu soyulan taneler yıkanır; geriye **açık krem renkli iç çekirdek** kalır.",
 "### Kurutma",
 "Soyulan taneler güneşte kurutulur. Kabuk ayrıldığı için siyah karabiberdeki keskin, reçinemsi koku azalır; tadı **daha yumuşak ve hafif topraksı** olur. Ürün tane hâlinde paketlenir."], [
 "Beyaz karabiber, yemeğin rengini bozmadan acılık vermek istenen tariflerde siyah karabiberin yerine kullanılır.",
 "### Beşamel ve Kremalı Soslarda",
 "Beşamel, kremalı makarna sosları ve peynirli soslarda siyah nokta bırakmaz.",
 "### Püre ve Çorbalarda",
 "Patates püresi, karnabahar çorbası ve kremalı çorbalarda açık rengi korur.",
 "### Balık ve Tavukta",
 "Haşlanmış ya da buğulama balık ve tavuk yemeklerinde hafif bir acılık verir.",
 "### Değirmende Öğütme",
 "Tane hâlinde gönderilir. Kullanmadan hemen önce değirmende öğütüldüğünde kokusu daha belirgin olur.",
 "Beyaz karabiber, açık renkli yemeklerde yumuşak bir biber tadı arayanlar için kullanılır."])

A["kirmizi-karabiber"] = u("Kırmızı Karabiber", [
 "Kırmızı karabiber, karabiber bitkisinin (Piper nigrum) **dalında tam olgunlaşıp kızaran** tanelerinden yapılır. Aynı bitkiden yeşilken toplanan taneler siyah karabibere, olgunlaşıp kabuğu soyulanlar beyaz karabibere dönüşür. Kırmızı karabiber ise olgun tane kabuğuyla birlikte kurutulduğu için bu ikisinden ayrılır.",
 "### Hasat",
 "Taneler dalda kızarana kadar bekletilir. Olgun taneler çabuk bozulduğu için toplandıktan sonra bekletilmeden işlenir.",
 "### Kurutma ve Ayıklama",
 "Toplanan taneler rengini koruyacak şekilde kurutulur, sap ve kırık tanelerden ayıklanır. Siyah karabibere göre **daha meyvemsi ve hafif tatlımsı** bir tadı vardır. Tane hâlinde paketlenir."], [
 "Kırmızı karabiber, karabiberin acılığını meyvemsi bir tatla birlikte vermek istenen yemeklerde kullanılır.",
 "### Et ve Balıkta",
 "Biftek, kuzu ve balık yemeklerinde iri çekilerek üstüne serpilir.",
 "### Sos ve Salatada",
 "Tereyağlı soslara, salata soslarına ve peynir tabaklarına eklenir.",
 "### Karışık Biber Değirmeninde",
 "Siyah, beyaz ve yeşil karabiberle karıştırılarak değirmene konur; hem renk hem tat çeşitliliği sağlar.",
 "### Değirmende Öğütme",
 "Tane hâlinde gönderilir. Kullanmadan hemen önce öğütüldüğünde meyvemsi kokusu daha iyi hissedilir.",
 "Kırmızı karabiber, tam olgunlaşmış karabiber tanesinin kabuğuyla kurutulmuş hâlidir."])

A["yesil-karabiber"] = u("Yeşil Karabiber", [
 "Yeşil karabiber, karabiber tanelerinin **olgunlaşmadan, yeşilken** toplanmasıyla elde edilir. Siyah karabiber de yeşil toplanır; ancak güneşte uzun süre kurutulduğu için kabuğu kararır. Yeşil karabiberde amaç bu kararmayı önleyip tanenin taze rengini ve tadını korumaktır.",
 "### Hasat",
 "Taneler henüz sertleşmeden, salkım hâlinde toplanır ve saplarından ayrılır.",
 "### Rengi Koruyarak Kurutma",
 "Toplanan taneler kararmaması için kısa sürede kurutulur. Böylece yeşil rengi korunur; tadı siyah karabibere göre **daha hafif, taze ve otsu** olur. Tane hâlinde paketlenir."], [
 "Yeşil karabiber, hafif ve taze bir biber tadının istendiği soslarda ve et yemeklerinde kullanılır.",
 "### Biber Soslarında",
 "Kremalı biber sosu ve tereyağlı soslarda tane ya da hafif ezilmiş olarak kullanılır.",
 "### Et ve Tavukta",
 "Biftek, bonfile ve tavuk göğsünün üstüne ezilerek bastırılır.",
 "### Balık ve Deniz Ürünlerinde",
 "Limonlu ve tereyağlı balık soslarına hafif bir acılık verir.",
 "### Karışık Biber Değirmeninde",
 "Siyah, beyaz ve kırmızı karabiberle karıştırılarak değirmende öğütülür.",
 "Yeşil karabiber, karabiber ailesinin en hafif ve taze tatlı olanıdır."])

A["cemen-otu"] = u("Çemen Otu", [
 "Çemen otu (Trigonella foenum-graecum), baklagiller ailesinden bir bitkidir. Satılan kısmı, bitkinin uzun kapsüllerinin içinde oluşan **küçük, sert ve sarı renkli tohumlarıdır**. Tohumların kendine özgü, hafif acımsı ve yoğun bir kokusu vardır.",
 "### Hasat ve Harman",
 "Bitki olgunlaşıp kapsüller kuruduğunda biçilir. Kurutulan bitki harmanlanarak tohumlar kapsüllerden ayrılır.",
 "### Ayıklama ve Paketleme",
 "Tohumlar sap, toz ve kırık tanelerden ayıklanıp elenir. Öğütülmüş çemen kokusunu çabuk kaybettiği için ürün **tane hâlinde** paketlenir; kullanmadan önce öğütülür."], [
 "Çemen otu, Anadolu'da en çok pastırma çemeninde bilinir; az miktarda kullanıldığında yemeklere derin bir koku verir.",
 "### Pastırma Çemeninde",
 "Öğütülmüş çemen; kırmızı biber, sarımsak ve suyla karıştırılarak pastırmanın üzerini kaplayan çemen hamuru yapılır.",
 "### Çemen Ezmesinde",
 "Aynı karışım kahvaltıda ekmeğe sürülen çemen ezmesi olarak da hazırlanır.",
 "### Sebze Yemekleri ve Körilerde",
 "Tohumlar kuru tavada hafifçe kavrulup öğütülür; köri karışımlarına ve sebze yemeklerine eklenir. Kavurma acımsı tadı yumuşatır.",
 "### Turşu ve Baharat Karışımlarında",
 "Az miktarda turşu kurarken ve baharat karışımlarında kullanılır.",
 "Çemen otu, tadı güçlü olduğu için çok az miktarla kullanılan bir baharattır."])

A["chia-tohumu"] = u("Chia Tohumu", [
 "Chia tohumu, Meksika ve Orta Amerika kökenli **Salvia hispanica** bitkisinin küçük, gri-siyah benekli tohumlarıdır. Tohumun dış yüzeyi sıvıyla temas edince su tutar ve çevresinde **jelimsi bir tabaka** oluşturur. Chia'yı mutfakta kullanışlı yapan özellik budur.",
 "### Hasat",
 "Bitkinin çiçek başakları olgunlaşıp kuruduğunda biçilir. Kurutulan başaklar harmanlanarak tohumlar ayrılır.",
 "### Eleme ve Paketleme",
 "Tohumlar elenerek sap ve kabuk parçalarından temizlenir. Herhangi bir işlem görmeden, çiğ ve bütün tane olarak paketlenir. Tohumun tadı nötre yakındır; eklendiği tarifin tadını belirgin biçimde değiştirmez."], [
 "Chia tohumu, sıvıyı çekip koyulaştırma özelliği sayesinde kahvaltılıklarda ve hamur işlerinde kullanılır.",
 "### Chia Pudingde",
 "Yaklaşık 3 yemek kaşığı chia, 1 su bardağı süt ya da yoğurtla karıştırılıp buzdolabında birkaç saat bekletilir. Üzerine meyve eklenerek servis edilir.",
 "### Yulaf ve Granolada",
 "Gece bekletilen yulafa, granolaya ve yoğurda serpilir.",
 "### Smoothie ve İçeceklerde",
 "Smoothie ve limonataya eklenir; birkaç dakika bekleyince içeceğe hafif bir kıvam verir.",
 "### Hamur İşlerinde",
 "Ekmek, kraker ve kek hamuruna eklenir. 1 yemek kaşığı chia ile 3 yemek kaşığı su karıştırılıp bekletildiğinde bazı tariflerde yumurta yerine bağlayıcı olarak kullanılır.",
 "Chia tohumu, sıvıyla şişip jel kıvamı aldığı için hem puding hem hamur işlerinde iş gören bir tohumdur."])

A["isirgan-tohumu"] = u("Isırgan Tohumu", [
 "Isırgan tohumu, ısırgan otunun (Urtica dioica) çiçeklenmesinden sonra oluşan **küçük, yeşilimsi-kahverengi tohumlarıdır**. Tohumlar yaz sonunda bitkinin uçlarında sarkık salkımlar hâlinde olgunlaşır.",
 "### Toplama",
 "Tohum salkımları olgunlaştığında bitkinin uçlarından kesilerek toplanır. Isırgan otunun yakıcı tüyleri nedeniyle toplama eldivenle yapılır.",
 "### Kurutma ve Eleme",
 "Salkımlar gölgede, havadar bir yerde kurutulur. Kuruyan salkımlar elenerek tohumlar sap, yaprak ve tüy parçalarından ayrılır. Temizlenen tohumlar tane hâlinde paketlenir. Kurutulmuş tohumda yakıcılık kalmaz."], [
 "Isırgan tohumu, hafif otsu ve fındıksı tadıyla kahvaltılıklara ve hamur işlerine eklenir.",
 "### Kahvaltıda",
 "Yoğurt, yulaf, granola ve meyve kaselerinin üstüne serpilir.",
 "### Salatada",
 "Yeşil salatalara ve tahıl salatalarına bir çay kaşığı kadar eklenir.",
 "### Ekmek ve Krakerde",
 "Ev yapımı ekmek, kraker ve galeta hamuruna katılır ya da üstüne serpilir.",
 "### Tohum Karışımlarında",
 "Chia, keten ve kabak çekirdeğiyle karıştırılarak kahvaltılık tohum karışımı hazırlanır.",
 "Isırgan tohumu, kahvaltılıklara ve hamur işlerine az miktarda eklenen otsu tatlı küçük bir tohumdur."])

A["kakule"] = u("Kakule", [
 "Kakule (Elettaria cardamomum), zencefilgiller ailesinden çok yıllık bir bitkinin **yeşil tohum kapsülleridir**. Her kapsülün içinde küçük, siyah ve çok kokulu tohumlar bulunur. Baharatın kokusunu veren bu tohumlardır; kapsül ise kokuyu koruyan bir kılıf görevi görür.",
 "### Hasat",
 "Kapsüller tam olgunlaşıp açılmadan, yeşilken elle toplanır. Bitki uzun bir dönem boyunca kapsül verdiği için hasat birkaç kez tekrarlanır.",
 "### Kurutma ve Seçme",
 "Toplanan kapsüller yeşil rengini koruyacak şekilde kurutulur, ardından boyutuna ve rengine göre ayrılır. Kapsüller **bütün hâlde** paketlenir; tohum kapsül içinde kaldıkça kokusunu daha uzun korur."], [
 "Kakule, güçlü ve ferah kokusu nedeniyle birkaç tane ile kullanılan bir baharattır.",
 "### Türk ve Arap Kahvesinde",
 "Bir iki kapsül hafifçe ezilip kahveyle birlikte cezveye konur. Arap kahvesinde kakule temel baharattır.",
 "### Sütlü Tatlılarda",
 "Sütlaç, muhallebi ve keşkülde süt pişerken eklenir, servis öncesi çıkarılır.",
 "### Pilav ve Et Yemeklerinde",
 "Pirinç pilavı, biryani ve etli yemeklerde pişirme sırasında bütün olarak kullanılır.",
 "### Hamur İşlerinde",
 "Kapsül açılıp tohumlar öğütülür; çörek, kurabiye ve tarçınlı rulolarda kullanılır.",
 "Kakule, az miktarla yemeğe belirgin bir koku veren bütün kapsül hâlinde bir baharattır."])

A["mahlep-tane"] = u("Mahlep Tane", [
 "Mahlep, idris ağacının (Prunus mahaleb) küçük, koyu renkli meyvelerinin **çekirdek içidir**. Kiraz ailesinden olan bu ağacın meyvesi yenmez; değerli olan, çekirdeğin içindeki badem kokulu küçük tanedir.",
 "### Toplama ve Çekirdek Ayırma",
 "Olgunlaşan meyveler toplanır, etli kısmı ayrılarak çekirdekler temizlenir ve kurutulur.",
 "### Kırma ve Ayıklama",
 "Kuruyan çekirdekler kırılarak içleri çıkarılır. Açık kahverengi iç taneler kabuk parçalarından ayıklanır ve **tane hâlinde** paketlenir. Öğütülmüş mahlep kokusunu çabuk kaybettiği için kullanmadan hemen önce öğütülmesi önerilir."], [
 "Mahlep, Anadolu mutfağında özellikle çörek ve bayram hamur işlerinde kullanılan, hafif acımsı badem kokulu bir baharattır.",
 "### Çöreklerde",
 "Paskalya çöreği, ay çöreği ve kandil simidinin hamuruna öğütülerek eklenir.",
 "### Poğaça ve Açmada",
 "Mayalı hamurlara az miktarda katıldığında hamura kendine özgü kokusunu verir.",
 "### Kurabiyelerde",
 "Tuzlu ve tatlı kurabiye hamurlarında kullanılır.",
 "### Taze Öğütme",
 "Tane hâlinde saklanır, kahve değirmeninde ya da havanda kullanılacağı kadar öğütülür. Ölçü genellikle 1 kg una 1 tatlı kaşığı civarındadır.",
 "Mahlep tane, çörek ve hamur işlerine koku vermek için taze öğütülerek kullanılan bir baharattır."])

A["mor-reyhan"] = u("Mor Reyhan", [
 "Mor reyhan, fesleğenin (Ocimum basilicum) **mor yapraklı** bir çeşididir. Güneydoğu ve Ege'de bahçelerde yetiştirilir; yaprakları yeşil fesleğenden daha koyu renkli ve kokusu daha keskindir.",
 "### Hasat",
 "Yaprak ve uçlar, bitki çiçeklenmeye başlamadan önce kokusunun en yoğun olduğu dönemde toplanır.",
 "### Gölgede Kurutma",
 "Toplanan reyhan, rengini ve kokusunu kaybetmemesi için güneş görmeyen havadar bir yerde kurutulur. Kuruyan yapraklar saplarından ayıklanıp paketlenir. Bu ürün yemeklik kullanım için ayrılmıştır; çay için seçilen hâli ayrı bir üründür."], [
 "Mor reyhan, domatesli yemeklere, salatalara ve şerbetlere kendine özgü kokusunu verir.",
 "### Domatesli Yemeklerde",
 "Domates sosu, menemen ve sebze yemeklerine pişirmenin sonunda serpilir.",
 "### Salata ve Mezede",
 "Çoban salatası, yoğurtlu mezeler ve peynir tabaklarında kullanılır.",
 "### Reyhan Şerbetinde",
 "Sıcak suda demlenip süzülür, şeker ve limonla tatlandırılarak soğuk şerbet yapılır.",
 "### Zeytinyağı ve Soslarda",
 "Zeytinyağında bekletilerek kokulu yağ ve salata sosu hazırlanır.",
 "Mor reyhan, Güneydoğu mutfağında hem yemekte hem şerbette kullanılan kokulu bir ottur."])

A["sarimsak-tozu"] = u("Sarımsak Tozu", [
 "Sarımsak tozu, kurutulmuş sarımsağın ince öğütülmüş hâlidir. Taze sarımsağın tadını verir; soyma, doğrama gerektirmez ve uzun süre saklanır.",
 "### Soyma ve Dilimleme",
 "Sarımsak başları dişlerine ayrılır, kabukları soyulur ve ince dilimlenir.",
 "### Kurutma ve Öğütme",
 "Dilimler düşük ısıda, nemini tamamen kaybedene kadar kurutulur. Yüksek ısı sarımsağı acılaştırıp kararttığı için kurutma yavaş yapılır. Kuruyan dilimler öğütülür ve elenerek **ince toz** hâline getirilir. Ölçü olarak yaklaşık 1/8 çay kaşığı sarımsak tozu 1 diş taze sarımsağa karşılık gelir."], [
 "Sarımsak tozu, harca su bırakmadan sarımsak tadı vermek istenen tariflerde kullanılır.",
 "### Marinasyonda",
 "Et, tavuk ve sebze marinasyonlarında yağ ve baharatlarla karıştırılır; harca eşit dağılır.",
 "### Köfte ve Kıymalı Harçlarda",
 "Köfte, kebap ve kıymalı börek harcına taze sarımsak yerine eklenir.",
 "### Yoğurtlu Sos ve Çorbalarda",
 "Cacık, yoğurtlu soslar ve çorbalarda kullanılır.",
 "### Baharat Karışımlarında",
 "Patates, cips ve kızartma baharatı gibi kuru karışımların temel malzemelerinden biridir.",
 "Sarımsak tozu, taze sarımsağın pratik ve uzun saklanan bir hâlidir."])

A["sogan-tozu"] = u("Soğan Tozu", [
 "Soğan tozu, kurutulmuş kuru soğanın ince öğütülmüş hâlidir. Soğanın tadını harca su bırakmadan verir; doğrama gerektirmez.",
 "### Soyma ve Doğrama",
 "Kuru soğanlar soyulur ve ince dilimlenir ya da doğranır.",
 "### Kurutma ve Öğütme",
 "Dilimler düşük ısıda, içinde nem kalmayana kadar kurutulur. Kuruyan soğan öğütülüp elenerek **ince toz** hâline getirilir. Ölçü olarak yaklaşık 1 yemek kaşığı soğan tozu 1 orta boy soğana karşılık gelir. Toz nem çektiği için ağzı kapalı kapta saklanmalıdır."], [
 "Soğan tozu, özellikle harcın sulanmasının istenmediği tariflerde taze soğanın yerine kullanılır.",
 "### Köfte Harcında",
 "Köfte ve hamburger köftesine eklendiğinde harç su salmaz, köfte dağılmaz.",
 "### Marinasyonda",
 "Et ve tavuk marinasyonunda yağ, yoğurt ve baharatla karıştırılır.",
 "### Sos ve Çorbalarda",
 "Domates sosu, kremalı soslar ve çorbalarda pişirmenin herhangi bir aşamasında eklenebilir.",
 "### Baharat Karışımlarında",
 "Sarımsak tozu ve kırmızı tozbiberle birlikte kızartma ve ızgara baharatı yapılır.",
 "Soğan tozu, yemeğe soğan tadını su bırakmadan veren pratik bir baharattır."])

A["himalaya-tuzu-iri"] = u("Himalaya Tuzu İri", [
 "Himalaya tuzu, Pakistan'ın Pencap bölgesindeki tuz madenlerinden çıkarılan **pembe renkli kaya tuzudur**. Bu tuz yatakları, çok eski bir denizin kuruması sonucu oluşmuş ve zamanla toprağın derinliklerinde kalmıştır. Tuzun pembe rengi, içindeki eser miktardaki minerallerden gelir.",
 "### Madenden Çıkarma",
 "Tuz, kaya bloklar hâlinde madenden çıkarılır.",
 "### Kırma ve Eleme",
 "Bloklar kırılıp yıkanmadan kurutulur ve elekten geçirilerek boyutuna göre ayrılır. Bu ürün **iri taneli** hâlidir; tuz değirmeninde öğütülmeye uygundur. İçine akışkanlık verici ya da başka bir madde eklenmez."], [
 "İri Himalaya tuzu, değirmende taze öğütülerek ya da pişirmede tane hâlinde kullanılır.",
 "### Tuz Değirmeninde",
 "Değirmene doldurulup yemeğin üzerine istenen incelikte öğütülür.",
 "### Pişirmede",
 "Makarna ve haşlama suyuna, çorbalara ve tencere yemeklerine tane hâlinde atılır.",
 "### Turşu ve Salamurada",
 "Turşu suyu ve salamura hazırlığında kullanılır.",
 "### Izgarada",
 "Et ve sebze ızgarasının üzerine iri taneli olarak serpilir.",
 "İri Himalaya tuzu, değirmende öğütülerek kullanılan pembe bir kaya tuzudur."])

A["himalaya-tuzu-toz"] = u("Himalaya Tuzu Toz", [
 "Himalaya tuzu, Pakistan'ın Pencap bölgesindeki tuz madenlerinden çıkarılan **pembe renkli kaya tuzudur**. Çok eski bir denizin kurumasıyla oluşan yataklardan çıkarılır; pembe rengi içindeki eser minerallerden gelir.",
 "### Madenden Çıkarma",
 "Tuz, kaya bloklar hâlinde madenden çıkarılır ve kırılır.",
 "### Öğütme ve Eleme",
 "Kırılan tuz ince öğütülür ve elekten geçirilerek **toz hâline** getirilir. İnce olduğu için tuzluktan doğrudan kullanılır ve yemeğe hızla karışır. İçine akışkanlık verici ya da başka bir madde eklenmez; nemli ortamda topaklanabilir, bu doğaldır."], [
 "Toz Himalaya tuzu, sofra tuzunun kullanıldığı her yerde doğrudan kullanılır.",
 "### Sofrada",
 "Tuzluktan salata, yumurta ve yemeklerin üzerine serpilir.",
 "### Hamur İşlerinde",
 "Ekmek, börek ve kurabiye hamurunda ölçülerek kullanılır; ince olduğu için hamura eşit dağılır.",
 "### Pişirmede",
 "Tencere yemekleri, çorba ve soslarda kullanılır.",
 "### Topaklanmaya Karşı",
 "Ağzı kapalı kapta saklanmalıdır; tuzluğa birkaç pirinç tanesi koymak nemi çeker.",
 "Toz Himalaya tuzu, sofrada ve mutfakta doğrudan kullanılan ince pembe kaya tuzudur."])

A["kabuk-tarcin"] = u("Tarçın Kabuk", [
 "Kabuk tarçın, tarçın ağacının (Cinnamomum) **kurutulmuş iç kabuğudur**. Bu ürün, Seylan tarçınına göre daha kalın ve sert kabuklu olan, kokusu daha keskin tarçındır.",
 "### Kabuk Soyma",
 "Ağacın dalları kesilir, dış kabuk kazınarak ayrılır ve altındaki kokulu iç kabuk şeritler hâlinde soyulur.",
 "### Kurutma",
 "Soyulan kabuklar kurutulur. Kurudukça kendiliğinden **rulo** hâline gelir. Kurumuş rulolar belirli boylarda kesilerek çubuk hâlinde paketlenir. Kabuk tarçın, toz tarçına göre kokusunu daha uzun korur ve yemeğe daha yavaş verir."], [
 "Kabuk tarçın, pişirme sırasında kokusunu yavaş yavaş bırakması istenen tariflerde bütün olarak kullanılır.",
 "### Sıcak İçeceklerde",
 "Salep, ıhlamur, sıcak süt ve elma çayına çubuk hâlinde atılır.",
 "### Komposto ve Hoşafta",
 "Komposto, hoşaf ve ayva tatlısı pişerken suya eklenir.",
 "### Sütlü Tatlılarda",
 "Sütlaç ve aşure pişirilirken kullanılır, servis öncesi çıkarılır.",
 "### Pilav ve Et Yemeklerinde",
 "Etli pilav, iç pilav ve et yemeklerinde pişirme suyuna eklenir.",
 "Kabuk tarçın, toz tarçına göre kokusunu daha yavaş ve yumuşak veren bütün tarçındır."])

A["seylan-tarcini-kabuk"] = u("Seylan Tarçını Kabuk", [
 "Seylan tarçını (Cinnamomum verum), Sri Lanka'da yetişen tarçın ağacından elde edilir ve \"gerçek tarçın\" olarak da bilinir. Sıradan kabuk tarçından farkı, **kâğıt inceliğindeki kabukların kat kat sarılmasıyla** oluşan yapısıdır.",
 "### Dalların Hasadı",
 "Ağacın genç sürgünleri kesilir. Dış kabuk ince bir bıçakla kazınarak temizlenir.",
 "### İç Kabuğun Soyulması",
 "Altındaki ince iç kabuk, dalın etrafından uzun şeritler hâlinde soyulur.",
 "### Sarma ve Kurutma",
 "Soyulan ince kabuklar iç içe yerleştirilerek **kat kat çubuklar** oluşturulur ve gölgede kurutulur. Ortaya çıkan çubuklar kırılgan ve açık renklidir; kokusu sıradan tarçına göre daha yumuşak ve tatlımsıdır."], [
 "Seylan tarçını, yumuşak kokusu ve ince yapısıyla tatlılarda ve içeceklerde tercih edilir.",
 "### Sütlü Tatlılarda",
 "Sütlaç, muhallebi ve keşkülde süt pişerken eklenir.",
 "### Kahve ve İçeceklerde",
 "Türk kahvesi, filtre kahve, salep ve sıcak çikolataya çubuk hâlinde ya da öğütülerek eklenir.",
 "### Ev Yapımı Toz Tarçın",
 "İnce ve kırılgan olduğu için kahve değirmeninde kolayca öğütülür; taze öğütülmüş toz tarçın elde edilir.",
 "### Fırın Tatlılarında",
 "Elmalı turta, kurabiye ve tarçınlı rulolarda öğütülerek kullanılır.",
 "Seylan tarçını, kat kat ince kabuğu ve yumuşak kokusuyla sıradan kabuk tarçından ayrılır."])

A["uzum-cekirdegi"] = u("Üzüm Çekirdeği", [
 "Üzüm çekirdeği, üzümün işlenmesi sırasında meyveden ayrılan **çekirdeklerin kurutulmuş hâlidir**. Pekmez, şıra ve meyve suyu yapımında üzüm sıkıldıktan sonra kabuk ve çekirdekler geriye kalır; çekirdekler buradan ayrılır.",
 "### Ayırma ve Yıkama",
 "Sıkma işleminden kalan posa elenerek çekirdekler kabuktan ayrılır ve yıkanır.",
 "### Kurutma ve Eleme",
 "Yıkanan çekirdekler güneşte ya da havadar bir yerde iyice kurutulur, ardından elenerek toz ve kabuk parçalarından temizlenir. Ürün **tane hâlinde** paketlenir. Sert bir tohum olduğu için kullanmadan önce öğütülmesi gerekir."], [
 "Üzüm çekirdeği, öğütülerek toz hâline getirilir ve çeşitli tariflere az miktarda eklenir.",
 "### Öğütme",
 "Çekirdekler sert olduğu için güçlü bir kahve değirmeninde ya da baharat değirmeninde öğütülür. Toz, ağzı kapalı kapta saklanır.",
 "### Kahvaltıda",
 "Öğütülmüş toz bal, pekmez ya da yoğurtla karıştırılarak kullanılır.",
 "### Hamur İşlerinde",
 "Ekmek ve kurabiye hamuruna az miktarda eklenir; hamura koyu bir renk ve hafif buruk bir tat verir.",
 "### Smoothie ve İçeceklerde",
 "Bir çay kaşığı kadarı smoothie'ye karıştırılır.",
 "Üzüm çekirdeği, öğütülerek kullanılan, tane hâlinde gönderilen kurutulmuş çekirdektir."])

A["kirmizi-cin-biber-kurusu"] = u("Kırmızı Cin Biber Kurusu", [
 "Cin biber, küçük, ince ve **acılığı yüksek** kırmızı bir biber çeşididir. Kurutulduğunda acılığını uzun süre korur ve az miktarı yemeğe belirgin bir acılık verir.",
 "### Hasat",
 "Biberler dalında tam olgunlaşıp kızardığında toplanır. Olgun biberin rengi canlı kırmızıdır.",
 "### Güneşte Kurutma",
 "Toplanan biberler ipe dizilerek ya da serilerek güneşte kurutulur. Kuruma sırasında biberin rengi koyulaşır, kabuğu incelir ve kolayca kırılır hâle gelir. Kuruyan biberler ayıklanıp **bütün olarak** paketlenir."], [
 "Kırmızı cin biber kurusu, yemeklere ve soslara acılık vermek için az miktarda kullanılır.",
 "### Tencere Yemeklerinde",
 "Bir iki biber bütün olarak yemeğe atılır, pişince çıkarılır; böylece acılık kontrol altında kalır.",
 "### Kızdırma Yağında",
 "Tereyağı ya da zeytinyağında kısa süre kızdırılır, mantı, çorba ve yoğurtlu yemeklerin üzerine dökülür.",
 "### Turşuda",
 "Turşu kavanozuna bir iki biber eklenerek turşuya acılık verilir.",
 "### Acı Yağ ve Pul Biberde",
 "Zeytinyağında bekletilerek acı yağ yapılır ya da havanda dövülerek ev yapımı pul biber hazırlanır.",
 "Cin biber kurusu, çok az miktarla yemeğe belirgin acılık veren bir kuru biberdir."])

if __name__ == "__main__":
    for h, v in A.items(): print(f"{v['pw']:>4} {v['uw']:>4}  {v['ad']}  {' '.join(v['uyari'])}")
