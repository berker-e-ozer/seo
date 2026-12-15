# A grubu: baharat, tuz, tohum, kuru biber (chia hariç, o örnek dosyasında). 2026-12-01.
import importlib.util, pathlib
d = pathlib.Path(__file__).parent
s = importlib.util.spec_from_file_location("y", d / "yeni-metin-ortak.py"); y = importlib.util.module_from_spec(s); s.loader.exec_module(y)
u = y.urun
T, KAYNAK = {}, {}
PAKET = "Satıcı verisi: ürün açıklamasındaki tanım ve paket bilgisi (taslak-metinler-duz-2026-11-30.txt)"

T["beyaz-karabiber"] = u("Beyaz Karabiber", [
 "Beyaz karabiber, siyah karabiberle aynı bitkinin (Piper nigrum) tanesidir. Siyah karabiber yeşilken toplanıp kabuğuyla kurutulur. Beyaz karabiber için olgun taneler suda bekletilir, yumuşayan dış kabuk soyulur ve geriye kalan açık renkli çekirdek kurutulur.",
 "### Beyaz karabiberin tadı siyahtan farklı mı?",
 "Farklıdır. Kabuğu soyulduğu için siyah karabiberdeki keskin koku azalır, tadı daha yumuşak ve hafif topraksı olur. Acılığı ise korunur.",
 "### Tane beyaz karabiber nasıl öğütülür?",
 "Biber değirmeninde ya da havanda, kullanacağınız kadar öğütün. Toz hâlde beklerse kokusu çabuk kaçar.",
], [
 "Beyaz karabiber, yemeğin rengini değiştirmeden biber tadı vermek istediğinizde kullanılır. Açık renkli sos ve çorbalarda siyah noktalar bırakmaz.",
 "### Beyaz karabiber hangi yemeklere konur?",
 "Beşamel sos, patates püresi, karnabahar ve kremalı çorbalar, tavuk sote ve buğulama balık en çok kullanıldığı yemeklerdir.",
 "### Siyah karabiber yerine aynı miktarda kullanılır mı?",
 "Kullanılır. Acılığı benzer olduğu için tarifteki ölçüyü değiştirmenize gerek yoktur; kokusu daha hafif kalır.",
 "### Beyaz karabiber nasıl saklanır?",
 "Tane hâlinde, ağzı kapalı bir kavanozda ve güneş almayan bir dolapta saklayın.",
])
KAYNAK["beyaz-karabiber"] = [PAKET, "Üretim (olgun tanenin suda bekletilip kabuğunun soyulması, water retting): J Sci Food Agric derlemesi doi:10.1002/jsfa.9481; celkau.in Pepper processing"]

T["kirmizi-karabiber"] = u("Kırmızı Karabiber", [
 "Kırmızı karabiber, karabiber bitkisinin dalında tam olgunlaşıp kızaran tanelerinin kurutulmuş hâlidir. Aynı bitkiden yeşilken toplanan taneler siyah karabiber, olgunlaşıp kabuğu soyulanlar beyaz karabiber olur. Kırmızı karabiber olgun tanenin kabuğuyla birlikte kurutulmasıyla elde edilir.",
 "### Kırmızı karabiberin tadı nasıldır?",
 "Siyah karabiberin acılığını taşır, olgun kabuğu sayesinde tadında hafif meyvemsi bir yan da bulunur.",
 "### Kırmızı karabiber nasıl öğütülür?",
 "Tane hâlinde gelir. Değirmende iri çekerseniz rengi yemeğin üzerinde görünür; ince çekerseniz soslara karışır.",
], [
 "Kırmızı karabiber hem tat hem renk için kullanılır. Yemeğin üzerine iri çekildiğinde kırmızı tanecikler görünür.",
 "### Kırmızı karabiber hangi yemeklere yakışır?",
 "Izgara et, biftek, somon ve tereyağlı soslarda kullanılır. Peynir tabağına ve salata sosuna da az miktar eklenir.",
 "### Karışık biber değirmenine konur mu?",
 "Konur. Siyah, beyaz ve yeşil karabiberle karıştırıldığında değirmenden hem renkli hem farklı kokulu bir karışım çıkar.",
 "### Kırmızı karabiber nasıl saklanır?",
 "Rengini korumak için ışık almayan, ağzı kapalı bir kapta saklayın.",
])
KAYNAK["kirmizi-karabiber"] = [PAKET + " (tanım: dalında olgunlaşıp kızaran karabiber tanesi)", "Siyah/beyaz/yeşil karabiberin aynı bitkiden olması: celkau.in Pepper processing; J Sci Food Agric doi:10.1002/jsfa.9481"]

