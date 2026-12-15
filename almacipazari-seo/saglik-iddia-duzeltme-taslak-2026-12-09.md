# Sağlık iddiası ve "laboratuvar" düzeltme taslağı (2026-12-09)

Durum: öneri. Shopify'a yazılmadı. Skill'ler: seo-audit (alt metin, meta açıklama), copy-editing, humanizer.

Dayanak (önceki dosyayla aynı, `ornek-uyum-duzeltme-2026-12-07.md`): Gıda ve Takviye Edici Gıdalarda Sağlık Beyanı Kullanımı Hakkında Yönetmelik (RG 20.04.2023, sayı 32169) md.4(1)(i), md.4(1)(j), md.5(2)(a), md.10(1). Proje kuralı: "laboratuvar" yalnız pul biber ve Antep fıstığında kalır (SSS: "Pul biber ve Antep fıstığı için aflatoksin analizi yaptırıyoruz."). Hukuki görüş değildir; son metin avukata gösterilmeli.

## Tarama

Tarih 2026-12-09. Kapsam: 274 aktif ürün. Bakılan yerler: `/products/<handle>.js` alt metni ve açıklaması, sunucu HTML'i ve meta açıklama. 0 hata. Müşteri yorumları ayrı tutuldu; yorumlardaki "şifa olsun" gibi ifadeler müşteri içeriği olduğu için listede yok.

| Konu | Ürün | Alan |
|---|---|---|
| "Laboratuvar" cümlesi, istisna dışı ürünlerde | 145 | `custom.production` (Nasıl Üretilir), 44 kalıp |
| Görsel alt metninde iddia | 32 | media alt |
| Açıklamada iddia | 21 | descriptionHtml |
| Nasıl Üretilir / Nerede Kullanılır metninde iddia | 20 | `custom.production`, `custom.usage` |
| Tema ortak bölümü | 274 | tema (aşağıda) |

8 Aralık taslağında (`alt-ve-besin-duzeltme-taslak-2026-12-08.md`) 28 ürünün alt metni hazırdı. Bu taramada 4 yeni ürün çıktı: limonlu-melisa-1, papatya, corbalik-antep-tarhana ("probiyotik"), sirke-elma-500-cc ("probiyotik").

8 Aralık'ta 112 üründe bulunan "Antioksidan kapasitesi" besin tablosu satırı artık yok. 9 Aralık besin yüklemesiyle kalktı.

### Ürün bazında iddialar (alt hariç)

- Açıklama: andiz-pekmezi-630-gr, karanfil, ada-cayi, bamya-tohumu, kabak-cekirdek-ozel-xl ("prostat sağlığına birebir"), uzum-sucuk-cevizli, muskat-hint-cevizi, kisnis, keten-tohumu, kendir-tohumu-kavrulmus, kimyon-toz, kakao-ozel, rezene, yesil-cay-seylan, ihlamur-cicegi, uzum-sari-cekirdeksiz-izmir, kayisi-sari-ozel, dut-beyaz ("cilde iyi gelen"), dut-beyaz-cekirdeksiz-ozel, ceviz-kabuklu-maras-ozel, findikici-giresun-cig, findikici-giresun-kavrulmus.
- Nasıl Üretilir / Nerede Kullanılır: deve-gozu, ada-cayi, irmik ("bebek muhallebisi"), fistik-ezmesi-sargili, fistik-ezmesi-sivi-kahvaltilik, keciboynuzu-tane, keciboynuzu-pekmezi, hurma-acve-ozel-xl-1 ("doğal enerji kaynağı"), zerdecal-toz, zencefil-toz ("aktif bileşen"), limonlu-melisa-1, kisnis, kimyon-toz, misir-puskulu, kiraz-sapi ("Ödem Destekleyici İçeceklerde"), papatya, yesil-cay-seylan, ihlamur-cicegi ("Bağışıklık Destekleyici İçeceklerde"), pirinc-unu-yuvarlamalik ("bebek mamalarında").
- Ayrı sorun: kendir-tohumu-kavrulmus açıklaması baştan sona keten tohumunu anlatıyor. Keten tohumunun açıklamasıyla birebir aynı; yanlış ürün metni.

