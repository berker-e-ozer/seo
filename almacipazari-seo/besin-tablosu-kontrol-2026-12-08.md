# Besin tablosu kontrolü: Tablo A ve Tablo B (4 örnek ürün)

Tarih: 2026-12-08
Kapsam: Ürün sayfalarındaki iki besin tablosu. Tablo A = `custom.nutritions`, Tablo B = `custom.nutritional_info`.
Yöntem: Her değer USDA FoodData Central (SR Legacy / Foundation) ve TürKomp kayıtlarıyla karşılaştırıldı. Değerler API ve sayfa çıktısından alındı, hafızadan yazılmadı. Köşeli parantezdeki numaralar sondaki "Kaynaklar" listesine gider.

## Önce bilinmesi gereken iki nokta

1. **Karbonhidrat tanımı iki kaynakta farklı.** USDA'nın "Carbohydrate, by difference" değeri lifi de içerir. Kimyon kaydında protein 17.81 + yağ 22.27 + karbonhidrat 44.24 + su 8.06 toplamı, lif ayrıca eklenmeden 100'e yaklaşıyor [1]. TürKomp'ta karbonhidrat lifi içermiyor. Çörek otu kaydında protein 22.50 + yağ 20.18 + karbonhidrat 10.16 + lif 37.14 + su 5.98 + kül 4.04 = 100.00 [5]. Bu yüzden USDA'dan kopyalanmış bir "karbonhidrat" değeri, lifin ayrı yazıldığı bir etikette lifi iki kez saymış olur. Türk etiketinde hangi tanımın zorunlu olduğu bu çalışmada mevzuattan doğrulanmadı; etiket hazırlayan kişiye veya avukata sorulmalı.
2. **USDA ABD ürününü ölçer.** Besni üzümü, Türk bulguru ve Türkiye'de satılan çörek otu için yerel değer TürKomp'ta varsa o daha yakın referanstır. USDA değerleri yalnızca büyüklük kontrolü için kullanılmalı.

---

## 1) Çörek otu (Nigella sativa tohumu)

### Referans değerler

| Bileşen (100 g) | TürKomp, Çörek otu 12.02.0003 [5] | USDA, Spices, cumin seed (kimyon), FDC 170923 [1] |
|---|---|---|
| Enerji | 387 kcal | 375 kcal |
| Protein | 22.50 g | 17.81 g |
| Yağ | 20.18 g | 22.27 g |
| Karbonhidrat | 10.16 g (lif hariç) | 44.24 g (lif dahil) |
| Lif | 37.14 g | 10.5 g |
| Şeker | kayıtta yok | 2.25 g |
| Doymuş yağ | kayıtta yok | 1.535 g |
| Kalsiyum | kayıtta yok | 931 mg |
| Demir | kayıtta yok | 66.36 mg |
| Potasyum | kayıtta yok | 1788 mg |
| Magnezyum | kayıtta yok | 366 mg |
| Fosfor | kayıtta yok | 499 mg |
| Sodyum | kayıtta yok | 168 mg |
| Çinko | kayıtta yok | 4.8 mg |
| C vitamini | kayıtta yok | 7.7 mg |
| A vitamini | kayıtta yok | 1270 IU |
| B1 (tiamin) | kayıtta yok | 0.628 mg |
| B3 (niasin) | kayıtta yok | 4.579 mg |

USDA SR Legacy ve Foundation veri setlerinde "nigella" aramasında kayıt çıkmadı [4]. Nigella için birincil referans TürKomp kaydıdır; bu kayıtta yalnızca enerji ve makro besinler var, mineral ve vitamin yok [5].

### Tablo A: kimyondan kopya

Tablo A'nın 8 değeri USDA kimyon kaydıyla ondalığına kadar aynı: karbonhidrat 44.24, protein 17.8 (USDA 17.81), yağ 22.27, lif 10.5, kalsiyum 931, demir 66.36, A vitamini 1270 IU, C vitamini 7.7 [1]. Bu kadar eşleşme tesadüf olamaz. Tablo A, çörek otunun değil kimyonun (Cuminum cyminum) tablosu.