T["yesil-karabiber"] = u("Yeşil Karabiber", [
 "Yeşil karabiber, karabiber tanelerinin olgunlaşmadan, yeşilken toplanmasıyla elde edilir. Siyah karabiber de yeşil toplanır ama güneşte uzun süre kurutulurken kabuğu kararır. Yeşil karabiber bu kararma olmadan kurutulur, böylece rengi ve taze tadı korunur.",
 "### Yeşil karabiberin tadı nasıldır?",
 "Siyah karabibere göre daha hafif ve taze bir acılığı vardır. Kokusunda otsu bir yan bulunur.",
 "### Kuru yeşil karabiber kullanmadan önce ıslatılır mı?",
 "Soslarda kullanacaksanız ılık suda kısa süre bekletebilirsiniz; tane yumuşar, rengi canlanır. Değirmende öğütecekseniz ıslatmayın.",
], [
 "Yeşil karabiber en çok kremalı biber sosunda kullanılır. Hafif acılığı et ve tavukla iyi eşleşir.",
 "### Yeşil biber sosu nasıl yapılır?",
 "Tereyağında bir tutam yeşil karabiber hafifçe ezilip çevrilir, üzerine krema eklenip koyulaşana kadar pişirilir. Biftek ve bonfile üzerine dökülür.",
 "### Yeşil karabiber başka nerede kullanılır?",
 "Tavuk göğsü, limonlu balık sosları ve karışık biber değirmeninde kullanılır.",
 "### Yeşil karabiber nasıl saklanır?",
 "Ağzı kapalı, ışık almayan bir kavanozda saklayın. Işık yeşil rengi soldurur.",
])
KAYNAK["yesil-karabiber"] = [PAKET, "Yeşil karabiberin rengini koruyacak şekilde kurutulması ve ılık suda bekletilince taze rengine dönmesi: celkau.in Pepper processing"]

T["cemen-otu"] = u("Çemen Otu", [
 "Çemen otu, çemen bitkisinin (Trigonella foenum-graecum) küçük, sert ve sarı renkli tohumudur. Pastırma çemeninin temel baharatıdır. Tane hâlinde gönderilir; öğütülmüş çemen kokusunu çabuk kaybettiği için kullanmadan önce öğütülür.",
 "### Çemen otu nasıl öğütülür?",
 "Tohumlar çok serttir. Güçlü bir baharat değirmeninde ya da kahve değirmeninde öğütün. Kuru tavada birkaç dakika hafifçe kavurursanız hem kolay öğütülür hem acımsı tadı yumuşar.",
 "### Pastırma çemeni nasıl hazırlanır?",
 "Öğütülmüş çemen, tatlı toz kırmızı biber ve dövülmüş sarımsakla karıştırılır, su eklenerek sürülebilir bir hamur yapılır. Hamur bir süre dinlenince koyulaşır.",
], [
 "Çemen otunun kendine özgü, hafif acımsı ve yoğun bir kokusu vardır. Az miktarı yemeğe belirgin bir koku verir.",
 "### Çemen otu en çok nerede kullanılır?",
 "Pastırmanın üzerini kaplayan çemen hamurunda ve kahvaltıda ekmeğe sürülen çemen ezmesinde kullanılır.",
 "### Çemen otu yemeklere konur mu?",
 "Konur. Kavrulup öğütülen çemen köri karışımlarına, mercimek ve sebze yemeklerine çay kaşığıyla eklenir. Fazlası yemeğe acılık verir.",
 "### Çemen otu nasıl saklanır?",
 "Tane hâlinde, ağzı kapalı bir kapta saklayın. Öğütülmüş hâlini birkaç hafta içinde kullanın.",
])
KAYNAK["cemen-otu"] = [PAKET + " (pastırma çemeninin temel baharatı, tane gönderim, öğütülerek kullanım)", "Pastırma çemeni malzemeleri (çemen, toz kırmızı biber, sarımsak, su): yaygın tarifler, ör. instagram.com/popular/pastırmalı-çemen; youtube.com/watch?v=sLZScFnAdT8"]