### Tema ortak bölümü (274 sayfa, tek düzeltme)

1. Blog kartı: "Şiveydiz: Gaziantep'in Doğal Antibiyotiği" başlığı ve "Bağışıklık güçlendiren..." özeti. Düzeltme blog yazısının başlığında ve özetinde yapılır.
2. SSS/ortak metin: "Sizler için her paketi analiz ediyor ve sağlığınız için çalışıyoruz." Aynı sayfadaki SSS yalnız pul biber ve Antep fıstığı için analiz diyor. Öneri: cümleyi kaldırmak.
3. Rozet satırı: "Analizli Ürün ☆". Bütün ürünlerde görünüyor. Öneri: yalnız pul biber ve Antep fıstığı ürünlerinde göstermek ya da kaldırmak.

### Doğrulanamayan ama sağlık iddiası olmayan ifadeler (satıcıya soru)

- "Ürünlerimizde herhangi bir koruyucu, kimyasal veya katkı maddesi kullanmıyoruz." (46 ürün açıklaması)
- "ilaçsız olarak yetiştiriyoruz" (hindistan-cevizi-tam-yagli, ozel-et-kofte-baharati, defne-yapragi, sirke ürünleri)
- "Tarım kimyasallarına karşı bağımsız laboratuvar analizlerinden geçiren..." (sucuk-baharati, ozel-et-kofte-baharati). Gerçekten böyle bir analiz varsa kalabilir.
- Laboratuvar maddesinin yanındaki "Nem ve tazelik kontrolleri yapılır" maddeleri.

## Düzeltme kuralı

- Laboratuvar cümlesi ya da maddesi silinir. Yerine yeni bilgi yazılmaz. Aynı listedeki "saflık ve etken madde testleri" gibi test maddeleri de silinir.
- Sağlık iddiası taşıyan cümle silinir. Cümle bir kullanım bilgisi de taşıyorsa yalnız iddia kısmı çıkar.
- "Etken madde", "faydalı bileşen" ve "mineral içeriği" ifadelerinin yerine "aroma" yazılır.
- Alt metin görseli anlatır.
- Meta açıklama 150-160 karakterdir ve sipariş çağrısıyla biter.

## Örnek 4 ürün

### 1. kimyon-toz

Açıklama, silinecek cümle:
> Yüksek kaliteli kimyonumuz, doğal antioksidanlar içererek sindirim sağlığını destekler.

Nerede Kullanılır, önce:
> Nohut ve fasulye yemeklerinde sindirimi destekleyici olarak da tercih edilir.

Sonra:
> Nohut ve kuru fasulye yemeklerine de konur.

Nasıl Üretilir, silinecek cümle:
> Paketleme öncesinde gerçekleştirilen laboratuvar analizleri ve kalite kontrol testleri ile ürünün saflığı ve mikrobiyolojik uygunluğu doğrulanır.

Meta açıklama, önce: "...Tamamen doğal, katkısız ve analiz edilmiş. Sağlıklı ve güvenilir bir seçim için hemen inceleyin."

Sonra (155): "Kimyon toz: tane kimyonun düşük ısılı değirmende öğütülmüş, katkısız hali. Mercimek köftesi, lahmacun harcı ve bakliyat yemekleri için hemen sipariş verin."

### 2. karanfil

Alt metin (4 görsel), önce: "...yoğun aromasıyla bilinen şifalı ve doğal baharat detayı."

Sonra: "Tane karanfil yakın çekim, dolgun tomurcuklu bütün karanfil."

Açıklama, silinecek cümle:
> Sağlık açısından da faydalı olan karanfil, sindirim sistemini destekler ve antioksidan özellikleriyle vücudunuzu korur.

