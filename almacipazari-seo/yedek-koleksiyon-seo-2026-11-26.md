# Koleksiyon metni ve SEO alanları yedeği (2026-11-26, SEO metinleri işlenmeden önce)

## Açıklamalar (descriptionHtml)

Yöresel Yemekler dışındaki 12 koleksiyonun açıklaması aynı kalıpta. Her biri `<p><span data-sheets-root="1">` etiketi içinde, şu iki parçadan oluşuyor:

1. Koleksiyona özel giriş cümlesi.
2. Şu ortak cümleler:

> Saat 14:00'a kadar verilen siparişler aynı gün hazırlanır. İstanbul, Ankara, İzmir, Bursa ve Kocaeli'ye MTN Hızlı Kurye ile gönderilen siparişler kargoya verildikten sonraki gün teslim edilir. Bursa ve Kocaeli'de yalnızca merkez bölgelere gönderim yapılır.

Koleksiyonlara özel giriş cümleleri:

| Koleksiyon | Giriş cümlesi |
|---|---|
| en-cok-tercih-edilenler | En çok tercih edilen ürünlerimizi Türkiye’nin her yerine ulaştırıyoruz. |
| antep-fistiklari | Gaziantep’in eşsiz Antep fıstığı çeşitlerini Türkiye’nin her yerine ulaştırıyoruz. |
| pul-biberler | Antep kırmızı toz ve pul biber çeşitlerini Türkiye’nin her yerine ulaştırıyoruz. |
| kuruyemisler | Gaziantep’in taze kuruyemişlerini Türkiye’nin her yerine ulaştırıyoruz. |
| sarkuteri | Gaziantep’in doğal şarküteri lezzetlerini Türkiye’nin her yerine gönderiyoruz. |
| baharatlar | Gaziantep’in taptaze baharatlarını Türkiye’nin her yerine gönderiyoruz. |
| yoresel-tatlilar | Yöresel Antep tatlılarını Türkiye’nin her yerine ulaştırıyoruz. |
| pekmezler | Antep pekmez çeşitlerini Türkiye’nin her yerine ulaştırıyoruz. |
| caylar | Yöresel Antep çaylarını Türkiye’nin her yerine ulaştırıyoruz. |
| salcalar | Antep’in doğal ve katkısız salçalarını Türkiye’nin her yerine ulaştırıyoruz. |
| kuru-meyveler | Gaziantep’in özenle hazırlanan kuru meyve çeşitlerini Türkiye’nin her yerine ulaştırıyoruz. (sonunda `<br>` var) |
| bakliyatlar | Antep bakliyat çeşitlerini Türkiye’nin her yerine ulaştırıyoruz. (başta boşluk, sonunda `<br>` var) |

Yöresel Yemekler koleksiyonunun açıklaması farklıydı:

```html
<p><span data-sheets-root="1">Antep’in yöresel yemeklerini Türkiye’nin her yerine ulaştırıyoruz.<br></span></p>
<ul>
<li>Siparişlerin zamanında ulaşması için lütfen "VIP KARGO" seçeneğini tercih ediniz. Yurtiçi Kargo seçeneği ile yapılan yemek siparişleri<strong> kabul edilmemektedir.</strong><strong></strong><strong></strong>
</li>
</ul>
```

Bu değişiklikten önceki "100 TL farkla" sürümünün yedeği `yedek-koleksiyon-kargo-2026-11-26.json` dosyasında.

## SEO alanları (başlık | açıklama)

Başlık sütununda "boş" yazan koleksiyonlarda SEO başlığı tanımlı değildi.

- **en-cok-tercih-edilenler:** boş | Doğal ve katkısız lezzetler arasında en çok tercih edilen ürünler burada! Hemen keşfedin, favori tatlarınızı sipariş edin, sofranıza getirelim.
- **antep-fistiklari:** boş | Gaziantep’in en lezzetli Antep fıstığı çeşitleri burada. Taptaze ve doğal fıstıklarımızı hemen sipariş edin, eşsiz lezzeti sofranıza taşıyalım!
- **pul-biberler:** boş | Antep’in kırmızı toz ve pul biber çeşitleriyle yemeklerinize lezzet katın. Şimdi sipariş verin, doğal ve taze biberler kapınıza gelsin!
- **kuruyemisler:** boş | Gaziantep’in taptaze kuruyemişleriyle sağlıklı atıştırmalık keyfini yaşayın. Şimdi sipariş verin, doğal ve lezzet dolu ürünler kapınıza gelsin!
- **sarkuteri:** boş | Katkısız ve doğal şarküteri ürünleriyle sofranızı zenginleştirin. Doğal lezzetleri şimdi keşfedin, güvenle sipariş verin!
- **baharatlar:** boş | Gaziantep’in eşsiz baharatlarıyla yemeklerinize lezzet katın. Taptaze ve doğal seçenekler şimdi sizi bekliyor, hemen sipariş verin!
- **yoresel-tatlilar:** Antep’in Yöresel Tatlıları Kapınıza Gelsin | Antep’in eşsiz yöresel tatlılarıyla sofranızı şenlendirin. Şimdi sipariş verin, taptaze ve doğal tatlılarımız özenle paketlenip kapınıza gelsin!
- **yoresel-yemekler:** Antep’in Yöresel Yemekleri Kapınıza Gelsin | Antep’in yöresel yemeklerini zahmetsizce sofranıza taşıyoruz. Şimdi sipariş verin, Gaziantep’in eşsiz tatları kapınıza gelsin!
- **pekmezler:** boş | Antep’in doğal pekmez çeşitleriyle sofranızı tatlandırın. Katkısız ve lezzet dolu seçenekler için hemen sipariş verin, kapınıza getirelim!
- **caylar:** boş | Gaziantep’in yöresel bitki çaylarıyla gününüze lezzet ve keyif katın. Hemen sipariş verin, taptaze çaylarımız özenle paketlenip kapınıza gelsin!
- **salcalar:** Antep Salça Sipariş | Antep’in doğal ve katkısız salçalarıyla yemeklerinize lezzet katın. Hemen sipariş verin, taptaze salçalar özenle paketlenip kapınıza gelsin!
- **kuru-meyveler:** boş | Doğal Antep kuru meyve çeşitleriyle sağlıklı atıştırmalık keyfini yaşayın. Tazelik ve lezzet kapınızda, hemen sipariş verin!
- **bakliyatlar:** boş | Gaziantep’in özenle seçilmiş bakliyat çeşitleriyle sofranızı zenginleştirin. Şimdi sipariş verin, doğal ve taze bakliyatlar kapınıza gelsin!

Çay koleksiyonunun eski adı: "Yöresel Antep Çayları".