T["isirgan-tohumu"] = u("Isırgan Tohumu", [
 "Isırgan tohumu, ısırgan otunun (Urtica dioica) kurutulmuş küçük tohumudur. Tohumlar bitkinin uçlarındaki salkımlarda oluşur; salkımlar kurutulup elenerek tohumlar ayrılır. Isırgan otunun yakıcı tüyleri yapraklarda ve saplardadır, kurutulmuş tohum yakmaz.",
 "### Isırgan tohumu pişirilmeden yenir mi?",
 "Yenir. Tohumlar küçük ve yumuşaktır, ıslatmaya ya da öğütmeye gerek yoktur. Yemeğin üzerine serpmeniz yeterlidir.",
 "### Ne kadar kullanılır?",
 "Bir kase yoğurda ya da salataya bir çay kaşığı kadar eklemek yaygındır. Tadı hafif olduğu için yemeğin tadını değiştirmez.",
], [
 "Isırgan tohumunun hafif otsu, fındığı andıran bir tadı vardır. En çok kahvaltılıklara ve hamur işlerine eklenir.",
 "### Isırgan tohumu kahvaltıda nasıl kullanılır?",
 "Yoğurdun, yulafın ve granolanın üzerine serpilir. Chia ve kabak çekirdeğiyle karıştırılarak kahvaltılık tohum karışımı da yapılır.",
 "### Isırgan tohumu ekmeğe katılır mı?",
 "Katılır. Ekmek ve kraker hamuruna eklenir ya da pişmeden önce hamurun üzerine serpilir.",
 "### Isırgan tohumu salatada kullanılır mı?",
 "Kullanılır. Yeşil salataya ve bulgur, kinoa gibi tahıl salatalarına son anda serpilir.",
])
KAYNAK["isirgan-tohumu"] = [PAKET + " (yoğurt, yulaf, salata, ekmek hamuru kullanımı)", "Bitki adı: Urtica dioica (yaygın ısırgan) [ansiklopedik genel bilgi, sayfa ayrıca açılmadı]"]

T["kakule"] = u("Kakule", [
 "Kakule, zencefilgiller ailesinden bir bitkinin (Elettaria cardamomum) yeşil tohum kapsülüdür. Kapsüller olgunlaşıp açılmadan, yeşilken toplanır ve rengini koruyacak şekilde kurutulur. Kokuyu veren, kapsülün içindeki küçük siyah tohumlardır.",
 "### Kakule bütün mü kullanılır, ezilerek mi?",
 "İkisi de olur. Kahve ve sütte kapsülü hafifçe ezip bütün olarak koyun. Hamur işinde kapsülü açıp içindeki tohumları havanda ya da değirmende öğütün.",
 "### Kaç tane kakule yeterli?",
 "Kokusu güçlü olduğu için bir cezve kahveye bir iki kapsül, bir tencere sütlaca üç dört kapsül yeterlidir.",
], [
 "Kakule ferah ve güçlü bir koku verir. Kahvede, sütlü tatlılarda ve pilavda kullanılır.",
 "### Kakuleli kahve nasıl yapılır?",
 "Bir iki kapsül hafifçe ezilip kahve ve suyla birlikte cezveye konur, kahve her zamanki gibi pişirilir. Arap kahvesinin de temel baharatıdır.",
 "### Kakule hangi tatlılara konur?",
 "Sütlaç, muhallebi ve keşkülde süt pişerken eklenir, servis etmeden önce çıkarılır. Öğütülmüş tohumu çörek ve kurabiye hamuruna katılır.",
 "### Kakule pilavda kullanılır mı?",
 "Kullanılır. Pirinç pilavına ve biryaniye pişirme sırasında bütün kapsül olarak eklenir.",
])
KAYNAK["kakule"] = [PAKET + " (yeşil kapsül, içinde siyah tohum, kahve, sütlü tatlı ve pilavda kullanım, birkaç tane yeterli)", "Olgun kapsülün toplanıp yeşil rengi korunarak kurutulması: celkau.in cardamom harvesting; thegreencardamom.com harvest; indianspices.com (Spices Board) quality guidelines"]