Nasıl Üretilir, silinecek cümle:
> Paketleme öncesinde uygulanan laboratuvar analizleri ve kalite kontrol testleri ile ürünün saflığı ve uçucu yağ oranı doğrulanır.

### 3. papatya

Alt metin (5 görsel), önce: "Fincanda demlenmiş papatya çayı, uykusuzluk ve stres için tüketilen sakinleştirici etkili sarı göbekli çiçekler."

Sonra: "Fincanda demlenmiş papatya çayı ve sarı göbekli kuru papatya çiçekleri."

Nasıl Üretilir:
- "uçucu yağ ve etken maddelerin en yoğun olduğu tam çiçeklenme döneminde" yerine "tam çiçeklenme döneminde".
- "renk, aroma ve faydalı bileşenlerini muhafaza eder" yerine "renk ve aromasını korur".
- Şu maddeler silinir: "Laboratuvar analizlerinden geçirilir", "Saflık ve etken madde testleri uygulanır".

Nerede Kullanılır:
- Giriş, önce: "Hafif aroması ve rahatlatıcı etkisiyle bilinen papatya, en çok bitki çayı olarak tüketilen geleneksel bitkilerden biridir." Sonra: "Hafif aromalı papatya en çok bitki çayı olarak içilir."
- "Rahatlatıcı İçecek Olarak" başlığı yerine "Akşam Çayı Olarak" yazılır. Altındaki paragraf aynı kalır.
- Kapanış paragrafı silinir: "Papatya, özellikle rahatlatıcı bitki çayı olarak tüketilen doğal ve geleneksel bir bitkidir." Bu paragraf girişi tekrarlıyor.

Meta açıklama, önce: "Doğal ve mis kokulu papatya ile rahatlatıcı çaylar hazırlayın..."

Sonra (154): "Kurutulmuş papatya çiçeğiyle demlikte ya da fincanda papatya çayı hazırlayın. Ihlamur, melisa veya rezeneyle karışım çayı da yapılır. Hemen sipariş verin!"

### 4. kiraz-sapi

Alt metin (3 görsel), önce: "...vücuttaki şişkinliği ve ödemi atmaya yardımcı olan kurutulmuş bitkisel kür."

Sonra: "Fincanda demlenmiş kiraz sapı çayı."

Nerede Kullanılır: "Ödem Destekleyici İçeceklerde" başlığı ve altındaki paragraf silinir: "Bitki çayı olarak tüketildiğinde vücuttaki fazla sıvının atılmasına yardımcı olmak amacıyla tercih edilir."

Nasıl Üretilir:
- "renk, aroma ve mineral içeriğini korumak için önemlidir" yerine "renk ve aromasını korumak için önemlidir".
- Şu maddeler silinir: "Laboratuvar analizlerinden geçirilir", "Saflık ve kalite testleri yapılır".
- "doğal bileşenlerini ve aromasını koruyacak şekilde" yerine "aromasını koruyacak şekilde".

Meta açıklama, önce: "Doğal kiraz sapı ile hafif ve rahatlatıcı çaylar hazırlayın..."

Sonra (154): "Kurutulmuş kiraz sapıyla demleme bitki çayı hazırlayın. Tek başına ya da yeşil çay, mısır püskülü ve rezeneyle karıştırarak demleyin. Hemen sipariş verin!"

## Yükleme planı (onaydan sonra)

1. Değişecek ürünlerin descriptionHtml, seo, production, usage ve media alt değerlerini tarihli dosyaya yedekle.
2. Alt metinler: 8 Aralık dosyası ve 4 yeni ürün, `fileUpdate`.
3. Laboratuvar: 145 ürünün `custom.production` değerinde yalnız ilgili cümle ve madde silinir. Rich text JSON'un geri kalanına dokunulmaz.
4. İddia cümleleri: açıklama, production ve usage, ürün bazında.
5. Tema ortak bölümü ve blog kartı ayrı iş. Önce tema yedeği alınır.
6. Canlı sunucu HTML'inde tekrar tarama yapılır; hedef 0 eşleşme.
