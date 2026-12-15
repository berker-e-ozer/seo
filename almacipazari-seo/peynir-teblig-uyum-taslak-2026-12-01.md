# Peynir Tebliği uyum taslağı (2026-12-01)

Durum: UYGULANDI (2026-12-01, kullanıcı onayıyla). 11 ürün canlıda; değerler `peynir-teblig-uygula-build.py` -> `peynir-teblig-uygula-2026-12-01.json`, canlı kontrol `peynir-teblig-sonrasi-canli-2026-12-01.json`. Avukat görüşünü kullanıcı sonra alacak.

## Kural ve kaynak

- TGK Peynir Tebliği (Tebliğ No: 2026/24), RG 10.11.2026, sayı 33426: https://www.resmigazete.gov.tr/eskiler/2026/11/20261110-7.htm (metin 2026-12-01'de RG sayfasından okundu)
- md.17(1)(e): "Peynirlerin etiketinde, 'köy peyniri', 'geleneksel peynir', 'doğal peynir', 'çiftlik peyniri' gibi ibarelere/nitelemelere yer verilmez." Liste "gibi" ile bitiyor, yani örnek niteliğinde.
- md.2(1): Tebliğ, md.4'te tanımlanan peynirleri kapsar.
- Geçici md.1(1): Tebliğden önce faaliyet gösteren işletmeler 30.04.2027'ye kadar uymak zorunda. Geçici md.1(2): o tarihe kadar bu işletmelere eski Peynir Tebliği (2015/6) uygulanır. 2015/6'da aynı yasağın olup olmadığına bakılmadı.
- Değiştirme önerilerinde kullanılan tanımlar: md.4(1)(g) haşlama (en az 72 °C), md.4(1)(ğ) kaşar peyniri, md.4(1)(p) peynir mayası (ruminantlardan elde edilen hayvansal maya dahil), md.4(1)(ff) tulum peyniri, md.17(1)(m) "eski" kaşar için en az 120 gün.

## Avukata sorulacaklar

Bu bölüm hüküm değil, soru listesi.

1. Ürün sayfası "etiket" sayılır mı? md.17(1)(e) "etiketinde" diyor. TGK Gıda Etiketleme ve Tüketicileri Bilgilendirme Yönetmeliği (RG 26.01.2017, sayı 29960 mük.) "etiket"i ambalaj üzerindeki unsur olarak, "etiketleme"yi gıdaya eşlik eden veya atıfta bulunan her türlü belge ve bildirim olarak, "gıda hakkında bilgilendirme"yi de modern teknoloji araçlarını kapsayacak şekilde tanımlıyor (güncel metinde md.4(2)(h), (ı), (j)). Aynı yönetmeliğin uzaktan satış maddesi (güncel metinde md.17(2)(a)) zorunlu bilgilerin satın almadan önce "uzaktan satışı destekleyen materyalde" bulunmasını istiyor. Madde numaraları Lexpera'daki güncel metinden alındı; mevzuat.gov.tr'den teyit edilmeli. Soru: web sayfasındaki ürün metni, SEO açıklaması ve görsel alt metni md.17(1)(e) kapsamına girer mi?
2. Almacı bu peynirlerin çoğunu üretmiyor, satıyor. Yasağın muhatabı üretici mi, satıcı mı, ikisi mi?
3. "Yöresel peynir", "dedemizden gördüğümüz usul", "köylerde hazırladığımız" gibi ifadeler md.17(1)(e)'deki "gibi" kapsamına girer mi? md.17(1)(c) ve (n) yöresel adları serbest bırakıyor, md.17(1)(p) "geleneksel ve yöresel peynirler" ifadesini kendisi kullanıyor.
4. Uyum tarihi: 30.04.2027'ye kadar eski tebliğ uygulanıyorsa, sitedeki metin için de bu süre geçerli mi?
5. "Koyun Keçi Antep Peyniri" adı koyunu önce sayıyor, süt ise çoğunlukla keçi. md.17(1)(ı) türlerin çoktan aza sıralanmasını istiyor. Kullanıcı adı değiştirmek istemiyor; bu sıranın sorun olup olmadığı sorulmalı.
6. Bu taslak dışında görülen ve avukata gösterilmesi iyi olacak noktalar en alttaki "Diğer bulgular" bölümünde.

Avukat ne derse desin, önerilen değişiklikler metni bozmuyor. Önerim, yasaklı kelimeleri 30.04.2027'yi beklemeden kaldırmak.

## Kapsam

Shopify'dan 2026-12-01'de taze çekilen aktif ürünler (yedek: `yedek-peynir-teblig-oncesi-2026-12-01.json` ve `yedek-peynir-teblig-oncesi-metafield-2026-12-01.json`). Tarama betiği: `peynir-teblig-tara.py`.

Taranan alanlar: açıklama (descriptionHtml), custom.production, custom.usage, SEO açıklaması, custom.healthy_label, custom.nutritional_info, görsel alt metni, etiketler. SEO başlıklarının hepsi boş (Shopify ürün adını kullanıyor); ürün adlarında yasaklı kelime yok.

Verilen listede 10 ürün vardı. Taramada 11. ürün çıktı: `zeytinli-borek`. İçinde peynir olmadığı için tebliğ kapsamı dışında; yalnızca tutarlılık için not edildi.