Tablo A'daki diğer hatalar:
- Demir 66.36 birimsiz yazılmış. USDA'da birim mg [1].
- Sodyum 0 ve potasyum 0 yazılmış. Kimyonun kendi kaydında bile sodyum 168 mg, potasyum 1788 mg [1]. Bitki tohumunda potasyumun 0 olması mümkün değil; bu alanlar boş bırakılınca 0 yazılmış görünüyor.
- TürKomp'a göre çörek otunda lif 37.14 g; Tablo A 10.5 g diyor. Karbonhidrat TürKomp'ta 10.16 g; Tablo A 44.24 g diyor [5].

### Tablo B: büyük ölçüde yine kimyon, bir kısmı kaynağı bulunamayan değerler

Tablo B'de kimyon kaydıyla örtüşen değerler: karbonhidrat 44 (44.24), lif 10.5, şeker 2.3 (2.25), doymuş yağ 1.5 (1.535), potasyum 1780 (1788), B3 4.6 (4.579), toplam yağ 22 (22.27) [1]. Yani Tablo B de büyük ihtimalle kimyondan türetilmiş, birkaç değeri değiştirilmiş.

Kimyondan farklı olanlar: enerji 345 (kimyon 375), protein 16.5, sodyum 90, kalsiyum 265, demir 9.7, magnezyum 385, fosfor 570, çinko 5.2, B1 0.34. Bu değerlerin hangi kaynaktan geldiğini bulamadım. TürKomp'ta mineral verisi olmadığı için doğru ya da yanlış olduklarını söyleyemiyorum. Literatürde çörek otu mineral değerleri yayımlanmış olabilir, ama bu çalışmada birincil gıda veri tabanından doğrulanmadı.

TürKomp ile karşılaştırınca Tablo B'nin makro değerleri de tutmuyor: protein 16.5 (TürKomp 22.50), karbonhidrat 44 (10.16), lif 10.5 (37.14) [5].

### Sonuç (çörek otu)

İki tablo da güvenilir değil. Tablo A açıkça kimyon tablosu. Tablo B de kimyon temelli; değiştirilmiş değerlerin kaynağı yok. Makro besinler için TürKomp 12.02.0003 kullanılabilir [5]. Mineral ve vitamin satırları için ürünün kendi analiz raporu yoksa bu satırlar yazılmamalı.

---

## 2) Besni sarı kuru üzüm (çekirdekli)

### Referans değerler

| Bileşen (100 g) | USDA Raisins, seeded, FDC 168166 [2] | USDA Raisins, dark, seedless, FDC 168165 [2] | USDA Raisins, golden, seedless, FDC 168164 [2] | USDA Foundation golden seedless, FDC 2758979 [3] | TürKomp Üzüm, siyah, çekirdekli, kuru [6] | TürKomp Üzüm, sultaniye, kuru [7] |
|---|---|---|---|---|---|---|
| Enerji (kcal) | 296 | 299 | 301 (1260 kJ) | kayıtta yok | 312 | 305 |
| Protein (g) | 2.52 | 3.3 | 3.28 | kayıtta yok | 2.35 | 2.42 |
| Yağ (g) | 0.54 | 0.25 | 0.2 | kayıtta yok | 0.23 | 0.20 |
| Karbonhidrat (g) | 78.47 (lif dahil) | 79.3 (lif dahil) | 80.0 (lif dahil) | kayıtta yok | 71.53 (lif hariç) | 70.82 (lif hariç) |
| Lif (g) | 6.8 | 4.5 | 3.3 | 3.006 | 7.20 | 5.14 |
| Şeker (g) | kayıtta yok | 65.2 | 65.7 | 68.7 | glukoz 16.31 + fruktoz 16.14 | glukoz 22.78 + fruktoz 22.18 |
| Doymuş yağ (g) | 0.178 | 0.094 | yaklaşık 0.06 | kayıtta yok | kayıtta yok | kayıtta yok |
| Sodyum (mg) | 28 | 26 | 24 | 13.3 | 26 | 10 |
| Potasyum (mg) | 825 | 744 | 746 | 869 | 969 | 1043 |
| Kalsiyum (mg) | 28 | 62 | 64 | 59.0 | 104 | 61 |
| Demir (mg) | 2.59 | 1.79 | 0.98 | 2.25 | 5.08 | 2.74 |
| C vitamini (mg) | 5.4 | 2.3 | 3.2 | 2.61 | kayıtta yok | kayıtta yok |

