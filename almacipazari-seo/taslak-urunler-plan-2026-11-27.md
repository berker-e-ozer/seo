# Taslak ürünleri yayına hazırlama planı (2026-11-27)

**Amaç:** 80 görselli taslağı, sonradan sadece fiyat ve stok girilip açılabilecek hâle getirmek. Hiçbir ürün bu çalışmada aktif edilmez.

**Yöntem:** Shopify Admin GraphQL (productUpdate, productOptionsCreate / productVariantsBulkCreate, metafieldsSet, collectionUpdate). Metinler önce `almacipazari-seo/` altında taslak dosyaya yazılır, sen onaylarsın, sonra uygulanır.

**Yedek:** `yedek-taslaklar-2026-11-27.json` (82 taslağın bugünkü hâli: ad, varyant, fiyat, stok, açıklama, kategori, koleksiyon). Alındı.

## Kontrol sonuçları
- `koy-leblebisi-1` silinmiş, taslaklarda yok. Taslak sayısı 82; 80'inin görseli var.
- Görselsiz 2 taslak bu planın dışında: `cig-yer-fistigi`, `pul-biber-paketi` (400 TL, 242 stok).
- `aci-biber-salcasi` (deneme ürünü) taslak kalır, içeriğine dokunulmaz; yalnızca fiyatı 0 yapılır.

## Bu turda dokunulmayacaklar (aktif kopyası olanlar, kararı sonra sen vereceksin)
Yalnızca fiyat 0 / stok 0 yapılır, başka değişiklik yok:
A1 Kabak Çekirdek Özel, A5 Soğanlı Lahmacun Narlı, A11 Erik Kurusu Siyah Çekirdekli, B3 Ay Çekirdeği, B7 Biber Salçası, B8 Buğday, B15 En Eski Kaşar, B21 Hurma, B22 Hurma 4, B24 Kabak Çekirdeği, B26 Kabak Çekirdeği Tuzlu, B29 Kabuksuz Badem, B31 Karışık Çerez, B32 Kavrulmuş Çekirdek, B61 Yer Fıstığı İçi, B63 Yeşil Zeytin, B64 Üzüm Çekirdeksiz XXXL.

Kalan **62 ürün** tam düzenlenir.

## Genel kurallar
- Durum: tüm ürünler **taslak** kalır.
- Fiyat 0 TL, stok 0, stok takibi açık (Almacı lokasyonu).
- Satıcı: `Almacı | Tarihi Gaziantep Bakkalı`.
- Ad: Türkçe karakterli, sitedeki adlandırmaya uygun (ör. "Kabuk Tarcin" → "Tarçın Kabuk"). Adres (handle) Türkçe karaktersiz kalır; `-2`, `-4`, `-1` gibi ekler temizlenir. 2024 taslaklarında adres değişirse 301 yönlendirme eklenir.
- Metin kuralları: satış dili yok, sağlık/besin iddiası yok, doğrulanmamış üretim iddiası yok, köken zorunlu değil. Laboratuvar analizi yalnızca pul biber ve Antep fıstığında yazılır.
- Yayına girecek her metin humanizer kontrolünden geçer.

## Gramaj şablonları (sitedeki benzer ürünlerden)
Seçenek adı "Miktar", değerler sitedeki yazımla aynı.

| Grup | Değerler | Örnek aktif ürün | Uygulanacak taslaklar |
|---|---|---|---|
| Baharat, ot, tohum | 1 Kg / 500 Gr / 250 Gr | kimyon, susam, keten tohumu | Altın Otu, Beyaz/Yeşil/Kırmızı Karabiber, Çemen Otu, Chia, Çörek Otu, Isırgan Tohumu, Mahlep Tane, Sarımsak Tozu, Soğan Tozu, Üzüm Çekirdeği |
| Pahalı ya da hafif baharat ve çay | 1 Kg / 500 Gr / 250 Gr / 100 Gr | karanfil, papatya, ıhlamur | Tarçın Kabuk, Kakule, Hibiskus, Lavanta, Mor Reyhan, Mor Reyhan Çayı, Kuşburnu |
| Kuruyemiş | 1 Kg / 500 Gr / 250 Gr | kaju, fındık içi | Fıstık İçi Kırmızı, Fındık İçi Pikola, File Badem, Makademya (2), Pikan Cevizi, Menengiç, Kabak Çekirdeği İçi, Kırık Leblebi, Kabak Çekirdeği Çiğ, Kabak Çekirdek Süper Seçme |
| Kuru meyve | 1 Kg / 500 Gr | kayısı, incir | İncir Naturel, Kayısı Sarı Klasik, Çir Kayısı, Üzüm Salkım |
| Bakliyat, tahıl | 1 Kg | bulgur, pirinç | Buğday Hediklik, Bulgur Pilavlık Kepekli, Bakla, Basmati Pirinç, Kinoa |
| Şehriye, makarna | 1 Kg / 500 Gr | şehriye tel | Şehriyeli Bulgur |
| Salça | "Gıdaya Uygun Plastik Kutu": 1 Kg / 500 Gr | biber salça | Sivri Biber Salçası |
| Tuz, toz ürün | 1 Kg / 500 Gr / 250 Gr | — | Himalaya Tuzu İri, Himalaya Tuzu Toz, Süt Tozu |
| Şekerleme, helva | 1 Kg / 500 Gr | muska, fitil lokum | Leblebi Şekeri, Kızamık Şekeri, Yaprak Helva, Leblebili Yaprak Helva |
| Peynir | 1 Kg / 500 Gr | eski kaşar | Dil Peyniri |
| Turşu | Plastik Pet (4.5 L) / (1.5 L) | sarımsak turşusu | Havuçlu Turşu |
| Hazır yemek | Paket (20 Adet) | börek | Lorlu Börek |
| Tek seçenek | mevcut hâli | — | Fıstık Kıracağı (1 Adet), Öcce Mücver (25 Adet), Türk Çayı Mayıs (500 gr) |
| **Sana soracaklarım** | ? | sitede benzeri yok | Süzme Çiçek Balı, Menengiç Kahvesi, Menengiç Kahvesi Sıvı, Fıstıklı Pide, Ekşili Köfteli Çorba, Mini Biber, Yaprak |

