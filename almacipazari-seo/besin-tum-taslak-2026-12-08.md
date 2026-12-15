# Besin tabloları: tüm ürünler taslağı (2026-12-08)

Shopify'a yazılmadı. Gönderim dosyası: `besin-tum-gonder-2026-12-08.json`. Satır satır özet: `besin-tum-ozet-2026-12-08.txt`. Kaynak listesi: `besin-kaynaklar-2026-12-08.md`.

## Kapsam
- `custom.nutritional_info` alanı olan 259 üründen 256'sına tablo üretildi (aktif, taslak ve arşiv dahil). 3 ürün bilerek boş: sinameki, deve-gozu, kiraz-sapi (bkz. `demleme-arastirma-2026-12-09.md` bölüm 7).
- Kaynak sırası: TürKomp 184, USDA 56, Open Food Facts etiketleri 7, literatür/hesap 12.
- Eşleşme türü: doğrudan 96, yakın 144, genel 19.
- Kural: 100 g başına (limonlu melisa ve mate 100 ml demlenmiş çay, dipnotta hazırlama ölçüsüyle), %GD yok, karbonhidrata lif dahil değil, tuz = sodyum × 2,5. Her tablonun altında kaynağı söyleyen italik dipnot var.

## Zayıf ya da varsayıma dayanan tablolar (G)
| Ürün | Dayanak | Not |
|---|---|---|
| lahmacun | 46 lahmacun etiketinin ortancası | yemek; makul |
| uzum-sucuk-cevizli, uzum-sucuk-fistikli | 12 cevizli sucuk etiketinin ortancası | fıstıklı için ayrı etiket yok |
| fistik-ezmesi-sivi-kahvaltilik, fistik-ezmesi-sargili | tek ürün etiketi (şekerli Antep fıstığı ezmesi) | tarif farklıysa değer sapar |
| firik-bulguru | tek ürün etiketi | |
| ozel-kahvaltilik-zahter | tek "Zahter" etiketi; doymuş yağ, şeker ve tuz 0 | karışımda tuz veya susam varsa yanlış |
| sumak-toz, sumak-tane | Molecules 2022 analizi | karbonhidrata lif dahil; lif ayrı verilmemiş |
| mahlep | Güven ve ark. 2023 | karbonhidrata lif dahil |
| bamya-tohumu | üç çeşit ortalaması | |
| haspir-safran | aspir taç yaprağı analizi | protein %1,8 düşük görünüyor; tek kaynak |
| ucu-bir-arada-salca | satıcı oranı: gizli | TürKomp acı/tatlı ayırmıyor, biber payı tek kayıttan; oran sayfada yazmaz |
| karisik-antep-cerezi | satıcı oranı: menengiç, buğday, kendir, kırık leblebi (oran gizli) | menengiç: Özcan 2004; şeker satırı yok (menengiçte veri yok) |
| kuru kabak (3 ürün), dolmalik-acur | taze kayıt %10 neme ölçeklendi | önceki turdan |
| limon-tuzu | sitrik asit, Ek-10 faktörü | önceki turdan |

## Yakın eşleşmede dikkat isteyenler
- antep-kahkesi, ramazan-kahkesi: TürKomp'ta kahke yok; tatlı bisküvi (petit beurre) kullanıldı.
- zeytinli-borek: kıymalı-cevizli zeytinli börek; kayıt dondurulmuş peynirli börek.
- sucuk-baharati: köfte harcı baharat karışımı kaydı.
- sarimsak-tursusu: taze sarımsak kaydı; salamura tuzu bilinmediği için tuz satırı çıkarıldı.
- koruk-tursusu: lahana turşusu kaydı.
- sumak-eksisi: nar ekşisi kaydı.
- ozel-tavuk-baharati: USDA "poultry seasoning" (ABD tipi karışım).