Not: 168164 için kcal değeri kayıtta yalnızca kJ olarak döndü; 1260 kJ ≈ 301 kcal hesaplamadır. Doymuş yağ 168164'te asit dökümünden yaklaşık toplandı [2]. TürKomp'ta Besni ya da "sarı çekirdekli" kuru üzüm kaydı yok; en yakın kayıtlar siyah çekirdekli ve sultaniye [6][7].

### Tablo A ile fark

- Karbonhidrat 66.774 g: USDA kayıtlarının hepsinden 11 ile 13 g düşük, TürKomp'tan (lif hariç 70.8 ile 71.5) de düşük. Üç ondalıklı yazım bir veri tabanından alındığını düşündürüyor, ama kaynağını bulamadım.
- Protein 2.996 ve yağ 1.284: yağ, bütün referanslardan (0.20 ile 0.54) 2 ile 6 kat yüksek. Kuru üzüm için 1.28 g yağ makul görünmüyor.
- Lif 3.424: USDA çekirdeksiz kayıtlarına yakın; çekirdekli kayıtlar 6.8 (USDA) ve 7.20 (TürKomp) [2][6]. Çekirdekli üzüm için düşük.
- C vitamini 2.3: USDA "dark, seedless" kaydıyla aynı [2]. Tablo A'nın bir kısmı çekirdeksiz siyah üzüm kaydından alınmış olabilir; kesin değil.
- Sodyum 9, potasyum 813, kalsiyum 50, demir 1.9: referans aralıkları içinde.
- Enerji satırı yok.

### Tablo B ile fark

- Enerji 296: USDA "Raisins, seeded" (168166) ile aynı [2].
- Karbonhidrat 78: 168166'daki 78.47 ile uyumlu; bu değer lif dahil. Tablo B lifi ayrıca 3.7 yazıyor, yani lif iki kez sayılmış olabilir (yukarıdaki not 1).
- Yağ 0.6, doymuş yağ 0.1, protein 2.9: referans aralığında.
- Şeker 59: USDA çekirdeksiz kayıtları 65 ile 69 [2][3]. Biraz düşük ama aynı büyüklükte.
- Lif 3.7: USDA Foundation dark seedless (3.679) ile aynı [3], yani çekirdeksiz üzüm değeri. Çekirdekli üzüm için 6.8 ile 7.2 beklenir [2][6].
- Sodyum 12, kalsiyum 50, demir 1.7, potasyum 750: referans aralığında.

### Sonuç (üzüm)

Tablo B daha makul. Değerleri USDA çekirdekli ve çekirdeksiz kayıtlarının karışımı gibi duruyor ama hiçbiri imkânsız değil. Tablo A'da yağ (1.284 g) ve karbonhidrat (66.774 g) referanslarla uyuşmuyor ve enerji satırı yok. Türkiye'de yetişen üzüm için TürKomp değerleri (özellikle potasyum 969 ile 1043 mg) USDA'dan farklı; Besni üzümünün kendi analizi olmadan kesin değer verilemez.

---

## 3) Çiğ köftelik bulgur (ince, kuru)

### Referans değerler

| Bileşen (100 g) | USDA Bulgur, dry, FDC 170688 (SR Legacy) [8] | USDA Bulgur, dry, raw, FDC 2710820 (Foundation) [8] | TürKomp Bulgur, pilavlık, Gaziantep [9] | TürKomp Bulgur, pilavlık, Karaman [10] |
|---|---|---|---|---|
| Enerji (kcal) | 342 | 349 (Atwater özel) | 357 | 349 |
| Protein (g) | 12.29 | 11.76 | 12.08 | 8.84 |
| Yağ (g) | 1.33 | 2.42 | 3.95 | 2.06 |
| Karbonhidrat (g) | 75.87 (lif dahil) | 75.88 (lif dahil) | 64.97 (lif hariç) | 70.41 (lif hariç) |
| Lif (g) | 12.5 | 11.72 | 6.79 | 6.76 |
| Şeker (g) | 0.41 | kayıtta yok | kayıtta yok | kayıtta yok |
| Doymuş yağ (g) | 0.232 | kayıtta yok | kayıtta yok | kayıtta yok |
| Sodyum (mg) | 17 | 2.18 | 3 | 8 |
| Potasyum (mg) | 410 | 358.3 | 273 | 267 |
| Kalsiyum (mg) | 35 | 34.11 | 19 | 18 |
| Demir (mg) | 2.46 | 2.625 | 0.98 | 1.08 |
| Magnezyum (mg) | 164 | 118.9 | 59 | 62 |
| Fosfor (mg) | 300 | 312.1 | 182 | 185 |
| Çinko (mg) | 1.93 | 2.149 | 1.05 | 1.16 |
| Folat (mcg) | 27 | kayıtta yok | kayıtta yok | kayıtta yok |

