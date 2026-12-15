# SEO başlık/açıklama v3 (2026-12-01): kalan 45 hazır ürün, seo-audit title-tags kuralları (v2 ile aynı).
# Başlık 33-43 kr (tema " – Almacı Pazarı" ekler, toplam 50-60), açıklama 150-160 kr, ana sorgu başta, gramaj, harekete geçiren cümle.
# Her ürün için Türkiye arama sonuçlarına bakıldı (firecrawl, 2026-12-01). Aramada yaygın yazımlar: Pikolo, Altınotu, Makademya,
# Diş Buğdayı, islimli, Çitlenbik, Pekan. Bilgiler ürün metinlerinden ve mevcut SEO alanlarından; yeni bilgi eklenmedi.
import json, pathlib, re
d = pathlib.Path(__file__).parent
S = {
"kabak-cekirdegi-cig": ("Çiğ Kabak Çekirdeği Fiyatı, Nevşehir",
 "Nevşehir'den kavrulmamış, kabuklu çiğ kabak çekirdeği. Evde istediğiniz tuzda ve kavrulma derecesinde kavurun. 1 kg, 500 g ve 250 g paketle sipariş verin."),
"bugday-hediklik": ("Hediklik Buğday 1 kg, Diş Buğdayı Fiyatı",
 "Haşlanarak hedik yapılan bütün buğday tanesi. Diş hediğinde, aşurede ve buğday salatasında kullanılır. 1 kg paket. Bebeğin diş hediği için şimdi sipariş verin."),
"bulgur-pilavlik-kepekli-tam-bugday": ("Kepekli Pilavlık Bulgur 1 kg, Tam Buğday",
 "Kepeği ayrılmamış tam buğdaydan pilavlık bulgur. Sarı bulgura göre koyu renklidir; pilavda ve salatada kullanılır. 1 kg paket. Mutfağınız için sipariş verin."),
"lahmacun-narli-soganli": ("Nar Ekşili Soğanlı Lahmacun, 15'li Paket",
 "Harcına soğan ve nar ekşisi katılan Antep usulü lahmacun. Taze pişirilip soğutulur, 15 adetlik paketle gönderilir. Acılı ya da acısız seçip sipariş verin."),
"antep-fistik-kiracagi-sari-dokme": ("Antep Fıstık Kıracağı, Pirinç Döküm Fiyatı",
 "Kabuğu açılmamış Antep fıstığını kırmak için pirinç döküm fıstık kıracağı. Fındık ve badem kabuğunda da kullanılır. Tek adet gönderilir, hemen sipariş verin."),
"findikici-kavrulmus-pikola": ("Kavrulmuş Pikola (Pikolo) Fındık İçi Fiyatı",
 "Giresun'un küçük ve yuvarlak taneli pikola fındığı, kavrulmuş iç. Çerez olarak ve kek, kurabiye, tatlılarda kullanılır. 1 kg, 500 g ve 250 g. Sipariş verin."),
"kabak-cekirdegi-super-secme": ("Süper Seçme Kabak Çekirdeği, Nevşehir İri",
 "Nevşehir'den iri taneli süper seçme kabak çekirdeği. Kavrulmuş tuzlu, kavrulmuş tuzsuz ya da çiğ; 1 kg ve 500 g paket. Size uyanı seçin, hemen sipariş verin."),
"incir-naturel": ("Nazilli Kuru İncir 1 kg Fiyatı, Naturel",
 "Aydın Nazilli'den kuru incir, ahşap tabakta defne yapraklarıyla paketlenir. Kahvaltıda ve incir tatlısında kullanılır. 1 kg ve 500 g paket. Hemen sipariş verin."),
"kayisi-sari-klasik": ("Malatya Sarı Kayısı Kurusu Fiyatı, İslimli",
 "Malatya kayısısı, kurutulup kükürtle sarartılmış (islimli) sarı kayısı. Atıştırmalık olarak, kayısı tatlısında ve kompostoda. 1 kg ve 500 g. Sipariş verin."),
"altin-otu": ("Altın Otu Demet, Altınotu Çayı Kuru Çiçek",
 "Sarı çiçekli altın otu, kurutulup demet hâlinde gönderilir. Çiçekler kuruyunca da rengini korur; bitki çayı olarak 5-7 dakika demlenir. Hemen sipariş verin."),
"ay-cekirdegi-ici-cig": ("Çiğ Ay Çekirdeği İçi Tuzsuz Fiyatı, 1 kg",
 "Kabuğu ayrılmış, kavrulmamış ve tuzsuz ay çekirdeği içi. Salata, ekmek hamuru ve granola tariflerinde kullanılır. 1 kg, 500 g ve 250 g paketle sipariş verin."),
"bakla": ("Kuru Bakla 1 kg Fiyatı, Favalık Bakla",
 "Kurutulmuş bakla tanesi. Bir gece suda bekletilip haşlanır; fava ve zeytinyağlı yemeklerde kullanılır. 1 kg paket. Bu hafta fava yapmak için sipariş verin."),
"beyaz-karabiber": ("Beyaz Karabiber Tane Fiyatı, 250 g ile 1 kg",
 "Dış kabuğu soyulmuş beyaz karabiber tanesi. Beşamel, püre ve kremalı çorbada rengi değiştirmeden acılık verir. 1 kg, 500 g ve 250 g paketle sipariş verin."),
"bugday": ("Keşkeklik Buğday 1 kg Fiyatı, Aşurelik",
 "Kabuğu ayrılmış bütün buğday tanesi. Keşkekte, aşurede, yoğurtlu çorbada ve buğday pilavında kullanılır. 1 kg paket. Keşkek ya da aşure için sipariş verin."),
"cemen-otu": ("Çemen Otu Tohumu Fiyatı, Tane Çemenotu",
 "Pastırma çemeninin temel baharatı çemen otu tohumu, tane hâlinde. Öğütülüp çemen ve köri karışımlarında kullanılır. 1 kg, 500 g ve 250 g. Hemen sipariş verin."),
"cir-kayisi": ("Çir Kayısı Fiyatı, Güneşte Kurutulmuş",
 "Çekirdeği çıkarılıp ikiye bölünerek güneşte kurutulmuş çir kayısı. Hoşafta, kompostoda ve atıştırmalık olarak tüketilir. 1 kg ve 500 g paketle sipariş verin."),
"dil-peyniri": ("Dil Peyniri 1 kg Fiyatı, Şirden Mayalı",
 "Şirden mayasıyla inek sütünden yapılan, lif lif ayrılan dil peyniri, vakumlu pakette. Kahvaltıda, tostta ve börekte kullanılır. 1 kg ve 500 g. Sipariş verin."),
"eksili-ufak-kofte": ("Ekşili Köfte İçin Ufak Köfte 1 kg, Antep",
 "Antep usulü ekşili köfte için hazırlanmış bulgurlu ufak köfteler. Köfteler hazır gelir, siz evde nohutla ekşili suda pişirirsiniz. 1 kg paketle sipariş verin."),
"eski-kasar-peyniri-2-yillik": ("Eski Kaşar Peyniri 2 Yıllık Fiyatı, 1 kg",
 "İnek sütünden yapılıp 2 yıl bekletilerek olgunlaştırılan eski kaşar peyniri. Tadı diğer eski kaşarımızdan daha yoğundur. 1 kg ve 500 g paketle sipariş verin."),
"file-badem": ("File Badem Fiyatı, 250 g ile 1 kg Paket",
 "İnce dilimlenmiş file badem. Pasta, kek ve kurabiye süslemede, yulaf, granola ve salatada kullanılır. 1 kg, 500 g ve 250 g paket. Tarifiniz için sipariş verin."),
"fistikli-sekerli-borek": ("Antep Fıstıklı Şekerli Börek, 20 Adet",
 "Antep peyniri, çekilmiş boz fıstık ve şekerle yapılan Antep usulü fıstıklı şekerli börek, 20 adetlik paket. Taze pişirilip soğuk gönderilir. Sipariş verin."),
"havuclu-tursu": ("Havuçlu Turşu 3,5 L Fiyatı, Karışık Turşu",
 "Havuç, beyaz lahana, salatalık, acur ve domatesle kurulan karışık havuçlu turşu, 3,5 L. Kebabın ve etli yemeğin yanında sunulur. Sofranız için sipariş verin."),
"himalaya-tuzu-iri": ("Himalaya Tuzu İri Tane, Değirmenlik Fiyatı",
 "İri taneli pembe Himalaya kaya tuzu. Tuz değirmeninde öğütülerek yemekte, salamurada ve turşuda kullanılır. 1 kg, 500 g ve 250 g paket. Hemen sipariş verin."),
"kabak-cekirdegi-ici": ("Çiğ Kabak Çekirdeği İçi Fiyatı, 1 kg",
 "Kabuğu ayrılmış çiğ yeşil kabak çekirdeği içi. Salata, yoğurt, yulaf, granola ve ekmek tariflerinde kullanılır. 1 kg, 500 g ve 250 g paket. Şimdi sipariş verin."),
"kabuk-tarcin": ("Çubuk Tarçın (Kabuk Tarçın) Fiyatı, 100 g",
 "Tarçın ağacının kurutulmuş iç kabuğu, çubuk tarçın. Salep, sütlaç, aşure, komposto ve etli pilavda kullanılır. 100 g ile 1 kg arası dört paketle sipariş verin."),
"bademici-cig-kabuksuz": ("Çiğ Badem İçi Zarsız (Beyaz) Fiyatı, 1 kg",
 "Zarı soyulmuş, beyaz renkli çiğ badem içi. Badem ezmesinde, kurabiyede, tatlıda ve iç pilavda doğrudan kullanılır. 1 kg, 500 g ve 250 g paketle sipariş verin."),
"kakule": ("Kakule Tane Fiyatı, Yeşil Kakule 100 g",
 "Yeşil kakule kapsülleri. Türk ve Arap kahvesine, sütlü tatlılara ve pilava ezilerek eklenir. 100 g, 250 g, 500 g ve 1 kg paket. Kahveniz için sipariş verin."),
"kirmizi-karabiber": ("Kırmızı Karabiber Tane Fiyatı, 1 kg Paket",
 "Dalında olgunlaşıp kızaran karabiber tanelerinin kurusu, kırmızı karabiber. Değirmende öğütülerek kullanılır. 1 kg, 500 g ve 250 g paket. Hemen sipariş verin."),
"kusburnu": ("Kuşburnu Kurusu Fiyatı, Çaylık Kuşburnu",
 "Yabani gülün kurutulmuş meyvesi kuşburnu. Kaynatılarak hafif ekşi bir çay yapılır, marmelatta da kullanılır. 100 g ile 1 kg arası dört paket. Sipariş verin."),
"lavanta": ("Lavanta Çiçeği Kurusu Fiyatı, 100 g Paket",
 "Kurutulmuş lavanta çiçekleri. Bitki çayı olarak 3-5 dakika demlenir, tatlılarda az miktarda kullanılır. 100 g, 250 g, 500 g ve 1 kg paketle sipariş verin."),
"lor-boregi": ("Lor Böreği 20 Adet, Antep Usulü Lorlu Börek",
 "Yufka katları arasına lor peyniri konan Antep usulü lor böreği, 20 adetlik paket. Taze pişirilip soğuk gönderilir, ısıtılarak sunulur. Hemen sipariş verin."),
"mahlep-tane": ("Mahlep Tane Fiyatı, Çörek Baharatı 250 g",
 "İdris ağacı çekirdeğinin içi, tane mahlep. Öğütülerek çörek, açma, poğaça ve kurabiye hamuruna eklenir. 1 kg, 500 g ve 250 g. Bayram çöreği için sipariş verin."),
"makadamya-findigi": ("Makademya Fındığı İçi Fiyatı, Çiğ Makadamya",
 "Kabuğu çıkarılmış çiğ makadamya fındığı içi. Yumuşak, tereyağımsı dokusuyla çerez olarak ve kurabiyede kullanılır. 1 kg, 500 g ve 250 g paketle sipariş verin."),
"menengic": ("Kavrulmuş Menengiç (Çitlenbik) Tane Fiyatı",
 "Kavrulmuş menengiç (çitlenbik) taneleri. Çerez olarak çitlenir ya da dövülerek menengiç kahvesi yapılır. 1 kg, 500 g ve 250 g paket. Hemen sipariş verin."),
"menengic-kahvesi-macun": ("Menengiç Kahvesi Macun 630 g Kavanoz Fiyatı",
 "Kavrulup dövülmüş menengiçten yapılan koyu kıvamlı menengiç kahvesi macunu, 630 g kavanoz. Cezvede sütle pişirilerek içilir. Kahve keyfiniz için sipariş verin."),
"mor-reyhan": ("Mor Reyhan Kurusu Fiyatı, 100 g ile 1 kg",
 "Fesleğenin mor yapraklı çeşidi, kurutulmuş mor reyhan. Domatesli yemekte, salatada ve reyhan şerbetinde kullanılır. 100 g'dan 1 kg'a dört paketle sipariş verin."),
"pikan-cevizi": ("Pikan (Pekan) Cevizi İçi Fiyatı, 1 kg",
 "Cevize göre daha tatlı ve yumuşak pikan cevizi içi. Pikan turtası, kek, kurabiye ve salatada kullanılır. 1 kg, 500 g ve 250 g paket. Hemen sipariş verin."),
"sehriyeli-bulgur": ("Şehriyeli Pilavlık Bulgur Fiyatı, 1 kg",
 "Pilavlık bulgur ve şehriyenin hazır karışımı. Tereyağında kavrulup pişirilerek şehriyeli bulgur pilavı yapılır. 1 kg ve 500 g paket. Hemen sipariş verin."),
"suzme-cicek-bali": ("Süzme Çiçek Balı 630 g Cam Kavanoz Fiyatı",
 "Petekten süzülerek kavanozlanan yerli çiçek balı, 630 g. Kahvaltıda tereyağı ve kaymakla, yoğurtta, çayda ve tatlıda kullanılır. Kahvaltınız için sipariş verin."),
"himalaya-tuzu-toz": ("Himalaya Tuzu Toz (Öğütülmüş) Fiyatı, 1 kg",
 "İnce öğütülmüş pembe Himalaya kaya tuzu. Tuzluktan sofrada, yemekte ve hamurda doğrudan kullanılır. 1 kg, 500 g ve 250 g paket. Mutfağınız için sipariş verin."),
"uzum-cekirdegi": ("Üzüm Çekirdeği Tane Fiyatı, 250 g ile 1 kg",
 "Üzümden ayrılıp kurutulmuş üzüm çekirdeği, bütün tane hâlinde. Evde değirmende öğütülerek kullanılır. 1 kg, 500 g ve 250 g paket seçenekleriyle sipariş verin."),
"asma-yapragi": ("Salamura Asma Yaprağı 500 g, Sarmalık",
 "Salamurada hazırlanmış sarmalık genç asma yaprağı, 500 g vakumlu paket. Zeytinyağlı ve etli sarmada, Antep usulü yaprak sarmasında kullanılır. Sipariş verin."),
"yesil-karabiber": ("Yeşil Karabiber Tane Fiyatı, 250 g ile 1 kg",
 "Olgunlaşmadan toplanıp kurutulan yeşil karabiber tanesi. Et, tavuk ve kremalı soslara hafif acılık verir. 1 kg, 500 g ve 250 g paket. Hemen sipariş verin."),
"yesil-zeytin-cekirdekli": ("Çekirdekli Yeşil Zeytin 1 L, Acı Suyunda",
 "Kendi acı suyunda olgunlaştırılan çekirdekli yeşil zeytin, 1 litrelik kapta. Kahvaltıda, salatada ve mezelerde sunulur. Kahvaltı sofranız için sipariş verin."),
"uzum-salkim": ("Salkım Kuru Üzüm Fiyatı, Çekirdekli Siyah",
 "Salkımından ayrılmadan kurutulmuş çekirdekli siyah kuru üzüm. Salkım hâlinde ikram tabağında sunulur, hoşafta kullanılır. 1 kg ve 500 g paketle sipariş verin."),
}
YASAK = ("organik", "laboratuvar", "sağlık", "şifa", "faydalı", "benmari", "!", "eşsiz", "doğal", "köy", "geleneksel", "çiftlik")
ham = {p["handle"]: p for p in json.load(open(d/"taslak-hazirlik-2026-12-01.json", encoding="utf-8"))["data"]["products"]["nodes"]}
v2 = json.load(open(d/"seo-alanlari-v2-gonder-2026-12-01.json", encoding="utf-8"))
sorun = []
for h,(t,a) in S.items():
    if h not in ham: sorun.append((h,"yok"))
    if not 33 <= len(t) <= 43: sorun.append((h,"başlık",len(t)))
    if not 150 <= len(a) <= 160: sorun.append((h,"açıklama",len(a)))
    if re.search(r"[—–]", t+a) or any(w in (t+a).lower() for w in YASAK): sorun.append((h,"yasak"))
