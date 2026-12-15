# almacipazari.com.tr aktif ürün SEO ve AI-SEO denetimi (2026-12-06)

Kapsam: Shopify'da durumu ACTIVE olan 275 ürünün tamamı. Veri Shopify Admin GraphQL ile çekildi (`denetim-aktif-1/2/3-2026-12-06.json`). Kontroller `denetim-aktif-2026-12-06.py` ile çalıştırıldı. Ürün bazında tam liste `denetim-urun-listesi-2026-12-06.csv` dosyasında (Excel ile açılır, ayraç `;`). Canlı sitede örnek sayfa, robots.txt, sitemap, llms.txt ve JSON-LD kontrolü yapıldı. Canlı mağazada hiçbir şey değiştirilmedi.

Kullanılan skill'ler: seo-audit, ai-seo, schema.

## Özet

Sorunsuz ürün yok; her üründe en az bir bulgu var. Teknik temel sağlam: robots.txt AI botlarını engellemiyor, sitemap var, her ürün sayfasında tek H1 ve kendine işaret eden canonical var, ürün metinleri sunucu HTML'inde görünüyor, Product ve Offer JSON-LD'si yerinde. Sorunlar içerikte ve SEO alanlarında toplanıyor.

En önemli beş sorun:

1. **Uyum riski taşıyan ifadeler.** 19 üründe sağlık veya abartı iddiası var (antioksidan, şifa, mucize, bağışıklık, tedavi, organik). Çörek otunun canlı meta açıklaması "doğanın şifalı mucizesi" diye başlıyor ve Google sonuçlarında bu cümle görünüyor.
2. **"Laboratuvar" kalıbı.** 150 üründe, çoğu "Nasıl Hazırlanır" alanında, "laboratuvar analizleri uygulanır" türünden aynı şablon cümle var. Hem proje kuralına aykırı hem de kanıtı olmayan bir iddia.
3. **SEO başlığı boş.** 178 üründe SEO başlığı yok; Google'a "Çörekotu – Almacı Pazarı" gibi kısa ve aramayla eşleşmeyen başlık gidiyor.
4. **Meta açıklama boş veya kısa.** 28 üründe boş, 157 üründe 140–165 karakter aralığı dışında (çoğu 100–139).
5. **İnce içerik.** 31 ürünün açıklaması 25 kelimenin altında; 23 ürünün toplam metni 150 kelimenin altında.

Hızlı kazanımlar: sağlık iddialarını temizlemek (19 ürün), iki çift aynı meta açıklamayı ayırmak, 18 üründe boş görsel alt metnini doldurmak, `fistikli-kurabiye` ve `kirmizi-erik` ürünlerine görsel ve koleksiyon atamak.

## Teknik ve site düzeyi bulgular

| Kontrol | Sonuç | Durum |
|---|---|---|
| robots.txt | Yalnızca `User-agent: *` ve adsbot-google grupları, sitemap satırı. GPTBot, OAI-SearchBot, PerplexityBot, ClaudeBot engelli değil. | Sorun yok |
| Sitemap | Sitemap index var; `sitemap_agentic_discovery.xml` de listede. | Sorun yok |
| Canonical | Örnek dört sayfada (kinoa, cir-kayisi, corekotu, antep-fistik-klasik) www alan adına kendine işaret ediyor. Çıplak alan adı 301 ile www'ya gidiyor. | Sorun yok |
| H1 | Örnek sayfalarda tek H1. Hiçbir ürün açıklamasında ikinci H1 yok. | Sorun yok |
| Sunucu HTML | Açıklama ve "Nasıl Hazırlanır" metni JavaScript çalışmadan HTML'de görünüyor. | Sorun yok |
| JSON-LD | Product, ProductGroup, Offer, Brand, Organization, WebSite, ContactPoint, PostalAddress var. | Kısmen |
| BreadcrumbList | Yok. | Düşük öncelik |
| AggregateRating | Yok. Yorum verisi şemaya aktarılmıyor. | Orta öncelik |
| llms.txt | 200 dönüyor ama içerik Shopify'ın otomatik "Agent Instructions" metni (75 satır, 1 ürün bağlantısı). Marka, menşe, kategori ve kargo özeti yok. | Orta öncelik |

**AggregateRating.** Etki: Orta. Kanıt: örnek sayfaların JSON-LD'sinde `aggregateRating` alanı yok. Düzeltme: Judge.me yorum sayısı ve puanı Product şemasına eklenebilir; yalnızca sayfada görünen gerçek yorumlar için. Öncelik: Orta.