Ham HTML kontrolü (kars-gobek-kasar-peynir, 2026-12-01): açıklama, üretim metni ve JSON-LD açıklaması sunucu HTML'inde görünüyor. `custom.healthy_label` değeri ("Doğal") ürün sayfasının HTML'inde görünmüyor; başka bir yerde (filtre, koleksiyon kartı) kullanılıyor olabilir, bakılmadı.

Kullanıcının 2026-12-01 tarihli cevapları tabloya işlendi; liste en altta, "Kullanıcı cevapları" bölümünde.

## Bütün peynirlerde ortak öneriler

- `custom.healthy_label` = "Doğal" şu 8 üründe var: kars-gobek-kasar-peynir, antep-peynir-salamura-tuzlu, beyaz-peynir-klasik-sirdan-mayali, kars-eski-kasar-peynir, tulum-peynir-erzincan, antep-peyniri-taze-tuzsuz-inek, kars-taze-kasar-peynir, keci-antep-peyniri-taze-cok-az-tuzlu-vakumlu. Bu, sözcüğü sözcüğüne "doğal peynir" niteliyor. Kullanıcı kararı: her ürüne aşağıda yazılan somut değer konacak.
- Üretim metinlerinin hepsi aynı şablon kapanışla bitiyor: "[Ürün], doğal aroması ve ... korunarak sofralarınıza (güvenle) ulaştırılır." Öneri: cümleyi silmek. Yerine bir şey gerekmiyor; CLAUDE.md'deki "kapanışta tekrar eden cümle yok" kuralına da uyuyor.
- "Taze sütler süzülür ve geleneksel yöntemle doğal şırdan mayası kullanılarak pıhtılaştırılır." cümlesi 3 üründe aynen geçiyor. Önerilen tek karşılık: "Süt süzülür ve şırdan mayasıyla pıhtılaştırılır." Şırdan mayası, tebliğin md.4(1)(p) tanımındaki hayvansal peynir mayasıdır; "doğal" sıfatı bilgi eklemiyor.
- Analizle ilgili bütün ifadeler çıkar (kullanıcı kararı). 11 ürünün "Kalite Kontrol ve Paketleme" bölümünde "Laboratuvar analizlerinden geçirilir / Laboratuvar analizleri uygulanır" maddesi silinir. Aynı bölümdeki "Kalite ve hijyen testleri uygulanır", "Hijyen ve kalite testleri yapılır", "Kalite ve olgunluk testleri uygulanır" gibi maddeler de aynı türden olduğu için silinir. Bölümde yalnızca paketleme maddesi kalır; başlık "Paketleme" olur.

## Ürün ürün öneriler

### 1. Kars Göbek Kaşar Peynir (`kars-gobek-kasar-peynir`)

| Alan | Şimdiki cümle | Önerilen cümle | Kaynak / not |
|---|---|---|---|
| Açıklama | Almacı olarak Kars göbek kaşarını en taze ve doğal haliyle sunmaktayız. Doğal üretim ve özenli paketleme ile müşterilerimize en kaliteli ürünü sağlamaktayız. Kars göbek kaşarını tercih ederek, Türk mutfağının zenginliğini sofranıza taşıyabilir ve eşsiz bir lezzet deneyimi yaşayabilirsiniz. | Kars göbek kaşarı, kaşar kalıplanırken boğum yerinden koparılan ilk ve en yumuşak kısımdır. Telemesi haşlanıp yoğrularak yapılır; dokusu yumuşak ve elastiktir. | Boğum bilgisi ve doku: mevcut üretim metni. Haşlama: Tebliğ md.4(1)(ğ). Üçüncü cümle satış dili olduğu için çıktı. |
| Üretim | Taze sütler süzülür ve geleneksel yöntemle doğal şırdan mayası kullanılarak pıhtılaştırılır. | Süt süzülür ve şırdan mayasıyla pıhtılaştırılır. | Tebliğ md.4(1)(p) |
| Üretim (H2) | Tazelik ve Doğal Yapı | Göbek Kaşarın Dokusu | |
| Üretim | • Tamamen katkısız içerik | • Katkı maddesi eklenmez | Kullanıcı teyidi: peynirlerin hiçbirinde katkı yok |
| Üretim | Kars göbek kaşar peyniri, doğal aroması ve taze dokusu korunarak sofralarınıza güvenle ulaştırılır. | (silinir) | Şablon kapanış |
| SEO açıklaması | Özel üretim Kars göbek kaşar peyniri ile kahvaltı sofralarınızı zenginleştirin. Doğal ve lezzetli ürünü hemen sipariş verin! | Kars göbek kaşarı: kaşar kalıplanırken boğum yerinden koparılan ilk ve en yumuşak kısım. Şırdan mayalı, elastik dokulu kahvaltılık kaşar. | Satış baskısı ("hemen sipariş verin") da çıktı |
| healthy_label | Doğal | Şırdan Mayalı | Mevcut üretim metni |

Ek not: Üretim metnindeki "Kars'ın yüksek rakımlı yaylalarında beslenen hayvanların sütünden" bilgisi tedarikçiden geliyor (kullanıcı teyidi); metinde kalır.

### 2. Antep Peynir Salamura Tuzlu (`antep-peynir-salamura-tuzlu`)