T["mahlep-tane"] = u("Mahlep Tane", [
 "Mahlep, idris ağacının (Prunus mahaleb) küçük meyvelerinin çekirdek içidir. Meyvenin eti yenmez; çekirdekler kırılarak içindeki açık kahverengi taneler çıkarılır. Bu ürün tane hâlindedir, kullanmadan önce öğütülür.",
 "### Mahlep nasıl öğütülür?",
 "Kahve değirmeninde ya da havanda, kullanacağınız kadar öğütün. Öğütülmüş mahlep kokusunu kısa sürede kaybeder.",
 "### Mahlep hamura ne zaman eklenir?",
 "Öğütülmüş mahlep un ve diğer kuru malzemelerle birlikte eklenir, böylece hamura eşit dağılır.",
], [
 "Mahlep, hafif acımsı ve badem kokulu bir baharattır. Anadolu'da özellikle çörek ve kandil simidinde kullanılır.",
 "### Mahlep hangi hamur işlerine konur?",
 "Paskalya çöreği, kandil simidi, poğaça, açma, tuzlu kurabiye ve krakerde kullanılır.",
 "### Bir hamura ne kadar mahlep konur?",
 "Kandil simidi tariflerinde 3,5 ila 4 su bardağı una 1 ila 1,5 tatlı kaşığı öğütülmüş mahlep kullanılır. Fazlası hamura acılık verir.",
 "### Öğütülmüş mahlep varken tane neden alınır?",
 "Tane mahlep kokusunu daha uzun korur. Her seferinde taze öğüttüğünüzde koku daha belirgin olur. Öğütülmüş hâli için Mahlep ürünümüze bakabilirsiniz.",
])
KAYNAK["mahlep-tane"] = [PAKET + " (idris meyvesinin çekirdek içi, tane gönderim, öğütülmüş hâli ayrı ürün)", "Hamura un ile eklenmesi ve kullanım alanları: baharatdukkani.com.tr/blog/mahlep", "Kandil simidi ölçüsü 3,5–4 su bardağı una 1–1,5 tatlı kaşığı: instagram.com/p/DfKhiNnih8I (iki kaynak tariften)"]

T["mor-reyhan"] = u("Mor Reyhan", [
 "Mor reyhan, fesleğenin (Ocimum basilicum) mor yapraklı bir çeşididir. Yapraklar kurutulup saplarından ayıklanarak gönderilir. Bu ürün yemekte kullanmak içindir; çay için ayrılmış hâli Mor Reyhan Çayı olarak ayrı satılır.",
 "### Kuru mor reyhan nasıl kullanılır?",
 "Avucunuzda hafifçe ufalayıp yemeğe pişirmenin sonunda ekleyin. Uzun süre pişerse kokusu azalır.",
 "### Taze reyhan yerine ne kadar kuru reyhan konur?",
 "Kuru yaprak daha yoğun olduğu için taze reyhanın yaklaşık üçte biri kadar kullanmak yeterlidir.",
], [
 "Mor reyhanın kokusu yeşil fesleğenden daha keskindir. Domatesli yemeklerde, salatada ve reyhan şerbetinde kullanılır.",
 "### Mor reyhan hangi yemeklere yakışır?",
 "Domates sosu, menemen, zeytinyağlı sebze yemekleri, çoban salatası ve yoğurtlu mezeler.",
 "### Reyhan şerbeti nasıl yapılır?",
 "Kuru reyhan sıcak suda demlenir ve süzülür. Şeker ve limonla tatlandırılıp soğutulur, soğuk servis edilir.",
 "### Mor reyhan nasıl saklanır?",
 "Ağzı kapalı bir kavanozda, ışık ve nem almayan bir yerde saklayın.",
])
KAYNAK["mor-reyhan"] = [PAKET + " (mor yapraklı fesleğen, kuru yaprak, domatesli yemek, salata, reyhan şerbeti; çay hâli ayrı ürün)", "Kuru otun tazenin üçte biri oranında kullanılması (1 yk taze = 1 çk kuru): forksoverknives.com fresh-to-dried-herb-conversion-guide; coolerkitchen.com substitute-dried-herbs-for-fresh"]