## Görevler

### Görev 1: Fiyat 0, stok 0 (80 ürün)
- [ ] Tüm varyantlarda fiyat 0, karşılaştırma fiyatı boş.
- [ ] Stok takibi açık, Almacı lokasyonunda adet 0.
- [ ] Doğrulama: GraphQL'den 80 ürünün tüm varyantlarını oku; fiyat 0.00 ve adet 0 olmayan varyant kalmamalı.

### Görev 2: Ad, adres, satıcı, kategori, gramaj (62 ürün)
- [ ] Türkçe ad ve temiz adres listesini dosyaya yaz, onayına sun.
- [ ] Onaydan sonra adı, adresi, satıcıyı ve Shopify kategorisini (benzer aktif ürünle aynı) uygula.
- [ ] Yukarıdaki tabloya göre "Miktar" seçeneğini ve varyantları oluştur (fiyat 0, stok 0).
- [ ] Doğrulama: her ürünün seçenek değerleri şablonla aynı, satıcı doğru, kategori dolu.

### Görev 3: Meta alanlar (62 ürün)
- [ ] Benzer aktif üründen kopyala: diyet tercihleri, alerjen, ürün biçimi, kategori meta alanları, rozet görselleri. Organik işareti eklenmez.
- [ ] Besin değerleri genel kaynaklardan; karışım ürünlerde boş.
- [ ] Doğrulama: her ürünün meta alan anahtar listesi kardeş ürününkiyle aynı.

### Görev 4: Metinler (62 ürün, gruplar hâlinde)
Her grup: taslak dosya → senin onayın → uygulama.
- [ ] Açıklama: ilk cümle ürünün ne olduğu, sonra kullanım, paket, ilgili ürün ve koleksiyon bağlantısı.
- [ ] "Nasıl Hazırlanır" ve "Nerede Kullanılır" bölümleri (custom.production, custom.usage).
- [ ] SEO başlığı (en fazla 45 karakter) ve Google açıklaması (110–160 karakter).
- [ ] Görsel alt metni.
- [ ] 2024 taslaklarındaki sağlık ve besin iddiaları çıkarılır (Kabak Çekirdeği "prostat", Kayısı "C vitamini", Dil Peyniri "sindirimi kolaylaştıran").
- [ ] Taze ürünlere cayma hakkı notu (Lorlu Börek, Fıstıklı Pide, Ekşili Köfteli Çorba, Öcce Mücver; peynir için `iade-urun-siniflandirma-2026-11-24.md`'ye bakılır).
- Grup sırası: 1) baharat ve ot (21), 2) kuruyemiş (11), 3) kuru meyve ve bakliyat (10), 4) şekerleme, helva, tuz, salça, turşu (10), 5) hazır yemek, peynir, kahve, bal, diğer (10).
- Skill'ler: copywriting, ai-seo, seo-audit, humanizer.

### Görev 5: Koleksiyonlar (62 ürün)
- [ ] Her ürünü benzer aktif ürünün koleksiyon çiftine ekle (ör. `baharatlar` + `baharat`, `kuruyemisler` + `cerez`).
- [ ] `peynir-zeytin` ve `peynir-zeytin-kopya` ("_SİL" ile işaretli) koleksiyonlarına ekleme yapılmaz.
- [ ] Skill: site-architecture.

### Görev 6: Son kontrol
- [ ] 80 ürünü GraphQL'den oku ve kontrol listesiyle karşılaştır: durum taslak, fiyat 0, stok 0, ad, satıcı, kategori, gramaj, açıklama, SEO, alt metin, meta alan, koleksiyon.
- [ ] Sonucu `taslak-urunler-durum-<tarih>.md` dosyasına yaz. Her ürün için "fiyat ve stok gelince açılabilir" ya da eksik maddesi yazılır.
- [ ] Skill: verification-before-completion.

## Açık sorular
1. Görselsiz 2 taslak (`cig-yer-fistigi`, `pul-biber-paketi`) da fiyat 0 / stok 0 yapılsın mı?
2. Sitede benzeri olmayan 7 ürünün gramajı: Süzme Çiçek Balı, Menengiç Kahvesi, Menengiç Kahvesi Sıvı, Fıstıklı Pide, Ekşili Köfteli Çorba, Mini Biber, Yaprak.
3. "Yaprak" hangi ürün (asma yaprağı mı)? "Kabuk Tarçın" ile "Kabuk Tarçın 2" aynı ürün mü?
4. Metinleri her grup için ayrı ayrı mı onaylamak istersin, yoksa tek seferde mi?
