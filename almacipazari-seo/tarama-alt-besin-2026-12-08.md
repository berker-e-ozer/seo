# Canlı ürün sayfası taraması: alt metin ve besin tablosu (2026-12-08)

Yöntem: /products.json ile 274 ürün handle'ı alındı; her ürün sayfasının sunucu HTML'i (script/style hariç) uygulama içi tarayıcıda fetch ile tarandı. Aranan ifadeler: bağışıklık, antioksidan, şifa, mucize, tedavi, organik, laboratuvar, kabızlık, bağırsak, sindirim, aktif bileşen, sennosid, iyi gelir/gelen, detoks, zayıfla, kan yapıcı, kansızlık. 0 hata. 6 Aralık denetimi yalnız açıklama, SEO ve metafield metinlerine bakmıştı; görsel alt metni, besin tablosu ve ortak bölümler bu taramada yeni.

## 1. Görsel alt metninde sağlık iddiası (15 ürün)

- bağışıklık: andiz-pekmezi-630-gr, corekotu, sirke-vitamin-500-cc
- şifa: andiz-pekmezi-630-gr, karanfil, zerdecal-tane, zencefil-tane, hurma-acve-ozel-xl-1
- iyi gelen: ada-cayi, sinameki, zahter-cayi
- bağırsak / kabızlık: sinameki ("bağırsakları çalıştıran ve kabızlığa iyi gelen")
- kan yapıcı: uzum-antep-karasi, uzum-cekirdeksiz-ozbek
- kansızlık: dut-pekmezi
- sindirim: keten-tohumu, rezene

Ayrıca uzum-besni-sari alt metni "çekirdeksiz ... Sultaniye üzümü" diyor; Besni üzümü çekirdekli. Yanlış bilgi.

## 2. Besin tablosunda (`custom.nutritional_info`) "Antioksidan kapasitesi" satırı (112 ürün)

Baharat, kuru meyve, bakliyat, çay, baklava, sirke, helva gruplarının çoğunda. Ayrıca firik-bulguru: "Antioksidan fenolik bileşenler, yüksek". "Aktif Bileşen" satırı: sinameki (Sennosid A-B), zerdecal-toz, zencefil-toz.

Bu satırlar besin değeri değil; sağlık beyanı imasıdır (Sağlık Beyanı Yönetmeliği md.4(1)(i)). Satırın silinmesi önerilir.

Veri tutarsızlığı: aynı üründe `custom.nutritions` (json) ve `custom.nutritional_info` farklı değer veriyor. Örnek: çörekotu demir 66.36 / 9.7 mg, kalsiyum 931 / 265 mg; sinameki lif 80-90 g / 3.2 g. Hangi tablonun sayfada gösterildiği ve kaynağı satıcıya sorulmalı.

## 3. Açıklama / metafield metninde kalan ifadeler (6 Aralık listesiyle büyük ölçüde aynı)

- antioksidan (besin tablosu dışı): yesil-cay-seylan, kimyon-toz, kayisi-sari-ozel, karanfil, ceviz-kabuklu-maras-ozel, dut-beyaz, ada-cayi, dut-beyaz-cekirdeksiz-ozel, kakao-ozel, uzum-sucuk-cevizli
- organik: sumak-eksisi, sumak-tane, sirke-form-500-cc, sirke-vitamin-500-cc, uzum-sucuk-fistikli, sirke-uzum-500-cc, sirke-alic-500-cc, sirke-elma-500-cc (6 Aralık'ta yalnız sinameki vardı; bu 8 ürün yeni)
- sindirim: andiz-pekmezi-630-gr, deve-gozu, ada-cayi, bamya-tohumu, karanfil, kisnis, kimyon-toz
- şifa: ada-cayi, bamya-tohumu, antep-fistik-agacalti-ben
- mucize: keten-tohumu, kendir-tohumu-kavrulmus
- bağışıklık: ihlamur-cicegi; iyi gelen: dut-beyaz; kan yapıcı: antep-fistik-agacalti-ben
- laboratuvar şablonu: 6 Aralık denetimindeki gibi.

## 4. Ortak bölüm (274 ürünün hepsinde)

Ürün sayfalarında blog yazısı kartı: "Şiveydiz: Gaziantep'in Doğal Antibiyotiği" ve "Bağışıklık güçlendiren taze sarımsak ve süzme yoğurdun ..." özeti. Kaynak blog yazısının başlığı ve özeti; düzeltilince 274 sayfanın hepsinden kalkar. Hafızada açık iş olarak duruyordu.