**llms.txt.** Etki: Orta (Google için gerekmiyor; ChatGPT, Perplexity ve Claude gibi motorlar okuyabiliyor). Kanıt: canlı dosya Shopify'ın varsayılan ajan talimatı. Düzeltme: Shopify bu dosyayı otomatik üretiyor; özelleştirme imkânı ayrıca araştırılmalı. Öncelik: Orta.

## Sayfa içi bulgular

### SEO başlığı

- **Sorun:** 178 üründe SEO başlığı boş, ürün adı kullanılıyor. 15 üründe başlık 30–45 karakter aralığı dışında.
- **Etki:** Yüksek. Kısa ürün adları ("Çörekotu", "Kakule") fiyat ve gramaj aramalarıyla eşleşmiyor.
- **Kanıt:** `seo.title` alanı boş; tema her başlığa " – Almacı Pazarı" ekliyor.
- **Düzeltme:** Yayındaki diğer ürünlerle aynı kalıpta 33–43 karakterlik başlık ("Ürün Adı Fiyatı, gramaj ya da kullanım"). Yazmadan önce her ürün için arama sonuçlarına bakılmalı (seo-audit kuralı).
- **Öncelik:** Yüksek.

### Meta açıklama

- **Sorun:** 28 üründe boş. 157 üründe uzunluk 140–165 dışında; 5'i 160'ın üstünde, kalanı kısa. 77 üründe harekete geçiren cümle yok. İki çift aynı: `cevizici` ile `cevizici-ozel-maras`, `hurma-medine-mebrum-ozel` ile `cennet-hurmasi`.
- **Etki:** Yüksek (boş ve aynı olanlar), Orta (uzunluk).
- **Kanıt:** `seo.description` alanı.
- **Boş olanlar:** dolmalik-biber-tatli-kirmizi, irmik, ada-cayi, deve-gozu, atom-sus-biber, bamya-kurusu, domates-kurusu, antep-fistik-ici-gulic, antep-fistik-ici-kusgozu, fistik-ezmesi-sivi-kahvaltilik, muska-antep-fistikli, ay-cekirdek-siyah-dakota-xl, badem-sekeri, bamya-tohumu, haspir-safran, kakao-ozel, karanfil, keciboynuzu-toz, kekik-top-bilye, hazir-kahve-gold, keciboynuzu-tane, fistik-ezmesi-sargili, sumak-eksisi, ozel-kahvaltilik-zahter, fitil-lokum-bol-fistikli, pilavlik-yer-fistigi, fistikli-kurabiye, tatli-isot.
- **Düzeltme:** 150–160 karakter, ilk cümlede ürün ve satıcıya özgü bilgi, sonda sipariş çağrısı.
- **Öncelik:** Yüksek.

### Başlık yapısı (H2/H3)

- **Sorun:** 234 üründe H3 başlıkların çoğu soru biçiminde değil. Sık kullanılan H2'ler şablon: "X Nasıl Üretilir?" (191 ürün), "Kalite Kontrol ve Paketleme" (119), "Doğal İçerik" (46), "Kalite ve İzlenebilirlik" (37).
- **Etki:** Düşük–Orta. AI cevapları soru biçimindeki başlığın altındaki paragrafı alıntılıyor; şablon başlıklar her üründe aynı olduğu için ayırt edici değil.
- **Düzeltme:** H3'leri insanların sorduğu biçime çevirmek ("Kinoa kaç dakika haşlanır?"). "Kalite Kontrol ve Paketleme" gibi bölümleri ürüne özgü bilgiyle değiştirmek ya da kaldırmak.
- **Öncelik:** Orta (yeni metin yazılırken birlikte yapılmalı).

### Görsel