| Alan | Şimdiki cümle | Önerilen cümle | Kaynak / not |
|---|---|---|---|
| Açıklama | Köylerde hazırladığımız doğal yaylım hayvanlarımızdan elde ettiğimiz süt ile peynirimizi dedemizden gördüğümüz usulle hazırlıyoruz. | Antep peynirimizi Gaziantep'te, yaylımda otlayan hayvanların sütüyle ve şırdan mayasıyla hazırlıyoruz. | Kullanıcının kendi cümlesi (Gaziantep, yaylım, şırdan mayası). "Köylerde" yerine il adı yazıldı. "Dedemizden gördüğümüz usul" avukata soru 3'e bağlı; cevap olumluysa geri eklenebilir. |
| Üretim | Antep peyniri, Antep meralarında doğal beslenen küçükbaş hayvanlardan elde edilen taze sütlerle hazırlanır. | Antep peyniri, Antep meralarında otlayan küçükbaş hayvanların sütüyle hazırlanır. | Açıklamadaki satıcı beyanı (yaylım) |
| Üretim | Sütler süzülerek mayalanır ve oluşan teleme geleneksel yöntemlerle işlenmeye alınır. | Süt süzülüp şırdan mayasıyla mayalanır; oluşan teleme preslenir, dilimlenir ve peynir altı suyunda haşlanır. | Aynı metnin adım listesi; şırdan mayası kullanıcı teyidi |
| Üretim (H2) | Geleneksel Üretim Süreci | Teleme ve Haşlama Süreci | |
| Üretim | • Doğal tuz dengesini kazanarak olgunlaşır | • Salamurada tuzunu alarak olgunlaşır | |
| Üretim | Antep peynir salamura tuzlu, geleneksel aroması ve doğal yapısı korunarak sofralarınıza ulaştırılır. | (silinir) | Şablon kapanış |
| Kullanım | Doğal salamura yöntemiyle hazırlanan Antep peynir salamura tuzlu, kendine has aroması ve dayanıklı dokusuyla birçok tarifte kullanılabilir. | Salamurada bekletilen Antep peyniri, kendine has aroması ve dayanıklı dokusuyla birçok tarifte kullanılabilir. | |
| Kullanım | Antep salamura peyniri, özellikle kahvaltı ve hamur işi tariflerinde kullanılan karakteristik bir yöresel peynirdir. | Antep salamura peyniri en çok kahvaltıda ve hamur işlerinde kullanılır. | "Yöresel peynir": soru 3 |
| SEO açıklaması | Doğal yaylım sütünden salamura Antep Peyniri! Katkısız, koruyucusuz. Gece soğuk suda bekletip, sıcak suyla yumuşatın. Sofralarınıza lezzet katın! | Yaylım sütünden salamura Antep peyniri. Katkı maddesi ve koruyucu eklenmez. Gece soğuk suda bekletin, yemeden önce sıcak suyla yumuşatın. | Katkı/koruyucu: açıklamadaki satıcı beyanı ("Katkı maddesi ve koruyucu eklemiyoruz") |
| healthy_label | Doğal | Şırdan Mayalı | Kullanıcı teyidi |
| Görsel alt metni (6 görsel, aynı metin) | Sıcak su dolu kaseden çatalla alınan Antep peyniri, tuzu alınarak yumuşatılmış (heldere yöntemi) kahvaltılık yöresel sıkma peynir. | Sıcak su dolu kaseden çatalla alınan Antep peyniri, tuzu alınıp sıcak suyla yumuşatılmış (heldere yöntemi) kahvaltılık sıkma peynir. | "Yöresel": soru 3 |

### 3. Antep Usulü Peynirli Börek Şekerli (`peynirli-borek-sekerli`)

Kapsam notu: Börek bir peynir değil, içinde peynir olan bir hamur işi. Tebliğ md.2(1) yalnızca md.4'te tanımlanan peynirleri kapsıyor; börek etiketi doğrudan md.17(1)(e)'ye tabi görünmüyor. Yine de içindeki peyniri niteleyen "doğal" ifadeleri çıkarmak az iş ve risksiz. "Geleneksel lezzet" börek için kullanılıyor; değiştirmek isteğe bağlı.

| Alan | Şimdiki cümle | Önerilen cümle | Kaynak / not |
|---|---|---|---|
| Üretim | • İç harç için Antep peyniri ve doğal şeker dengeli şekilde harmanlanır | • İç harç için Antep peyniri ve şeker karıştırılır | |
| Üretim (H2) | Doğal İçerik | Malzemeler | |
| Üretim | • Doğal ve taze hammaddelerden hazırlanır | (silinir) | Üstteki iki madde (katkı yok, koruyucu yok) kalır; kullanıcı teyidi var. |
| Üretim | Bu titiz üretim süreci sayesinde Antep usulü şekerli peynirli börek, geleneksel lezzeti ve yumuşak dokusu korunarak sofralarınıza ulaştırılır. | (silinir) | Şablon kapanış |
| Kullanım (isteğe bağlı) | Pazar kahvaltıları ve aile sofralarında paylaşılan geleneksel bir lezzet olarak yer alır. | Pazar kahvaltılarında ve kalabalık sofralarda dilimlenip paylaşılır. | Börek için; zorunlu değil |
| SEO açıklaması | Antep'e özgü tatlı ve tuzlu lezzeti bir araya getiren peynirli şekerli börek. El açması hamur, doğal malzemeler, otantik tat! | Antep usulü şekerli peynirli börek: el açması hamur, Antep peyniri ve şekerle hazırlanan iç harç. Taze pişirilip soğuyunca gönderilir. | Açıklamadaki satıcı beyanı ("taze pişirip, soğuduktan sonra gönderiyoruz") |

### 4. Beyaz Peynir Klasik Şırdan Mayalı (`beyaz-peynir-klasik-sirdan-mayali`)