T["sarimsak-tozu"] = u("Sarımsak Tozu", [
 "Sarımsak tozu, kurutulmuş sarımsağın ince öğütülmüş hâlidir. Taze sarımsağı soymadan, doğramadan sarımsak tadı verir ve harca su bırakmaz.",
 "### 1 diş sarımsak yerine ne kadar sarımsak tozu konur?",
 "Orta boy bir diş taze sarımsak yerine yaklaşık 1/8 çay kaşığı sarımsak tozu kullanılır. Tozun gücü markaya göre değişebilir; az koyup tadına bakarak artırın.",
 "### Sarımsak tozu yemeğe ne zaman eklenir?",
 "Marinasyonda ve harçta en başta eklenir. Sıcak yağda uzun süre kavrulursa çabuk yanar ve acılaşır, bu yüzden kavurmalarda sona doğru ekleyin.",
], [
 "Sarımsak tozu en çok harca ve marinasyona eşit dağılması gereken tariflerde işe yarar.",
 "### Sarımsak tozu hangi yemeklerde kullanılır?",
 "Et ve tavuk marinasyonu, köfte ve kıymalı börek harcı, yoğurtlu soslar ve çorbalarda kullanılır.",
 "### Kendi baharat karışımımı yapabilir miyim?",
 "Sarımsak tozu, soğan tozu, toz kırmızı biber ve tuzu karıştırarak patates ve tavuk için kızartma baharatı hazırlayabilirsiniz.",
 "### Sarımsak tozu neden topaklanır?",
 "Nem çektiği için topaklanır. Ağzı sıkı kapanan bir kapta saklayın ve kaşığı kuru kullanın.",
])
KAYNAK["sarimsak-tozu"] = [PAKET, "1/8 çay kaşığı sarımsak tozu ≈ 1 orta diş sarımsak: mccormick.com/blogs/how-to/flavor-story-garlic-powder (bazı kaynaklar 1/4 der: simplyrecipes.com, bu yüzden 'markaya göre değişebilir' eklendi)"]

T["sogan-tozu"] = u("Soğan Tozu", [
 "Soğan tozu, kurutulmuş kuru soğanın ince öğütülmüş hâlidir. Soğan tadını harca su bırakmadan verir, doğramak gerekmez.",
 "### 1 soğan yerine ne kadar soğan tozu konur?",
 "Genel ölçü olarak 1 yemek kaşığı soğan tozu 1 orta boy soğana karşılık gelir. Damak tadınıza göre azaltıp artırabilirsiniz.",
 "### Soğan tozu nasıl saklanır?",
 "Nemi hızla çeker ve topaklanır. Ağzı sıkı kapanan bir kapta, ocaktan uzak bir dolapta saklayın.",
], [
 "Soğan tozu, harcın sulanmasını istemediğiniz tariflerde taze soğanın yerine kullanılır.",
 "### Köfteye soğan tozu konur mu?",
 "Konur. Rendelenmiş soğan harca su bırakır, köfte dağılabilir. Soğan tozu bu suyu bırakmadan soğan tadını verir.",
 "### Soğan tozu başka nerede kullanılır?",
 "Et ve tavuk marinasyonunda, domates sosunda, kremalı soslarda ve çorbalarda kullanılır.",
 "### Soğan tozu baharat karışımına girer mi?",
 "Girer. Sarımsak tozu ve toz kırmızı biberle birlikte ızgara ve kızartma baharatının temelini oluşturur.",
])
KAYNAK["sogan-tozu"] = [PAKET + " (köfteye su bırakmadan soğan tadı)", "1 yemek kaşığı soğan tozu ≈ 1 orta boy soğan: mccormick.com/blogs/how-to/about-onion-powder-uses-pairings-and-recipes"]