- **Sorun:** `fistikli-kurabiye` ve `kirmizi-erik` ürünlerinde görsel yok. 18 üründe en az bir görselin alt metni boş.
- **Boş alt metinli ürünler:** cir-kayisi, uzum-kilis-karasi-xl, antep-peyniri-taze-tuzsuz-inek, haspir-safran, limon-tuzu, ozel-tavuk-baharati, kabak-cekirdek-ozel-xl, taze-antep-ben-fistik, okula-merhaba-paketi, icli-kofte, keci-antep-peyniri-taze-cok-az-tuzlu-vakumlu, koruk-tursusu, turk-kahvesi, uzum-pekmezi-sivi, yuvalama, mangal-seti, 5li-salca-seti-yeni-sezon, tatli-isot.
- **Etki:** Yüksek (görselsiz ürün Google Shopping'e girmez), Orta (alt metin).
- **Öncelik:** Yüksek / Orta.

### İç bağlantı ve site yapısı

- **Sorun:** 179 ürünün açıklamasında başka ürüne ya da koleksiyona bağlantı yok. `fistikli-kurabiye` ve `kirmizi-erik` hiçbir koleksiyonda değil.
- **Etki:** Koleksiyonsuz ürünler için Yüksek (menüden ulaşılamıyor), bağlantı için Düşük.
- **Düzeltme:** İki ürünü uygun koleksiyona eklemek. Açıklamaların sonuna ilgili koleksiyon bağlantısı (yayındaki bazı ürünlerde olduğu gibi).
- **Öncelik:** Yüksek / Düşük.

### Merchant alanları

- **Sorun:** 275 ürünün hepsinde ürün tipi (`productType`) boş. Shopify ürün kategorisi boş olan ürün çıkmadı.
- **Etki:** Düşük. Kategori dolu olduğu için Google Shopping eşleşmesi çalışıyor; ürün tipi iç filtreleme ve otomatik koleksiyonlar için işe yarar.
- **Öncelik:** Düşük.

## İçerik bulguları

### Uyum riski taşıyan ifadeler

- **Sorun:** Proje kuralları ve gıda mevzuatı açısından riskli ifadeler.

  | İfade | Ürün sayısı | Örnekler |
  |---|---|---|
  | antioksidan | 11 | ada-cayi, ceviz-kabuklu-maras-ozel, dut-beyaz, kayisi-sari-ozel, corekotu |
  | şifa / şifalı | 8 | ada-cayi, bamya-tohumu, biberiye, corekotu, misir-puskulu, sinameki |
  | mucize | 3 | kendir-tohumu-kavrulmus, corekotu, keten-tohumu |
  | bağışıklık | 3 | uzum-besni-sari, corekotu, ihlamur-cicegi |
  | tedavi | 1 | uzum-besni-sari |
  | organik | 1 | sinameki |

  Toplam 19 ürün: ada-cayi, kendir-tohumu-kavrulmus, ceviz-kabuklu-maras-ozel, dut-beyaz, dut-beyaz-cekirdeksiz-ozel, kayisi-sari-ozel, uzum-besni-sari, bamya-tohumu, biberiye, corekotu, ihlamur-cicegi, yesil-cay-seylan, misir-puskulu, sinameki, kakao-ozel, karanfil, keten-tohumu, kimyon-toz, uzum-sucuk-cevizli.
- **Etki:** Yüksek. Gıdada sağlık beyanı onaylı beyan listesine bağlı; "organik" sertifika gerektirir. AI cevapları bu cümleleri alıntılarsa yanlış bilgi markaya yapışır.
- **Kanıt:** Açıklama, "Nasıl Hazırlanır", "Nerede Kullanılır", SEO başlık ve meta alanlarında kelime araması.
- **Düzeltme:** İddiayı çıkarıp yerine satıcı bilgisi (menşe, hasat, kurutma, ambalaj) koymak. Hukuki son kontrol için metni avukata göstermek önerilir; bu rapor hukuki görüş değildir.
- **Öncelik:** Yüksek, ilk iş.

### "Laboratuvar" şablonu

- **Sorun:** 150 üründe (pul biber ve Antep fıstığı hariç tutulduktan sonra) "laboratuvar" geçiyor; 160 geçişin çoğu "Nasıl Hazırlanır" alanındaki "Laboratuvar analizleri uygulanır" ya da "laboratuvar analizleri ve kalite kontrol testleri" cümlesi. Aktif lahmacun ürününde ayrıca "geleneksel" kelimesi var.
- **Etki:** Yüksek. Kural ihlali; ayrıca 150 üründe aynı cümle şablon içerik sinyali veriyor.
- **Düzeltme:** Cümleyi silmek ya da gerçekten yapılan işlemi yazmak (ayıklama, eleme, paketleme tarihi). Ürün başına toplu, kontrollü değiştirme betiğiyle yapılabilir.
- **Öncelik:** Yüksek.

### İnce içerik

- **Sorun:** 31 üründe açıklama 25 kelimenin altında. 23 üründe toplam metin 150 kelimenin altında. `fistikli-kurabiye` ve `tatli-isot` ürünlerinde "Nasıl Hazırlanır" ve "Nerede Kullanılır" alanları boş.
- **Kısa açıklamalı ürünler:** dolmalik-biber-tatli-kirmizi, tahin-helva-kakaolu, kars-gobek-kasar-peynir, atom-sus-biber, domates-kurusu, antep-fistik-kiracagi-sari-dokme, antep-fistik-ici-gulic, antep-fistik-ici-kusgozu, fistik-ezmesi-sivi-kahvaltilik, muska-antep-fistikli, ay-cekirdek-siyah-dakota-xl, badem-sekeri, bamya-tohumu, tahin-helvasi-sade, beyaz-peynir-klasik-sirdan-mayali, haspir-safran, karabiber-toz, keciboynuzu-toz, kekik-top-bilye, limon-tuzu, mahlep, karabiber-tane, keciboynuzu-tane, fistik-ezmesi-sargili, sumak-eksisi, ozel-kahvaltilik-zahter, pilavlik-yer-fistigi, antep-fistik-ici-toz, kars-taze-kasar-peynir, bugday, fistikli-kurabiye.
- **Etki:** Yüksek. İnce sayfalar ne Google'da sıralanır ne de AI cevaplarına kaynak olur.
- **Düzeltme:** Kardeş ürünün yapısı ve kelime sayısı ölçülerek (`derinlik-olc.py`) yeni metin. Menşe ve içerik gibi bilinmeyen bilgiler satıcıya sorulmalı.
- **Öncelik:** Yüksek.

### İlk paragraf tanım değil

- **Sorun:** 65 ürünün açıklaması "X nedir" sorusuna doğrudan cevap veren bir cümleyle başlamıyor; 5'i doğrudan liste (`<ul>`) ile başlıyor.
- **Etki:** Orta. AI motorları genellikle ilk paragrafı tanım olarak alıntılıyor.
- **Örnekler:** bulgur ve bakliyat grubunun tamamı (bulgur-cig, mercimek-yesil, nohut-xl, pirinc-baldo-xl), baharat grubu (kimyon-tane, sumak-toz, tarcin-toz, zerdecal-toz), çay grubu (papatya, seylan-cayi-klasik-kacak). Tam liste CSV'de.
- **Düzeltme:** İlk cümleyi tanım ve satıcı bilgisiyle yeniden yazmak.
- **Öncelik:** Orta.

### Yazım

- **Sorun:** 5 üründe uzun tire (— –) var: fistik-ezmesi-sivi-kahvaltilik, uzum-sucuk-fistikli, biberiye, yesil-cay-seylan, tulum-peynir-erzincan.
- **Öncelik:** Düşük.

### Stok

- **Sorun:** 12 aktif ürünün stoğu 0, sayfada "tükendi" görünüyor: sirke-alic-500-cc, irmik, sehriye-kavrulmus-tel, domates-kurusu, dut-beyaz, hurma-medine-mebrum-ozel, antep-peyniri-taze-tuzsuz-inek, limon-tuzu, pilavlik-yer-fistigi, taze-antep-ben-fistik, cennet-hurmasi, kirmizi-erik.
- **Etki:** Orta. Uzun süre tükenen sayfalar sıralama kaybeder; Google Shopping'de görünmez.
- **Düzeltme:** Satış devam edecekse stok girmek; edilmeyecekse taslağa almak (sayfa 404 yerine taslakta kalır, yönlendirme gerekebilir). Karar satıcıda.
- **Öncelik:** Orta.

## Öncelikli eylem planı

1. **Kritik (uyum):** 19 üründe sağlık ve organik iddialarını çıkarmak; 150 üründe "laboratuvar" şablonunu kaldırmak; lahmacunda "geleneksel" kelimesini düzeltmek. Önce 3–4 ürünlük örnek, onaydan sonra toplu.
2. **Yüksek etki:** 178 ürüne SEO başlığı, 28 ürüne meta açıklama yazmak; iki çift aynı meta açıklamayı ayırmak.
3. **Hızlı kazanımlar:** `fistikli-kurabiye` ve `kirmizi-erik` için görsel ve koleksiyon; 18 üründe alt metin; 5 üründe tire temizliği; 12 stoksuz ürün için satıcı kararı.
4. **İçerik derinliği:** 31 kısa açıklamalı üründen başlayarak ilk paragrafı tanım, H3'leri soru biçimine çeviren yeniden yazım.
5. **Uzun vade:** Product şemasına AggregateRating, BreadcrumbList, llms.txt özelleştirme imkânı, kısa meta açıklamaları 150–160 aralığına çekmek, açıklamalara iç bağlantı.

## Bu denetimde yapılmayanlar

- Search Console ve Bing Webmaster verisi (dizinlenme, tıklama, AI Overviews gösterimi) incelenmedi; panel erişimi gerekiyor.
- ChatGPT, Perplexity ve Google AI Overviews'ta marka sorgularıyla görünürlük testi yapılmadı.
- Sayfa hızı (Core Web Vitals) ölçülmedi.
- Canlı sayfa ve JSON-LD kontrolü 4 örnek ürünle yapıldı; tema ortak olduğu için diğer ürünlerde de aynı yapı bekleniyor ama tek tek doğrulanmadı.