| Alan | Şimdiki cümle | Önerilen cümle | Kaynak / not |
|---|---|---|---|
| Açıklama | Doğal üretim ve dikkatli işleme süreçleriyle elde edilen peynirlerimiz, tazeliklerini ve besin değerlerini korur. Müşterilerimize en iyi kalitede beyaz peyniri sunmaktan mutluluk duyarız. Sofranıza doğal ve lezzetli bir peynir seçeneği eklemek isterseniz, beyaz peynirlerimizi tercih edebilirsiniz." | Klasik beyaz peynirimiz pastörize sütten yapılır. Süt şırdan mayasıyla pıhtılaştırılır, peynir kalıplanır ve tuzlu salamurada dinlendirilir. | Mevcut üretim metni. Sondaki fazla tırnak işareti de gider. Ağırlık cümlesi ve cayma notu aynen kalır. |
| Üretim | Beyaz peynir üretimi, doğal meralarda beslenen hayvanlardan elde edilen taze sütlerle başlar. | Beyaz peynir, merada otlayan hayvanların sütüyle yapılır. | Kullanıcı teyidi |
| Üretim | • Doğal şırdan mayası ile pıhtılaştırılması | • Şırdan mayası ile pıhtılaştırılması | |
| Üretim | Beyaz peynir klasik şırdan mayalı, doğal aroması ve geleneksel üretim karakteri korunarak sofralarınıza ulaştırılır. | (silinir) | Şablon kapanış |
| Kullanım | Geleneksel yöntemlerle şırdan mayasıyla mayalanan beyaz peynir, yoğun aroması ve dengeli yapısıyla birçok tarifte kullanılabilir. | Şırdan mayasıyla mayalanan beyaz peynir, yoğun aroması ve dengeli yapısıyla birçok tarifte kullanılabilir. | |
| Kullanım | Şırdan mayalı beyaz peynir, kahvaltıdan hamur işlerine kadar geniş kullanım alanına sahip geleneksel bir peynir çeşididir. | Şırdan mayalı beyaz peynir kahvaltıda da hamur işlerinde de kullanılır. | |
| SEO açıklaması | Doğal üretimle elde edilen beyaz peynirlerimiz, tazelik ve besin değerini korur. 700-800 gramlık paketlerle sofralarınıza lezzet katın, hemen keşfedin! | Şırdan mayasıyla pıhtılaştırılıp salamurada dinlendirilen klasik beyaz peynir. Bir peynir yaklaşık 700-800 gramdır. | Ağırlık: açıklamadaki satıcı beyanı |
| healthy_label | Doğal | Şırdan Mayalı | |

### 5. Kars Eski Küflü Kaşar Peyniri (`kars-eski-kasar-peynir`)

| Alan | Şimdiki cümle | Önerilen cümle | Kaynak / not |
|---|---|---|---|
| Açıklama | Almacı Pazarı olarak bu ürünü en doğal, en taze ve koruyucu bulundurmayan haliyle sizlere satışa sunuyoruz. | Kars eski kaşarımız serin mahzenlerde en az 6 ay olgunlaştırılır. Koruyucu eklenmez. | 6 ay: mevcut üretim metni ("eski" için en az 120 gün şartını karşılıyor, md.17(1)(m)). Koruyucu: kullanıcı teyidi. "En taze" eski kaşarla çelişiyordu. |
| Üretim | Taze sütler süzülür ve geleneksel yöntemle doğal şırdan mayası kullanılarak pıhtılaştırılır. | Süt süzülür ve şırdan mayasıyla pıhtılaştırılır. | Tebliğ md.4(1)(p) |
| Üretim | Kars eski kaşar peyniri, doğal aroması ve geleneksel üretim karakteri korunarak sofralarınıza ulaştırılır. | (silinir) | Şablon kapanış |
| Kullanım | Kars eski kaşar, hem kahvaltıda hem de sıcak yemeklerde kullanılan aromatik bir yöresel peynir çeşididir. | Kars eski kaşarın aroması yoğundur; kahvaltıda da sıcak yemeklerde de kullanılır. | "Yöresel peynir": soru 3 |
| SEO açıklaması | Eski kaşar peyniri: Uzun olgunlaşma süreciyle yoğun ve karakteristik lezzet! Doğal, taze ve koruyucusuz. Almacı Pazarı'ndan sofralarınıza özel bir lezzet! | Kars eski kaşar: serin mahzenlerde en az 6 ay olgunlaştırılan, sert dokulu ve yoğun aromalı kaşar peyniri. Kahvaltıda ve sıcak yemeklerde kullanılır. | |
| healthy_label | Doğal | En Az 6 Ay Olgunlaştırılmış | |

### 6. Tulum Peynir Erzincan (`tulum-peynir-erzincan`)