tum = [t for t,_ in S.values()] + [x["seo"]["title"] for x in v2]
if len(set(tum)) != len(tum): sorun.append(("başlık tekrarı",))
print("ürün:", len(S), "SORUN:", sorun or "yok")
if not sorun:
    L=["# SEO başlık ve açıklamaları v3 (45 ürün), 2026-12-01","","seo-audit kuralları: her ürün için Türkiye arama sonuçlarına bakıldı. Başlık 33-43 karakter (tema ' – Almacı Pazarı' ekler, toplam 50-60), açıklama 150-160 karakter, gramaj ve harekete geçiren cümle. Durum: onay bekliyor, Shopify'a yüklenmedi.","","| Ürün | SEO başlık | SEO açıklama | Eski başlık |","|---|---|---|---|"]
    L+=[f"| {ham[h]['title']} | {t} ({len(t)}) | {a} ({len(a)}) | {ham[h]['seo']['title']} |" for h,(t,a) in S.items()]
    (d/"seo-alanlari-v3-onay-2026-12-01.md").write_text("\n".join(L),encoding="utf-8")
    json.dump([{"id":ham[h]["id"],"handle":h,"seo":{"title":t,"description":a}} for h,(t,a) in S.items()],open(d/"seo-alanlari-v3-gonder-2026-12-01.json","w",encoding="utf-8"),ensure_ascii=False)
    json.dump({h: ham[h]["seo"] for h in S}, open(d/"yedek-seo-alanlari-v3-oncesi-2026-12-01.json","w",encoding="utf-8"), ensure_ascii=False)