T["himalaya-tuzu-iri"] = u("Himalaya Tuzu İri", [
 "Himalaya tuzu, Pakistan'ın Pencap eyaletindeki tuz madenlerinden, en bilineni Khewra madeninden çıkarılan pembe renkli kaya tuzudur. Bu ürün tuzun iri taneli hâlidir ve tuz değirmeninde öğütülerek kullanılır.",
 "### Himalaya tuzu neden pembe?",
 "Tuz kristallerinin içindeki eser miktarda demir oksit tuza pembe ve kırmızımsı renk verir. Renk tondan tona değişebilir.",
 "### İri tuz nasıl kullanılır?",
 "Tuz değirmenine doldurup yemeğin üzerine istediğiniz incelikte öğütün. Haşlama suyuna ve salamuraya tane hâlinde de atabilirsiniz.",
], [
 "İri Himalaya tuzu hem değirmende hem pişirmede kullanılır. Taneleri iri olduğu için tuzluktan dökülmez.",
 "### İri Himalaya tuzu nerede kullanılır?",
 "Makarna ve sebze haşlama suyunda, turşu ve salamurada, ızgara et ve sebzenin üzerinde kullanılır.",
 "### İri ve toz Himalaya tuzu arasında fark var mı?",
 "Tuz aynıdır, yalnızca tane boyutu farklıdır. Tuzluktan kullanmak için toz hâlini, değirmen için iri hâlini seçin.",
 "### Himalaya tuzu nasıl saklanır?",
 "Kuru ve ağzı kapalı bir kapta saklayın. Nemli ortamda taneler birbirine yapışabilir.",
])
KAYNAK["himalaya-tuzu-iri"] = [PAKET + " (pembe kaya tuzu, iri tane, değirmende öğütme; toz hâli ayrı ürün)", "Khewra tuz madeni, Pencap/Pakistan: en.wikipedia.org/wiki/Khewra_Salt_Mine", "Pembe rengin demir oksitten gelmesi: harmainglobal.com Khewra pink salt; pmdc.gov.pk/pink-salt"]

T["himalaya-tuzu-toz"] = u("Himalaya Tuzu Toz", [
 "Himalaya tuzu toz, Pakistan'ın Pencap eyaletindeki kaya tuzu madenlerinden çıkarılan pembe tuzun ince öğütülmüş hâlidir. Pembe rengi tuzun içindeki eser miktarda demir oksitten gelir. Tuzluktan doğrudan kullanılır, yemeğe ve hamura hızla karışır.",
 "### Toz Himalaya tuzu sofra tuzu yerine kullanılır mı?",
 "Kullanılır. Tuzlama gücü benzerdir; tarifteki ölçüyü değiştirmeden kullanabilirsiniz.",
 "### Toz tuz neden topaklanır?",
 "Akışkanlık verici eklenmediğinde ince tuz nemli havada topaklanabilir. Tuzluğa birkaç pirinç tanesi koymak nemi çeker.",
], [
 "Toz Himalaya tuzu, sofrada ve hamur işinde kullanmak için uygundur.",
 "### Hamur işinde toz tuz mu iri tuz mu kullanılır?",
 "Toz tuz kullanın. İnce olduğu için ekmek, börek ve kurabiye hamuruna eşit dağılır.",
 "### Toz Himalaya tuzu başka nerede kullanılır?",
 "Salata, haşlanmış yumurta, çorba ve tencere yemeklerinde, tuzluktan doğrudan serpilerek kullanılır.",
 "### İri hâliyle farkı ne?",
 "Tuz aynıdır. İri hâli değirmende öğütmek ve haşlama suyu için, toz hâli tuzluk ve hamur için uygundur.",
])
KAYNAK["himalaya-tuzu-toz"] = [PAKET + " (pembe kaya tuzunun ince öğütülmüş hâli, tuzluktan kullanım)", "Khewra madeni: en.wikipedia.org/wiki/Khewra_Salt_Mine", "Akışkanlık verici içermediği: kullanıcı teyidi 2026-12-01"]