| Alan | Şimdiki cümle | Önerilen cümle | Kaynak / not |
|---|---|---|---|
| Açıklama | İçinde herhangi koruyucu maddesi bulunmayan Tulum Peynirimiz ,kendine has bir aromaya ve yoğun bir lezzete sahiptir. En doğal ve taze şekliyle sitemizden bu ürüne ulaşabilirsiniz | Tulum peynirimiz Erzincan'dan geliyor. Koruyucu eklenmez; kendine has bir aroması ve yoğun bir tadı vardır. Peynir ufalanıp Kemah tuzuyla harmanlanır, tulumlara basılır ve 4-6 ay soğuk depoda olgunlaştırılır. | Menşe ve koruyucu: kullanıcı teyidi. Süreç: mevcut üretim metni, tulum tanımı md.4(1)(ff). |
| Üretim | Erzincan tulum peyniri, Munzur ve Çimen Dağları’nın yaylalarında otlayan koyunların sütünden üretilir. | Erzincan tulum peynirimiz Erzincan'dan geliyor ve koyun sütünden üretilir. | Kullanıcı: menşe Erzincan, dağ adları çıkar. Koyun sütü bilgisi mevcut metinden. |
| Üretim | Taze sütler süzülür ve geleneksel yöntemle doğal şırdan mayası kullanılarak pıhtılaştırılır. | Süt süzülür ve şırdan mayasıyla pıhtılaştırılır. | |
| Üretim | Erzincan tulum peyniri, doğal aroması ve geleneksel üretim karakteri korunarak sofralarınıza ulaştırılır. | (silinir) | Şablon kapanış |
| Kullanım | Yoğun aroması ve karakteristik dokusuyla bilinen Erzincan tulum peyniri, hem geleneksel hem de modern tariflerde kullanılan değerli bir peynir çeşididir. Erzincan tulum peyniri, kahvaltıdan böreklere kadar geniş kullanım alanına sahip aromatik bir yöresel peynirdir. | Erzincan tulum peyniri yoğun aromalıdır; kahvaltıda da börek içinde de kullanılır. | İki cümle aynı şeyi söylüyordu, birleşti. |
| SEO açıklaması | Doğal Tulum Peyniri: Koruyucusuz, kendine has aromalı ve yoğun lezzetli! En taze haliyle sizlerle. Hemen keşfedin, sofralarınıza lezzet katın! | Erzincan tulum peyniri: Kemah tuzuyla harmanlanıp tulumlara basılan, 4-6 ay olgunlaştırılan yoğun aromalı peynir. | Şimdiki metin doğrudan "Doğal Tulum Peyniri" diye başlıyor; setteki en açık örnek. |
| Besin değeri | Trans Yağ, 1.2 g (doğal süt yağı kaynaklı) | Trans Yağ, 1.2 g (süt yağından gelir) | Düşük risk; tutarlılık için |
| healthy_label | Doğal | 4-6 Ay Olgunlaştırılmış | |
| Görsel alt metni (4 görsel, aynı metin) | Yakından görünüm kırık tulum peyniri parçası, gözenekli ve granüllü yapısıyla bilinen, yoğun aromalı geleneksel Türk peyniri. | Yakından kırık bir tulum peyniri parçası; gözenekli, granüllü ve yoğun aromalı Erzincan tulum peyniri. | |

### 7. İnek Antep Peyniri Taze (Çok Az Tuzlu, Vakumlu Paket) (`antep-peyniri-taze-tuzsuz-inek`)

| Alan | Şimdiki cümle | Önerilen cümle | Kaynak / not |
|---|---|---|---|
| Açıklama | Hiçbir koruyucu veya katkı maddesi içermeyen, tamamen doğal üretim süreciyle hazırlanan peynir, taze ve lezzetli tadıyla sofranızın baştacı olacaktır. | Peynire koruyucu ya da katkı maddesi eklenmez. | Kullanıcı teyidi |
| Açıklama | Çok az tuzlu formülasyonu sayesinde sağlıklı beslenme tercihlerinize uygun, vakumlu paketlemesiyle uzun ömürlü kalitesini koruyan bu peyniri denemenizi öneriyoruz. | Çok az tuzla hazırlanır ve vakumlu pakette gönderilir. | Sağlık iması ve satış dili çıktı (CLAUDE.md). Cayma notu aynen kalır. |
| Üretim | İnek Antep peyniri, taze inek sütlerinin mayalanması ve haşlanarak şekillendirilmesiyle hazırlanan yöresel bir peynir çeşididir. | İnek Antep peyniri, inek sütü mayalanıp telemesi haşlanarak şekillendirilen bir Antep peyniridir. | |
| Üretim | • Çiftliklerden gelen taze inek sütleri toplanır | • Taze inek sütü toplanır | Kullanıcı kararı: "taze inek sütü" denecek |
| Üretim | • Geleneksel yöntemlere uygun şekilde mayalanır | • Süt mayalanır | |
| Üretim | Bu aşama peynirin doğal lezzetini ve dokusunu oluşturur. | (silinir) | Bilgi eklemiyor |
| Üretim | • Doğal yapısı korunarak kısa süre dinlendirilir | • Kısa süre dinlendirilir | |
| Üretim | Bu süreç sayesinde İnek Antep Peyniri, doğal aroması ve taze dokusu korunarak sofralarınıza ulaştırılır. | (silinir) | Şablon kapanış |
| Kullanım (başlık) | Bazı Geleneksel Tatlılarda | Peynirli Tatlılarda | |
| Kullanım | Az tuzlu yapısı sayesinde peynirli irmik helvası gibi yöresel tariflerde dengeli bir lezzet sağlar. | Az tuzlu olduğu için peynirli irmik helvasında tadı dengeler. | "Yöresel" burada peyniri değil tarifi niteliyor; değişiklik isteğe bağlı. |
| Kullanım | Taze Antep peyniri, hem kahvaltılarda hem de geleneksel tariflerde kullanılan çok yönlü bir yöresel peynirdir. | Taze Antep peyniri kahvaltıda da peynirli tatlılarda ve hamur işlerinde de kullanılır. | |
| SEO açıklaması | Katkısız, doğal ve taze Antep Peyniri! İnek sütünden geleneksel yöntemlerle hazırlanan Antep peyniriyle sofralarınıza lezzet katın. Hemen sipariş verin! | İnek sütünden, çok az tuzla hazırlanan taze Antep peyniri. Telemesi haşlanarak şekillendirilir, vakumlu pakette gönderilir. | |
| healthy_label | Doğal | İnek Sütlü | Tebliğ md.17(1)(ğ) tek tür sütte türün adını yazmaya izin veriyor. "Çok Az Tuzlu" önerilmedi, aşağıdaki "Diğer bulgular" 3'e bakın. |