TürKomp'ta "köftelik" bulgur kaydı yok; yalnızca iki pilavlık bulgur var [9][10]. İnce bulgurun besin değeri pilavlıktan çok farklı olmamalı, ama bu bir çıkarım, ölçüm değil.

### Tablo A ile fark

- Karbonhidrat 78.6, protein 10.9, yağ 1.4, lif 10.3: USDA aralığına yakın; karbonhidrat USDA'dan 2.7 g yüksek.
- Demir 4.6 mg: USDA'nın yaklaşık 2 katı, TürKomp'un 4 katından fazla [8][9][10]. En şüpheli değer.
- Potasyum 308, kalsiyum 35.9: USDA ile TürKomp arasında, makul.
- Sodyum 0: hiçbir referans 0 değil (2 ile 17 mg). Ölçüm değil, boş alan gibi görünüyor.
- Enerji satırı yok. Kaynağını bulamadım.

### Tablo B ile fark

Tablo B, USDA SR Legacy 170688 kaydının yuvarlanmış hali: enerji 342, yağ 1.3, doymuş yağ 0.2, lif 12.5, protein 12.3, kalsiyum 35, demir 2.5, potasyum 410, fosfor 300, çinko 1.9, folat 27 birebir uyuyor [8]. Uymayanlar:
- Karbonhidrat 75 (USDA 75.87; lif dahil değer, lif ayrıca yazılmış).
- Magnezyum 140 (USDA 164).
- Sodyum 5 (USDA 17).
- Şeker 0.8 (USDA 0.41).

### Sonuç (bulgur)

Tablo B kaynağı belli bir tablo (USDA 170688), ama ABD bulguru. TürKomp'taki Türk bulgurunda lif yaklaşık yarısı (6.8 g), potasyum, magnezyum, fosfor ve demir belirgin düşük [9][10]. Türkiye'de satılan ürün için TürKomp değerleri daha yakın referans. Tablo A'daki demir (4.6 mg) ve sodyum (0) hatalı görünüyor.

---

## 4) Sinameki (kurutulmuş Senna yaprağı)

### Referans değer

Gıda kompozisyon veri tabanlarında kayıt bulunamadı:
- USDA FoodData Central, SR Legacy ve Foundation veri setlerinde "senna" araması sonuç vermedi [4].
- TürKomp gıda listesinde "Sinameki" ya da "Senna" kaydı yok [11].

Bu nedenle iki tablonun değerleri herhangi bir birincil kaynakla doğrulanamadı. Aşağıdaki yorumlar değer önermiyor, yalnızca tutarlılığa bakıyor.

### Tablo A

- Karbonhidrat 0, protein 0, yağ 0 ve diğer bütün satırlar 0. Kurutulmuş bir bitki yaprağında protein ve karbonhidratın sıfır olması mümkün değil; bu değerler ölçüm değil, boş alan.
- Lif "80-90": aralık olarak yazılmış, kaynağı yok. 100 g kuru yaprakta 80 ile 90 g lif varsa, kalan 10 ile 20 g içinde protein, kül ve su da olmalı; tablo bunları 0 gösteriyor. Değerler kendi içinde tutarsız.
- Porsiyon "1 çay kaşığı (2 g)" satıcı bilgisi; doğrulanmadı.

### Tablo B