T["kabuk-tarcin"] = u("Tarçın Kabuk", [
 "Kabuk tarçın, tarçın ağacının kurutulmuş iç kabuğudur. Dış kabuk kazınır, altındaki iç kabuk şeritler hâlinde soyulur ve kurudukça kendiliğinden rulo olur. Bu ürün, Seylan tarçınına göre daha kalın ve sert kabuklu, kokusu daha keskin olan tarçındır.",
 "### Kabuk tarçın ile Seylan tarçını nasıl ayırt edilir?",
 "Kabuk tarçın tek kat, kalın bir kabuğun kıvrılmasıyla oluşur ve kolay kırılmaz. Seylan tarçını kâğıt inceliğinde birçok katın iç içe sarılmasıyla oluşur ve elde ufalanır.",
 "### Kabuk tarçın kaç kez kullanılır?",
 "Kısa süre kaynayan içeceklerde çubuğu yıkayıp kurutarak bir iki kez daha kullanabilirsiniz. Kokusu azaldığında yenisini kullanın.",
], [
 "Kabuk tarçın, kokusunu pişirme sırasında yavaş yavaş bırakır. Bu yüzden kaynayan içeceklerde ve uzun pişen tatlılarda kullanılır.",
 "### Kabuk tarçın hangi içeceklere konur?",
 "Salep, ıhlamur, elma çayı ve sıcak süte çubuk olarak atılır.",
 "### Kabuk tarçın hangi tatlılarda kullanılır?",
 "Sütlaç, aşure, ayva tatlısı, komposto ve hoşaf pişerken eklenir, servis etmeden önce çıkarılır.",
 "### Kabuk tarçın yemekte kullanılır mı?",
 "Kullanılır. Etli pilav, iç pilav ve et yemeklerinin pişirme suyuna bir çubuk eklenir.",
])
KAYNAK["kabuk-tarcin"] = [PAKET + " (kurutulmuş iç kabuk, çubuk, Seylan'a göre farkı, sıcak içecek, sütlaç, aşure, komposto)", "Kasya/Seylan kabuk farkı (tek kalın kat ve çok ince kat): millerstores.com ceylon-cinnamon-vs-cassia; asquarednutrition.com ceylon-vs-cassia"]

T["seylan-tarcini-kabuk"] = u("Seylan Tarçını Kabuk", [
 "Seylan tarçını (Cinnamomum verum), Sri Lanka'dan gelen tarçın çeşididir. Genç dalların ince iç kabuğu soyulur, kâğıt inceliğindeki kabuklar iç içe sarılarak kat kat çubuklar yapılır ve kurutulur. Kokusu sıradan kabuk tarçına göre daha yumuşaktır.",
 "### Seylan tarçını evde nasıl öğütülür?",
 "Kabuğu ince ve kırılgan olduğu için elinizle kırıp kahve değirmeninde birkaç saniyede toz hâline getirebilirsiniz.",
 "### Seylan tarçını nasıl anlaşılır?",
 "Çubuğun kesitine bakın. Çok sayıda ince katın iç içe sarıldığını görürsünüz. Kalın, tek kat kıvrılmış çubuk Seylan tarçını değildir.",
], [
 "Seylan tarçını yumuşak kokusuyla tatlılarda, sütlü içeceklerde ve kahvede kullanılır.",
 "### Seylan tarçını hangi tatlılara yakışır?",
 "Sütlaç, muhallebi ve keşkülde süt pişerken eklenir. Öğütülmüş hâli elmalı turta, kurabiye ve tarçınlı rulolarda kullanılır.",
 "### Seylan tarçını kahveye konur mu?",
 "Konur. Türk kahvesine bir tutam öğütülmüş tarçın, filtre kahve ve salebe çubuk olarak eklenir.",
 "### Seylan tarçını nasıl saklanır?",
 "Çubuk hâlinde, ağzı kapalı bir kavanozda saklayın. Kullanacağınız kadarını öğütün.",
])
KAYNAK["seylan-tarcini-kabuk"] = [PAKET + " (Sri Lanka, ince ve kat kat kabuk, yumuşak koku, evde kolay öğütme)", "Seylan kabuğunun çok katlı ince yapısı: millerstores.com; valleyoftea.com true-cinnamon-powder-ceylon-vs-cassia; ramanrasa.com how-to-tell-ceylon-vs-cassia"]