### 8. Antep Usulü Peynirli Börek Sebzeli (`peynirli-borek-sebzeli`)

Kapsam notu: Ürün 3'teki börek notu burada da geçerli. Bu üründe "Antep'in yerel meralarından elde edilen özel peynirler" cümlesi doğrudan içindeki peyniri niteliyor; bunu değiştirmek önerilir.

| Alan | Şimdiki cümle | Önerilen cümle | Kaynak / not |
|---|---|---|---|
| Üretim | Antep'in yerel meralarından elde edilen özel peynirler ve tarlalardan özenle seçilen taze sebzeler, bu geleneksel lezzetin temelini oluşturur. | Bu börek Antep peyniri ve mevsiminde toplanan sebzelerle yapılır. | Aynı metnin adım listesi ("Mevsiminde toplanan sebzeler") |
| Üretim | • Antep peyniri, taze maydanoz ve yöresel yeşilliklerle iç harç hazırlanır | • İç harç Antep peyniri, maydanoz, tarhun ve yeşil soğanla hazırlanır | Kullanıcı teyidi |
| Üretim | • Geleneksel yöntemlerle incecik börek hamurları açılır | • Börek hamuru elde incecik açılır | Kullanıcı teyidi: el açması |
| Üretim (H2) | Doğal İçerik | Malzemeler | |
| Üretim | • Doğal ve taze içeriklerle hazırlanır | (silinir) | |
| Üretim | Bu süreç sayesinde Antep usulü peynirli sebzeli börek, geleneksel lezzeti ve taze dokusu korunarak sofralarınıza güvenle ulaştırılır. | (silinir) | Şablon kapanış |
| Kullanım (isteğe bağlı) | Sebzeli Antep peynirli börek, kahvaltıdan çay saatlerine kadar birçok öğünde tüketilebilen geleneksel bir fırın lezzetidir. | Sebzeli Antep peynirli börek kahvaltıda da çay saatinde de yenir. | Börek için; zorunlu değil |

SEO açıklamasında yasaklı kelime yok.

### 9. Kars Taze Kaşar Peynir (`kars-taze-kasar-peynir`)

| Alan | Şimdiki cümle | Önerilen cümle | Kaynak / not |
|---|---|---|---|
| Açıklama | Almacı Pazarı olarak Kars kaşarını en taze ve doğal haliyle sunmaktayız. Doğal üretim ve özenli paketleme ile müşterilerimize en kaliteli ürünü sağlamaktayız. Kars kaşarını tercih ederek, Türk mutfağının zenginliğini sofranıza taşıyabilir ve eşsiz bir lezzet deneyimi yaşayabilirsiniz. | Kars taze kaşarı pastörize sütten yapılır. Süt şırdan mayasıyla pıhtılaştırılır, teleme haşlama kazanında yoğrulup kalıplanır ve kısa süre dinlendirilir. Dokusu yumuşak ve elastiktir. | Mevcut üretim metni. Cayma notu aynen kalır. |
| Üretim | • Doğal şırdan mayası ile pıhtılaştırılması | • Şırdan mayası ile pıhtılaştırılması | |
| Üretim (H2) | Dinlendirme ve Doğal Yapı | Dinlendirme | |
| Üretim | Kars taze kaşar peyniri, doğal aroması ve taze dokusu korunarak sofralarınıza ulaştırılır. | (silinir) | Şablon kapanış |
| SEO açıklaması | Özel üretim Kars göbek kaşar peyniri ile kahvaltı sofralarınızı zenginleştirin. Doğal ve lezzetli ürünü hemen sipariş verin! | Kars taze kaşar: pastörize sütten, şırdan mayasıyla yapılan, kısa süre dinlendirilen yumuşak ve elastik kaşar peyniri. | Şimdiki metin göbek kaşarın kopyası; yanlış ürünü anlatıyor. |
| healthy_label | Doğal | Şırdan Mayalı | |

### 10. Koyun Keçi Antep Peyniri Taze (Çok Az Tuzlu, Vakumlu Paket) (`keci-antep-peyniri-taze-cok-az-tuzlu-vakumlu`)

Kullanıcı cevabı: süt keçi ve koyun sütü karışımı, keçi sütü daha fazla. Tebliğ md.17(1)(h) karışık sütte türlerin ürün adının yanında "keçi ve koyun sütlerinden üretilmiştir" gibi bir ibareyle yazılmasını, md.17(1)(ı) bunun ürün adıyla aynı puntoda ve çoktan aza sıralanarak yapılmasını istiyor. Aynı bent (h) bu ürünlerin etiketinde inek, koyun, keçi görseli kullanılmasını yasaklıyor; ürün görsellerine bakılmadı. Kullanıcı kararı: ürün adı değişmeyecek ("Koyun Keçi Antep Peyniri Taze …" kalır). Ad koyunu önce, metin keçiyi önce sayıyor; md.17(1)(ı) çoktan aza sıralama istediği için bu sıra farkı avukata sorulacaklara eklendi.