- Enerji 20 kcal, karbonhidrat 4.8, protein 0.8: 100 g kuru yaprak için çok düşük. Kuru bitki maddesinin büyük kısmı karbonhidrat, lif ve protein olduğu için 100 g kuru yaprağın 20 kcal vermesi beklenmez. Bu değerler demlenmiş çaya ya da başka bir miktara ait olabilir, ama birim belirtilmediği için bilinemiyor. Bu bir çıkarım; ölçüm verisi yok.
- "Aktif Bileşen: Sennosid A-B" bir besin değeri değil. Sennosidler senna'nın laksatif etkisiyle anılan bileşiklerdir. Bu satırın bir gıda besin tablosunda durması etiket ve iddia mevzuatı açısından sorun doğurabilir. Bu bir hukuki değerlendirme değil; metnin avukata gösterilmesi önerilir.
- "Antioksidan kapasitesi: orta" ölçülebilir bir besin öğesi değil, kaynağı yok. Sağlık iddiası gibi okunabilir. Proje kurallarında sağlık iddiası yasak.

### Sonuç (sinameki)

İki tablo da kullanılmamalı. Tablo A imkânsız değerler içeriyor (protein 0, karbonhidrat 0). Tablo B'nin birimi belirsiz ve iki satırı besin değeri değil. Satıcının elinde ürüne ait analiz raporu yoksa bu ürün sayfasında besin tablosu gösterilmemesi daha güvenli.

---

## Genel sonuç

| Ürün | Tablo A | Tablo B | Daha makul olan |
|---|---|---|---|
| Çörek otu | Kimyon (USDA 170923) kopyası | Büyük ölçüde kimyon, bir kısmı kaynaksız | İkisi de değil; makro için TürKomp |
| Kuru üzüm | Yağ ve karbonhidrat tutmuyor, enerji yok | USDA karışımı, makul | B |
| Bulgur | Demir 2 ile 4 kat yüksek, sodyum 0, enerji yok | USDA 170688 kopyası (ABD bulguru) | B, ama Türk bulgurundan farklı |
| Sinameki | İmkânsız sıfırlar | Birim belirsiz, besin dışı satırlar | İkisi de değil |

- Tablo B daha güvenilir ama "doğru" değil. Değerleri çoğunlukla USDA'dan (ABD ürünü) alınmış ve ürünün kendisini ölçmüyor.
- Tablo A sistematik hatalı: başka üründen kopya (çörek otu), boş alanların 0 yazılması (sodyum, potasyum, sinameki), birim eksikliği (demir), enerji satırı yokluğu. Bu sorun 4 üründen 4'ünde var; geri kalan ürünlerde de aynı hataların olması muhtemel, ama bu çalışmada yalnızca 4 ürün kontrol edildi.
- İki tablonun aynı sayfada çelişen değerlerle durması kendi başına güven sorunudur. Hangisi seçilirse seçilsin, sayfada tek tablo kalmalı.

### Satıcıya öneri

1. Ürün ambalajında yasal besin etiketi varsa sitede yalnızca o değerler kullanılsın. Ambalajdaki değer ürünün kendi beyanıdır; veri tabanı ortalaması değildir.
2. Etiket yoksa: Türkiye'de üretilen ürün için önce TürKomp, kayıt yoksa USDA kullanılsın; kaynak ve kayıt numarası ayrı bir dosyada tutulsun. Karbonhidratın lif dahil mi hariç mi olduğu kaynağa göre düzeltilsin.
3. Tablo A (`custom.nutritions`) bütün ürünlerde kaldırılsın ya da gizlensin; tek tablo kalsın.
4. Kimyon kopyası bulunan çörek otu tablosu hemen kaldırılsın.
5. Sinameki için besin tablosu gösterilmesin. "Aktif bileşen" ve "antioksidan kapasitesi" satırları için avukat görüşü alınsın.
6. Bir veri tabanında karşılığı olmayan mineral ve vitamin satırları (ör. çörek otu kalsiyum, demir, magnezyum) yazılmasın.
7. Hangi değerin etikette zorunlu olduğu ve hangi yuvarlama kuralının geçerli olduğu bu çalışmada mevzuattan doğrulanmadı. Son tablo bir gıda mühendisine veya avukata gösterilmeli.