T["uzum-cekirdegi"] = u("Üzüm Çekirdeği", [
 "Üzüm çekirdeği, üzümden ayrılıp kurutulmuş çekirdeklerdir. Pekmez, şıra ve meyve suyu için üzüm sıkıldıktan sonra kalan posadan ayrılır, yıkanır ve kurutulur. Tane hâlinde gönderilir, kullanmadan önce öğütülür.",
 "### Üzüm çekirdeği nasıl öğütülür?",
 "Çekirdekler çok serttir. Güçlü bir baharat değirmeni ya da kahve değirmeni kullanın, birkaç tur çekip eleyin.",
 "### Öğütülmüş üzüm çekirdeği nasıl saklanır?",
 "Ağzı kapalı bir kavanozda, serin ve karanlık bir yerde saklayın. Kullanacağınız kadarını öğütmek en iyisidir.",
], [
 "Öğütülmüş üzüm çekirdeği hafif buruk bir tat ve koyu bir renk verir. Az miktarda kullanılır.",
 "### Üzüm çekirdeği tozu kahvaltıda nasıl kullanılır?",
 "Bir çay kaşığı kadarı bal, pekmez ya da yoğurtla karıştırılır.",
 "### Hamur işine eklenir mi?",
 "Eklenir. Ekmek ve kurabiye hamuruna az miktar katıldığında hamurun rengi koyulaşır, tadına hafif bir buruklık gelir.",
 "### İçeceklere konur mu?",
 "Smoothie'ye bir çay kaşığı kadar karıştırılabilir. Tozun dibe çökmemesi için içmeden önce karıştırın.",
])
KAYNAK["uzum-cekirdegi"] = [PAKET + " (kurutulmuş çekirdek, tane gönderim, değirmende öğütme)", "Çekirdeğin pekmez/şıra posasından ayrılması: genel üzüm işleme bilgisi (pomace), kullanıcı teyidi önerilir"]

T["kirmizi-cin-biber-kurusu"] = u("Kırmızı Cin Biber Kurusu", [
 "Kırmızı cin biber kurusu, küçük ve acı kırmızı biberlerin kurutulmuş hâlidir. Biberler dalında kızarınca toplanır ve kurutulur. Bütün olarak gönderilir; az miktarı yemeğe belirgin bir acılık verir.",
 "### Cin biberin acılığı nasıl ayarlanır?",
 "Acılığın çoğu, çekirdeklerin tutunduğu beyaz iç zardadır. Daha hafif bir acılık için biberi ikiye bölüp bu zarı ve çekirdekleri çıkarın; daha acı istiyorsanız bütün olarak ya da ezerek kullanın.",
 "### Kuru cin biberle çalışırken nelere dikkat edilir?",
 "Biberi kırdıktan sonra ellerinizi yıkayın ve gözünüze dokunmayın. Kızgın yağa attığınızda çıkan buharı solumamaya dikkat edin.",
], [
 "Cin biber kurusu yemeklere, soslara ve turşulara acılık vermek için kullanılır.",
 "### Cin biber tencere yemeğinde nasıl kullanılır?",
 "Bir iki biber yemeğe bütün olarak atılır, pişince çıkarılır. Böylece acılık kontrol altında kalır.",
 "### Cin biberle kızdırma yağı yapılır mı?",
 "Yapılır. Tereyağı ya da zeytinyağında kısa süre kızdırılıp mantı, çorba ve yoğurtlu yemeklerin üzerine dökülür.",
 "### Turşuya cin biber konur mu?",
 "Konur. Turşu kavanozuna bir iki biber eklemek turşuya acılık verir. Havanda dövülerek ev yapımı pul biber de hazırlanabilir.",
])
KAYNAK["kirmizi-cin-biber-kurusu"] = [PAKET + " (küçük ve acı kırmızı biber, yemek, sos ve turşuda kullanım)", "Kapsaisinin beyaz iç zarda (plasenta) yoğunlaşması: hatch-green-chile.com chile-pepper-anatomy-seeds-ribs-heat; theatlantic.com 2016/03 ghost-pepper-heat-research"]

if __name__ == "__main__":
    print("SORUN:", y.kontrol(T, KAYNAK) or "yok")
    print("BENZER:", y.benzerlik(T)[:10])
    print({h: (v["pw"], v["uw"]) for h, v in T.items()})