| Alan | Şimdiki cümle | Önerilen cümle | Kaynak / not |
|---|---|---|---|
| Açıklama | Keçi sütünden yapılan bu Antep Peyniri, Türk mutfağının en sevilen lezzetlerinden biridir. | Bu Antep peyniri keçi ve koyun sütü karışımından yapılır; keçi sütü daha fazladır. | Kullanıcı cevabı |
| Açıklama | Hiçbir koruyucu veya katkı maddesi içermeyen doğal formülü ile sağlıklı beslenmenin yanında, taze ve lezzetli bir seçenek sunar. | Peynire koruyucu ya da katkı maddesi eklenmez. | Kullanıcı teyidi. Sağlık iması çıktı. |
| Açıklama | Kahvaltı sofrasından mezeler arasına kadar her yerde kullanabileceğiniz bu peynir, kaliteli ve saf malzemelerin tercih edildiği bir üründür. | Kahvaltıda da mezelerde de kullanılır. | "Saf" ifadesi "doğal" ile aynı işlevi görüyordu. Cayma notu aynen kalır. |
| Üretim | Keçi Antep peyniri, taze keçi sütlerinin mayalanması ve haşlanarak şekillendirilmesiyle elde edilen geleneksel bir peynir çeşididir. | Bu Antep peyniri keçi ve koyun sütünden yapılır. Süt mayalanır, telemesi haşlanarak şekillendirilir. | Kullanıcı cevabı |
| Üretim | • Meralardan elde edilen taze keçi sütleri toplanır | • Taze keçi ve koyun sütü toplanır | Kullanıcı cevabı |
| Üretim | • Geleneksel yöntemlere uygun şekilde mayalanır | • Süt mayalanır | |
| Üretim | Bu aşama peynirin kendine has aroması ve doğal yapısını oluşturur. | (silinir) | Bilgi eklemiyor |
| Üretim | Bu süreç sayesinde Keçi Antep Peyniri, keçi sütünün doğal aroması korunarak sofralarınıza güvenle ulaştırılır. | (silinir) | Şablon kapanış |
| Kullanım (başlık) | Bazı Geleneksel Tatlılarda | Peynirli Tatlılarda | |
| Kullanım | Peynirli irmik helvası gibi yöresel tariflerde, keçi sütünün aroması lezzete derinlik katar. | Peynirli irmik helvasında keçi sütünün aroması belirgin olur. | İsteğe bağlı |
| Kullanım | Taze keçi Antep peyniri, kahvaltılardan geleneksel tariflere kadar mutfakta çok yönlü kullanılan yöresel bir lezzettir. | Keçi ve koyun sütlü taze Antep peyniri kahvaltıda da peynirli tatlılarda ve hamur işlerinde de kullanılır. | |
| SEO açıklaması | Katkısız, doğal ve taze Antep Peyniri! Keçi sütünden geleneksel yöntemlerle hazırlanan Antep peyniriyle sofralarınıza lezzet katın. Hemen sipariş verin! | Keçi ve koyun sütünden, çok az tuzla hazırlanan taze Antep peyniri. Telemesi haşlanarak şekillendirilir, vakumlu pakette gönderilir. | Kullanıcı cevabı |
| healthy_label | Doğal | Keçi ve Koyun Sütlü | Tebliğ md.17(1)(h); sıra keçi, koyun |

### 11. Antep Usulü Zeytinli Börek (Kıymalı ve Cevizli) (`zeytinli-borek`)

İçinde peynir yok; tebliğ kapsamı dışında. Aynı şablondan geldiği için tutarlılık önerisi:

| Alan | Şimdiki cümle | Önerilen cümle | Kaynak / not |
|---|---|---|---|
| Üretim | • Harca doğal nar ekşisi eklenerek dengeli aroma oluşturulur | • Harca nar ekşisi eklenir | |
| Üretim (H2) | Doğal İçerik | Malzemeler | |
| Üretim | • Doal ve taze hammaddelerden hazırlanır | (silinir) | Yazım hatası da var ("Doal") |
| Üretim | Bu titiz üretim süreci sayesinde Antep usulü zeytinli börek, zengin iç harcı ve geleneksel lezzeti korunarak sofralarınıza ulaştırılır. | (silinir) | Şablon kapanış |

## Taslak ürünler (aktif değil)

`dil-peyniri` ve `eski-kasar-peyniri-2-yillik` taslaklarında da `custom.healthy_label` = "Doğal". Aktif edilmeden önce düzeltilmeli. `bos-metinler-ek-alanlar.py` ve `taslak-meta-alanlar-build.py` ürün kurulumunda bu alana varsayılan olarak "Doğal" yazıyor; peynir kategorisinde bu varsayılanın kaldırılması önerilir.

## Diğer bulgular (tebliğ md.17(1)(e) dışında, aynı ürün setinde)