## Tutarlılık kontrolü (2026-12-08, ikinci tur)
Tüm sette enerji ile makro besinler karşılaştırıldı, şeker > karbonhidrat, doymuş > toplam yağ ve 100 g'ı aşan toplamlar arandı.
- Düzeltildi: kirmizi-karabiber pembe biber (Schinus) sanılmıştı; açıklamaya göre olgun karabiber. TürKomp karabiber kaydına alındı.
- Düzeltildi: yesil-cay-seylan USDA kaydında kJ yoktu; kcal'den çevrildi.
- Düzeltildi: firik etiketinde karbonhidrata lif dahildi (77 g kh + 13 g lif enerjiyi tutmuyor); lif çıkarıldı, 64 g.
- Düzeltildi (2026-12-09): ozel-kahvaltilik-zahter için kullanılan tek etiket tutarsızdı. Tarif açıklanmadığı için 13 zahter/za'atar karışımı etiketinin ortancası alındı (enerjisi makrolarla tutmayan 8 etiket ve 1 tekrar elendi). Dipnotta tarif yok. Tuz 4,0 g benzer ürünlerden; ürünün kendi tuzu farklı olabilir.
- Çay birimi (2026-12-09): Gıda Etiketleme ve Tüketicileri Bilgilendirme Yönetmeliği md.36(2) değerlerin gıdanın satışa sunulduğu hâline göre verilmesini ister; tüketime hazır hâl ancak ayrıntılı hazırlama talimatıyla verilebilir. Ek-14 madde 8 çay ve bitki infüzyonlarını zorunlu beslenme bildiriminden muaf tutar. Bu yüzden çaylar 100 g kuru ürün olarak verildi: siyah çaylar, yeşil çay (TürKomp kuru çay, yakın), ada çayı (USDA öğütülmüş adaçayı), papatya (Almosawi 2020), mısır püskülü (Hasanudin 2012), ıhlamur ve zahter çayı (TürKomp).
- Kullanıcı kararı (2026-12-09): güvenilir hazırlama ölçüsü olanlar 100 ml demlenmiş değerle kalır, olmayanlar boş bırakılır.
- Uygulandı: md.36(2) hazırlama talimatı dipnota yazıldı. limonlu-melisa-1: 150 ml kaynar suya 1,5-4,5 g (EMA). mate-cayi: 150 ml kaynar suya 2,5 g, 15 dakika (EMA taslak).
- Boş: sinameki ve deve-gozu (sennozit oranı yok), kiraz-sapi (resmî ölçü yok). Mevcut `nutritional_info` değerleri yedekten sonra silinecek.
- Düzeltildi (2026-12-09): haspir-safran Cafaro ve ark. 2025 (PMC12679661) birincil analizine alındı: protein 14,9 g, yağ 3,9 g, lif 23,5 g, 312 kcal (hava kurusu, %8 nem). Önceki derlemedeki %1,8 protein bu çalışmayla uyuşmuyor.
- Bilgi: kişniş, yenibahar, karanfil ve tarhunda USDA enerjisi makrolardan %15-25 düşük. USDA bu baharatlarda besin öğesine özel çevrim faktörü kullanıyor; değer kaynaktaki gibi bırakıldı.

## Kontrol sırasında görülen başka sorunlar (besin tablosu dışı, ayrı iş)
- Bitki çaylarının "Nasıl Üretilir" alanlarında "Laboratuvar analizlerinden geçirilir" ve "etken madde testleri" geçiyor (CLAUDE.md yasak sözcük; satıcı verisiyle doğrulanmadı).
- "Nerede Kullanılır" alanlarında sağlık iddiası var: kiraz sapı "ödem destekleyici", deve gözü "sindirim destekleyici", melisa "yatıştırıcı etkisi".
- Düzeltme (2026-12-09): deve gözü = açlık otu = erkek sinameki (Senna/Cassia). İki ürün büyük ihtimalle aynı tür; satıcıdan Latince ad ve kullanılan kısım istenecek.
- Sinameki ve deve gözü için Bakanlık Bitki Listesi şartları var (2022 bilimsel görüşleri): günlük miktar ≤18 mg sennozit B, günlük miktar etikette, "Hamileler, emzirenler ve 12 yaş altı çocuklar tarafından kullanılmamalıdır", "15 günden fazla kullanılmamalıdır". Ayrıntı ve kaynak: demleme-arastirma-2026-12-09.md. Avukata gösterilecek.

## Kaynakta olmayan satırlar
Kaynakta veri yoksa satır yazılmadı, uydurulmadı. 50 üründe en az bir temel satır eksik:
- **Pul biber ve toz biber (13 ürün, isot dahil):** TürKomp kaydında yağ ve tuz yok. Tabloda yağ satırı görünmeyecek. Kullanıcı kararı (2026-12-08): olduğu gibi bırakılır, USDA ile tamamlanmaz.
- Elma sirkesi (4 ürün) ve ıhlamur: yağ yok (değer pratikte 0).
- Antep fıstığı (5), hurma (4), kekik (3), karabiber (2), bal (2), baharat karışımı (2), domates salçası, kakao, un, pekmez, çörek otu, sarımsak tozu, hindistan cevizi ve literatür ürünleri (6): tuz satırı yok.

## Kapsam dışı kalanlar
`nutritional_info` alanı hiç olmayan ürünler bu taslakta yok. Aralarında yemekler de var: icli-kofte, eksili-ufak-kofte, lor-boregi, lahmacun-narli-soganli, fistikli-sekerli-borek, fistikli-kurabiye. Bunlara alan açılıp açılmayacağı ayrı karar.

## Yükleme planı ("yükle" denince)
1. 259 ürünün `nutritional_info` ve `nutritions` değerlerini tarihli yedeğe al.
2. `metafieldsSet` ile 25'lik gruplar hâlinde yaz.
3. Eski, çelişkili `custom.nutritions` JSON alanlarını sil.
3a. `besin-tum-sil-2026-12-08.json` listesindeki 3 ürünün (sinameki, deve-gozu, kiraz-sapi) `nutritional_info` alanını sil.
4. 4 ürünü canlı sayfanın ham HTML'inde doğrula (TürKomp, USDA, OFF ve hesap örneği birer tane).

Hukuki not: Bu tablolar ürünün kendi analizi değildir ve dipnotta öyle yazar. Satış etiketinde kullanılacaksa gıda mühendisi veya avukat görüşü alınmalı.