### Kesin olmadığım yerler

- Tablo A'daki üzüm ve bulgur değerlerinin kaynağını bulamadım; "kopya" demiyorum, yalnızca referanslarla uyuşmadığını söylüyorum.
- Tablo B'deki çörek otu mineral değerleri (Ca 265, Fe 9.7, Mg 385, P 570, Zn 5.2) doğrulanamadı; doğru da olabilirler.
- Tablo B'nin birimi sayfada yazmıyor; 100 g varsayımıyla karşılaştırdım. Üzüm ve bulgurda değerlerin 100 g referanslarına oturması bu varsayımı destekliyor. Sinamekide oturmuyor.
- Besni sarı üzüm ve çiğ köftelik bulgur için doğrudan referans kaydı yok; en yakın kayıtlar kullanıldı.

---

## Kaynaklar

Erişim tarihi: 2026-12-08. USDA değerleri FoodData Central API'den (api.nal.usda.gov/fdc/v1) alındı.

1. USDA FoodData Central, SR Legacy, "Spices, cumin seed", FDC ID 170923 (NDB 2014). https://fdc.nal.usda.gov/food-details/170923/nutrients
2. USDA FoodData Central, SR Legacy: "Raisins, seeded", FDC ID 168166 (NDB 9299), https://fdc.nal.usda.gov/food-details/168166/nutrients ; "Raisins, dark, seedless", FDC ID 168165 (NDB 9298), https://fdc.nal.usda.gov/food-details/168165/nutrients ; "Raisins, golden, seedless", FDC ID 168164, https://fdc.nal.usda.gov/food-details/168164/nutrients
3. USDA FoodData Central, Foundation: "Raisins, golden, seedless", FDC ID 2758979, https://fdc.nal.usda.gov/food-details/2758979/nutrients ; "Raisins, dark, seedless", FDC ID 2758980, https://fdc.nal.usda.gov/food-details/2758980/nutrients (bu kayıtlarda protein, yağ ve karbonhidrat değeri yok)
4. USDA FoodData Central arama API'si, veri seti SR Legacy + Foundation, "nigella" ve "senna" sorguları: sonuç yok. https://fdc.nal.usda.gov/
5. TürKomp, "Çörek otu", gıda kodu 12.02.0003. https://turkomp.tarimorman.gov.tr/food-corek-otu-444
6. TürKomp, "Üzüm, siyah, çekirdekli, kuru". https://turkomp.tarimorman.gov.tr/food-uzum-siyah-cekirdekli-kuru-327
7. TürKomp, "Üzüm, yuvarlak çekirdeksiz (sultaniye), kuru". https://turkomp.tarimorman.gov.tr/food-uzum-yuvarlak-cekirdeksiz-sultaniye-kuru-326
8. USDA FoodData Central: SR Legacy "Bulgur, dry", FDC ID 170688 (NDB 20012), https://fdc.nal.usda.gov/food-details/170688/nutrients ; Foundation "Bulgur, dry, raw", FDC ID 2710820, https://fdc.nal.usda.gov/food-details/2710820/nutrients
9. TürKomp, "Bulgur, pilavlık, Gaziantep". https://turkomp.tarimorman.gov.tr/food-bulgur-pilavlik-gaziantep-460
10. TürKomp, "Bulgur, pilavlık, Karaman". https://turkomp.tarimorman.gov.tr/food-bulgur-pilavlik-karaman-523
11. TürKomp gıda listesi (S ve diğer harfler), sinameki/senna kaydı yok. https://turkomp.tarimorman.gov.tr/database?type=foods&harf=S

## Ek: canlı sayfada hangi tablo görünüyor (2026-12-08, ana ajan kontrolü)

corekotu sayfasının sunucu HTML'inde yalnız Tablo B (`custom.nutritional_info`, "Besin Değeri" başlığıyla) var. Tablo A (`custom.nutritions`) değerleri (44.24, 66.36) HTML'de geçmiyor; yayındaki tema bu alanı göstermiyor. Yani müşterinin ve AI tarayıcılarının gördüğü tablo B. Çörek otunda B de kimyon değerlerinden türemiş göründüğü için şu an sayfada yanlış besin bilgisi yayında.