1. "Laboratuvar analizlerinden geçirilir" (ya da "Laboratuvar analizleri uygulanır") taranan 11 ürünün hepsinin üretim metninde var. CLAUDE.md'ye göre laboratuvar ifadesi yalnızca pul biber ve Antep fıstığında yazılır. Kullanıcı kararı: analizle ilgili hiçbir ifade yazılmayacak (ortak öneriler bölümüne bakın).
2. "Katkısız / koruyucusuz / katkı maddesi içermez" ifadeleri 9 üründe geçiyor. Kullanıcı teyidi (2026-12-01): peynir ve böreklerin hiçbirinde katkı maddesi yok; ifadeler kalır.
3. İki ürünün adında "Çok Az Tuzlu" var. "Az tuz" ve "çok az tuz" ifadeleri TGK Beslenme ve Sağlık Beyanları Yönetmeliği'nde sayısal eşiklere bağlı beslenme beyanı olabilir. Bu taslakta kontrol edilmedi; avukata sorulmalı.
4. "Taze" ibaresi: Tebliğ md.17(1)(d)(3) olgunlaştırılmamış beyaz peynir ve kaşar için "taze" kullanımına izin veriyor; md.17(1)(r) ise "taze peynir" adını sürülebilir peynirlere ayırıyor. Antep peynirinin bu sınıflamada nereye düştüğü avukata sorulmalı.
5. Kars Eski Küflü Kaşar: Küf kültürüyle olgunlaştırılıyorsa md.17(1)(ö) etikette "… küf kültürleri kullanılarak olgunlaştırılmıştır" ibaresini, md.17(1)(o) olgunlaştırma süresinin yazılmasını istiyor. Ürün adındaki "Küflü"nün neyi anlattığı teyit edilmeli. Açık: kullanıcı neden önemli olduğunu sordu, cevap bekleniyor.
6. Kars Göbek Kaşar açıklamasında cayma notu yok; diğer peynirlerde var. Göbek ve taze kaşar açıklamaları ChatGPT arayüzünden kopyalanmış `<div class="markdown prose …">` sarmalayıcısı içinde; uygulama sırasında bu fazla HTML de temizlenebilir.
7. Menşe bilgileri: Kars yayla bilgileri tedarikçiden geliyor (kullanıcı teyidi), metinde kalır. Tulum peyniri Erzincan'dan geliyor; "Munzur ve Çimen Dağları" çıkar (ürün 6 tablosu).

## Kullanıcı cevapları (2026-12-01)

1. Salamura Antep peyniri Gaziantep'te yapılıyor.
2. "Koyun Keçi Antep Peyniri": süt karışık, keçi sütü daha fazla.
3. Peynir ve böreklerin hiçbirinde katkı maddesi yok.
4. İnek Antep peyniri için "taze inek sütü" yazılacak.
5. Sebzeli börek: maydanoz, tarhun, yeşil soğan; hamur el açması.
6. `healthy_label`: her ürüne somut değer yazılacak.
7. Analizle ilgili hiçbir ifade yazılmayacak.
8. Kars eski "küflü": peynirin yalnızca kabuğu küflü, küf kültürü kullanılmıyor; md.17(1)(ö) uygulanmaz. Açıklamaya "Peynirin yalnızca kabuğu küflüdür." eklendi.
10. Beyaz peynirde "merada beslenen hayvanlar" bilgisi doğru (kullanıcı teyidi).
11. Antep peyniri şırdan mayasıyla hazırlanıyor.
12. Keçi-koyun Antep peynirinin adı "Keçi Koyun Antep Peyniri Taze (Çok Az Tuzlu, Vakumlu Paket)" yapıldı (sıra keçi, koyun); adres aynı.
9. Kars yayla bilgileri tedarikçiden; tulum Erzincan'dan geliyor.

Açık kalanlar: avukat görüşü (kullanıcı soracak); zeytinli böreğin kullanım metnindeki "geleneksel bir börek" (peynirsiz ürün, dokunulmadı).

## Onaydan sonra uygulama

- Yedek hazır: `yedek-peynir-teblig-oncesi-2026-12-01.json` (açıklama, production, usage, SEO) ve `yedek-peynir-teblig-oncesi-metafield-2026-12-01.json` (bütün meta alanlar ve alt metinler). Uygulama günü yeniden çekilip karşılaştırılmalı.
- Politika, SSS ve İade sayfalarında bu konuya değen metin yok; üçlü değişiklik kuralı tetiklenmiyor.
- Uygulamadan sonra canlı sayfanın ham HTML'inde "doğal", "geleneksel", "köy", "çiftlik" araması tekrar yapılmalı (`peynir-teblig-tara.py` yeni çekilen JSON üzerinde).

## Uygulama kaydı (2026-12-01)

- 11 ürün `productUpdate` ile güncellendi: açıklama, SEO açıklaması, custom.production, custom.usage, custom.healthy_label, tulumda custom.nutritional_info; keçi-koyun ürününde ad. 10 görsel alt metni `fileUpdate` ile güncellendi.
- Uygulamada taslaktan küçük farklar: "Kalite Kontrol ve Paketleme" bölümleri tek cümleye indi ("… tazeliğini koruyacak şekilde özenle ambalajlanır." / vakumlularda "… vakumlu paketlerde ambalajlanır."). Salamura peynirin healthy_label değeri kullanıcı cevabına göre "Şırdan Mayalı" oldu. Kars göbekte "Tamamen katkısız içerik" maddesi "Katkısız içerik" oldu.
- Canlı değerler dosyayla karşılaştırıldı: tek fark salamura açıklamasının sonundaki bir boşluk karakteri (eski metinde bölünmez boşluk vardı). Taze kaşardaki yazım hatası ("kalıplanir") ikinci bir güncellemeyle düzeltildi.
- Geri almak için yedekler: `yedek-peynir-teblig-oncesi-2026-12-01.json`, `yedek-peynir-teblig-oncesi-metafield-2026-12-01.json`.
