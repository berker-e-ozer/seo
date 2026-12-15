# Temadaki "doğal / geleneksel / laboratuvar" ifadeleri: düzeltme taslağı (2026-12-01)

Durum: KISMEN UYGULANDI (2026-12-01, kullanıcı onayıyla). Ürün ve koleksiyon şablonları yayında; ana sayfa ve SSS sayfası şablonları bekliyor (aşağıda "Uygulama kaydı").

Bağlam: Peynir ürünlerinin kendi metinleri 2026-12-01'de Peynir Tebliği 2026/24 md.17(1)(e)'ye göre temizlendi (`peynir-teblig-uyum-taslak-2026-12-01.md`). Ama tema, her ürün sayfasına (peynirler dahil) sabit metin ekliyor. Bu taslak o sabit metinler için.

Yayındaki tema: "Horizon çalışma kopyası 2026-11-26" (`gid://shopify/OnlineStoreTheme/187711783212`, MAIN, son değişiklik 2026-11-27).

## Bulunanlar

| Yer | Dosya | Şimdiki metin | Nerede görünür |
|---|---|---|---|
| Ürün ikonları | `templates/product.json` satır 158 (custom-liquid bloğu `custom_liquid_6fyNzV`) | "Doğal", "Belgeli", "Hızlı Teslimat" (sabit metin) | Bütün ürün sayfaları |
| SSS cevabı | `templates/product.json` 1148, `templates/index.json` 2379, `templates/collection.json` 823, `templates/page.sikca-sorulan-sorular.json` 189 | "…mümkün olduğunca katkısız ve geleneksel yöntemlerle üretilmiş ürünlerden oluşur." | Ürün, ana sayfa, koleksiyon, SSS sayfası |
| SSS sorusu | `templates/product.json` 1178, `templates/index.json` 2409, `templates/collection.json` 853 | "Ürünleriniz doğal mı?" / "Ürünlerimiz doğal üretim süreçlerinden geçen, geleneksel yöntemlerle hazırlanan ürünlerden seçilmektedir…" | Ürün, ana sayfa, koleksiyon |
| SSS cevabı | `templates/product.json` 1228, `templates/index.json` 2459, `templates/collection.json` 903, `templates/page.sikca-sorulan-sorular.json` 230 | "…Bölgenin geleneksel lezzetlerini doğrudan üreticilerden temin ederek…" | Ürün, ana sayfa, koleksiyon, SSS sayfası |
| SSS cevabı | `templates/product.json` 1269 (index ve collection'da da var) | "Ürünlerimiz kalite kontrol süreçlerinden geçirilir ve gerekli durumlarda laboratuvar analizleri yapılır…" | Ürün, ana sayfa, koleksiyon |
| SSS sayfası şeması | `templates/page.sikca-sorulan-sorular.json` 875 (FAQPage JSON-LD) | SSS sayfasındaki cevapların aynısı | SSS sayfası (Google ve AI motorları bunu okur) |
| Koleksiyon adı | Koleksiyon `sarkuteri` (26 ürün, peynirler dahil) | "Doğal Şarküteri Lezzetleri" | Koleksiyon sayfası, menü, ürün verisi |

Not: Ürünlerin `custom.healthy_label` alanı temada hiçbir yerde kullanılmıyor. Bugün bu alana yazılan "Şırdan Mayalı" gibi değerler sayfada görünmüyor; ikon metni sabit.

## 1. Ürün ikonu "Doğal"

Öneri A (tavsiyem): ikon metnini ürünün `healthy_label` alanından okut. Alanı boş olan ürünlerde bugünkü gibi "Doğal" yazar; peynirlerde yeni değerler görünür.

Bugünkü satır (custom-liquid içinde):

```liquid
<p class="almaci-product-icons__text">Doğal</p>
```

Önerilen:

```liquid
<p class="almaci-product-icons__text">{{ product.metafields.custom.healthy_label.value | default: 'Doğal' }}</p>
```

Bu değişiklikle birlikte yapılması gerekenler:
- İkon metni `white-space: nowrap` ile tek satır ve üç ikon yan yana duruyor. Uzun değerler telefonda taşar. Peynirlerdeki iki uzun değeri kısaltmayı öneriyorum: "En Az 6 Ay Olgunlaştırılmış" yerine "6 Ay Olgun", "4-6 Ay Olgunlaştırılmış" yerine "4-6 Ay Olgun". "Keçi ve Koyun Sütlü" yerine "Keçi Koyun Sütlü". Diğerleri ("Şırdan Mayalı", "İnek Sütlü") kısa.
- Peynirli böreklerde `healthy_label` boş; A seçeneğinde "Doğal" görünmeye devam eder. Şekerli ve sebzeli börek için "El Açması" önerilir (kullanıcı teyidi: el açması hamur). Zeytinli börekte peynir yok, olduğu gibi kalabilir.
- `dil-peyniri` ve `eski-kasar-peyniri-2-yillik` taslaklarında değer "Doğal"; aktif edilmeden önce değiştirilmeli.

Öneri B: "Doğal" ikonunu bütün ürünlerden kaldırmak. En kolayı, ama peynir dışındaki ürünlerde de ikon gider.

## 2. "Belgeli" ikonu

Hangi belgeyi kastettiği sayfada yazmıyor. Kullanıcıya soru: bu ikon neyi anlatıyor (işletme kayıt belgesi, coğrafi işaret, analiz raporu)? Cevaba göre ya somut hâle getirilir ya kaldırılır. Laboratuvar raporlarına atıf yapıyorsa, laboratuvarların raporların reklamda kullanılmasını yasakladığı not edilmişti (`analiz-raporlari-ozet-2026-11-25.md`).

## 3. SSS metinleri

Bu metinler ürün, ana sayfa, koleksiyon ve SSS sayfasında aynı. CLAUDE.md kuralı gereği hepsi birlikte değişir.

| Soru | Şimdiki cevap | Önerilen cevap | Not |
|---|---|---|---|
| Ürünleriniz katkı maddesi içeriyor mu? | Almacı Pazarı'nda satışa sunulan ürünler mümkün olduğunca katkısız ve geleneksel yöntemlerle üretilmiş ürünlerden oluşur. Ürün içerikleri ve üretim bilgileri ürün sayfalarında açık şekilde belirtilir. | Almacı Pazarı'nda satılan ürünler, mümkün olduğunca katkı maddesi içermeyen ürünler arasından seçilir. Her ürünün içeriği ve üretim bilgisi kendi sayfasında yazar. | "Geleneksel yöntemlerle" çıktı. |
| Ürünleriniz doğal mı? | Ürünlerimiz doğal üretim süreçlerinden geçen, geleneksel yöntemlerle hazırlanan ürünlerden seçilmektedir. Ürünlerin büyük bölümü Gaziantep ve çevresindeki üreticilerden temin edilmektedir. | (soru kaldırılır) | Cevabın ikinci cümlesi "Ürünler nerede üretiliyor?" sorusunda zaten var. Soru yalnızca ürün, ana sayfa ve koleksiyon şablonlarında; SSS sayfasında yok. |
| Ürünler nerede üretiliyor? | Almacı Pazarı'nda yer alan ürünlerin önemli bir kısmı Gaziantep ve çevresinde üretilmektedir. Bölgenin geleneksel lezzetlerini doğrudan üreticilerden temin ederek müşterilerimize ulaştırıyoruz. | Almacı Pazarı'ndaki ürünlerin önemli bir kısmı Gaziantep ve çevresinde üretilir. Bu ürünleri doğrudan üreticilerden alıp gönderiyoruz. Kars kaşarı ve Erzincan tulum peyniri gibi diğer yörelerin ürünleri de kendi bölgelerinden gelir. | Son cümle bugün teyit edilen menşe bilgisine dayanıyor; istenmezse çıkarılabilir. |
| Ürünleriniz analiz ediliyor mu? (ürün, ana sayfa, koleksiyon) | Ürünlerimiz kalite kontrol süreçlerinden geçirilir ve gerekli durumlarda laboratuvar analizleri yapılır. Ürün güvenliği ve kalite standartları önceliğimizdir. | Seçenek 1: soruyu kaldırmak. Seçenek 2: "Pul biber ve Antep fıstığı için aflatoksin analizi yaptırıyoruz." | CLAUDE.md laboratuvar ifadesine yalnızca pul biber ve Antep fıstığında izin veriyor. Bugünkü cevap bütün ürünler için genel bir analiz iddiası taşıyor. |

SSS sayfasındaki analiz cevabı farklı ("…Biber aflatoksin, fıstık, nar ekşisi pestisit ve nar ekşisi HMF analizleri gibi sonuçları Analizlerimiz sayfasında yayınlıyoruz."). Bu cevap ve Analizlerimiz sayfası, laboratuvar izni konusu yüzünden ayrı bir karar; bu taslağın kapsamı dışında bırakıldı.

SSS sayfasındaki değişiklikler FAQPage şemasına da (`page.sikca-sorulan-sorular.json` satır 875) aynen işlenir; görünen metinle şema aynı kalmalı.

## 4. Koleksiyon adı

"Doğal Şarküteri Lezzetleri" koleksiyonunda (26 ürün) peynirler de var; salamura Antep peyniri bunlardan biri, koleksiyonun SEO açıklaması da Antep peyniri, Kars kaşarı ve Erzincan tulumu sayıyor. Öneri: adı "Peynir, Zeytin ve Şarküteri" yapmak. Adres (`/collections/sarkuteri`) değişmez, yönlendirme gerekmez. SEO başlığı zaten "Antep Peyniri, Kars Kaşarı, Zeytin ve Turşu Çeşitleri"; ona dokunulmaz.

## Kapsam dışı ama aynı taramada görülenler

- "Antep'in Doğal ve Katkısız Salçaları" koleksiyonu ve ana sayfadaki "Geleneksel Salçaları İncele" düğmesi: salça, peynir tebliğine girmez.
- Blog yazısı "Şiveydiz: Gaziantep'in Doğal Antibiyotiği" ürün sayfalarındaki blog bölümünde görünüyor. Başlık bir sağlık iddiası; CLAUDE.md sağlık iddiasını yasaklıyor. Ayrı bir iş olarak ele alınmalı.

## Uygulama yolu

- Şablon değişiklikleri `theme_bash` ile yayındaki temada hazırlanır, `theme_commit` ile kaydedilir, `theme_publish` kullanıcı onayıyla yapılır. 2026-11-24'te benzer bir yayın "changed_on_shopify" hatasıyla reddedilmişti; panelden yapılmış değişikliklerin üzerine yazmamak için yayından önce dosyalar yeniden okunur. Alternatif: değişiklikleri kullanıcı tema düzenleyicisinden yapar (ikon bloğu bir "Özel Liquid" bloğu, SSS maddeleri akordeon blokları).
- `healthy_label` kısaltmaları ve börek değerleri `productUpdate` ile yazılır.
- Koleksiyon adı `collectionUpdate` ile değişir.
- Her adımdan önce yedek: şablon dosyalarının bugünkü hâli ve koleksiyon adı `almacipazari-seo/` altına tarihli kaydedilir.

## Kullanıcıya sorular

1. İkon için A (alana göre değişen metin) mi, B (Doğal ikonunu kaldırmak) mı?
2. "Belgeli" ikonu neyi anlatıyor?
3. Ürün sayfasındaki "Ürünleriniz analiz ediliyor mu?" sorusu kaldırılsın mı, yoksa yalnızca pul biber ve Antep fıstığı cümlesi mi kalsın?
4. Koleksiyon adı "Peynir, Zeytin ve Şarküteri" olsun mu?
5. Tema değişikliklerini ben mi yayınlayayım, siz mi tema düzenleyicisinden yaparsınız?

## Kullanıcı kararları (2026-12-01)

1. İkon: metin `healthy_label` alanından okunacak (Öneri A).
2. "Belgeli" ikonu kalıyor.
3. Analiz cevabı hangi ürünlerin analiz edildiğini söyleyecek: "Pul biber ve Antep fıstığı için aflatoksin analizi yaptırıyoruz."
4. Koleksiyon adı "Peynir, Zeytin ve Şarküteri".
5. Yayını ajan yapacak.

## Uygulama kaydı (2026-12-01)

- Yedek: `yedek-tema-dogal-ifadeler-2026-12-01.md` (değişen parçalar) ve `yedek-tema-sablonlar-canli-2026-12-01.json` (dört şablonun yayın öncesi tam içeriği, Admin API'den). Yayın sonrası içerik: `tema-sablonlar-sonrasi-2026-12-01.json`.
- `templates/product.json` ve `templates/collection.json` yayında: ikon metni `{{ closest.product.metafields.custom.healthy_label.value | default: 'Doğal' | escape }}`, "Ürünleriniz doğal mı?" satırı silindi, üç SSS cevabı yeni metinde. Yayın öncesi ve sonrası şablonlar karşılaştırıldı; yalnızca bu alanlar değişti.
- `templates/index.json` ve `templates/page.sikca-sorulan-sorular.json` YAYINLANAMADI: `theme_publish` "changed_on_shopify" verdi (iki dosya Shopify'da 26.11 09:20:56'da, sandbox kopyasından birkaç saniye önce güncellenmiş). Bu iki dosyadaki değişiklikler sandbox'ta geri alındı; yayın sonrası md5 değerleri yayın öncesiyle aynı, yani bu dosyalara dokunulmadı.
- `healthy_label`: kars-eski "6 Ay Olgun", tulum "4-6 Ay Olgun", keçi-koyun "Keçi Koyun Sütlü", şekerli ve sebzeli börek "El Açması"; taslaklarda dil-peyniri "İnek Sütlü", eski-kasar-peyniri-2-yillik "2 Yıl Olgun".
- Koleksiyon `sarkuteri` adı "Peynir, Zeytin ve Şarküteri" (adres aynı).
- Canlı kontrol (tarayıcı, kars-eski-kasar-peynir): ikonlar "6 Ay Olgun / Belgeli / Hızlı Teslimat"; "Ürünleriniz doğal mı?" yok; "laboratuvar analizleri" yok; yeni analiz cevabı ve koleksiyon adı görünüyor. baklava-1 sayfasında ikon "Doğal" (alanı boş ürün), beklendiği gibi.

## Kalan iş: ana sayfa ve SSS sayfası (tema düzenleyicisinden)

Ana sayfa (Tema düzenleyici > Ana sayfa > SSS akordeonu):
1. "Ürünleriniz doğal mı?" satırını silin.
2. "Ürünleriniz katkı maddesi içeriyor mu?" cevabı: Almacı Pazarı’nda satılan ürünler, mümkün olduğunca katkı maddesi içermeyen ürünler arasından seçilir. Her ürünün içeriği ve üretim bilgisi kendi sayfasında yazar.
3. "Ürünler nerede üretiliyor?" cevabı: Almacı Pazarı’ndaki ürünlerin önemli bir kısmı Gaziantep ve çevresinde üretilir. Bu ürünleri doğrudan üreticilerden alıp gönderiyoruz. Kars kaşarı ve Erzincan tulum peyniri gibi diğer yörelerin ürünleri de kendi bölgelerinden gelir.
4. "Ürünleriniz analiz ediliyor mu?" cevabı: Pul biber ve Antep fıstığı için aflatoksin analizi yaptırıyoruz.

SSS sayfası (Tema düzenleyici > Sayfalar > sikca-sorulan-sorular şablonu):
1. 2. ve 3. maddedeki iki cevap aynı metinle değişir (bu sayfada kesme işareti düz: Pazarı'nda).
2. Aynı şablondaki "Özel Liquid" bloğunda FAQPage şeması var; aynı iki cevap orada da değiştirilmeli (görünen metinle şema aynı kalmalı).
3. Bu sayfadaki analiz cevabı (Analizlerimiz bağlantılı) bu işin kapsamı dışında, değişmiyor.

Alternatif: ajan yayındaki temanın yeni bir kopyasını (`themeDuplicate`) açar, değişiklikleri orada yapar ve kopyayı yayınlar. Kopya taze olduğu için çakışma olmaz, ama yayındaki tema bütünüyle değişir; kullanıcı onayı gerekir.

## Tema kopyası (2026-12-01, kullanıcı isteği)

- Yayındaki temanın kopyası açıldı: "Horizon çalışma kopyası 2026-12-01" (`gid://shopify/OnlineStoreTheme/187829649708`, yayında DEĞİL).
- Kopyada `templates/index.json` ve `templates/page.sikca-sorulan-sorular.json` düzeltildi ve kaydedildi (ana sayfa SSS: "Ürünleriniz doğal mı?" silindi, üç cevap yeni metinde; SSS sayfası: iki cevap ve FAQPage şeması). FAQPage şeması geçerli JSON, 13 soru.
- Kopya ile yayındaki tema karşılaştırıldı (ayarlar, başlık/altbilgi grupları, tr dil dosyaları, bütün şablonlar): yalnızca bu iki dosya farklı; bu iki dosyada da yalnızca hedef alanlar değişti. İçerik: `tema-kopya-sablonlar-2026-12-01.json`.
- `theme_publish` "Only agent-created themes can be published here" diye reddetti. Kopyayı kullanıcı panelden yayınlayacak: Online Mağaza > Temalar > "Horizon çalışma kopyası 2026-12-01" > Yayınla.
- Uyarı: kopya alındıktan sonra yayındaki temada (187711783212) panelden yapılan değişiklikler kopyada yok. Yayına kadar eski temada düzenleme yapılmamalı.

## Yayın ve canlı kontrol (2026-12-01)

- Kullanıcı kopyayı panelden yayınladı: MAIN artık "Horizon çalışma kopyası 2026-12-01" (`187829649708`). Önceki tema (`187711783212`) yayında değil, yedek olarak duruyor. Mağazada 14 tema var.
- Canlı kontrol (tarayıcı): ana sayfada "Ürünleriniz doğal mı?", "katkısız ve geleneksel", "geleneksel lezzetlerini", "laboratuvar analizleri" yok; üç yeni cevap var, tek H1. SSS sayfasında iki yeni cevap görünür metinde ve şemada (FAQPage geçerli, 13 soru). Keçi koyun peyniri sayfasında yeni ad, ikon "Keçi Koyun Sütlü / Belgeli / Hızlı Teslimat", laboratuvar ifadesi yok, cayma notu duruyor.
- Durum: TAMAMLANDI. Kapsam dışı kalanlar: salça koleksiyon adı ve ana sayfa düğmesi ("Doğal", "Geleneksel"), "Şiveydiz: Gaziantep'in Doğal Antibiyotiği" blog başlığı (sağlık iddiası), SSS sayfasındaki Analizlerimiz bağlantılı analiz cevabı.
