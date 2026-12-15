# Almacı Pazarı: SSS + schema yayın rehberi

## Dosyalar

| Dosya | Ne işe yarıyor |
|---|---|
| `sss-ozel-liquid.html` | SSS sayfasının görünen içeriği (H1, H2, H3) + `FAQPage` JSON-LD. Tek parça yapıştırılır. |
| `organization-schema.html` | Tema genelinde kullanılacak `Organization` + `WebSite` JSON-LD. |
| `build.py` | Metinleri düzenleyip `python build.py` ile iki dosyayı yeniden üretir. Görünen metin ve schema aynı listeden çıktığı için hep uyumlu kalır. |

## 1. Önce karar vermeniz gereken çelişkiler

Bunlar şu an sitenin kendi sayfalarında birbirini tutmuyor. Taslakta bir varsayılan seçtim; yanlışsa `build.py` içinde düzeltip yeniden üretin.

| # | Çelişki | Sitedeki durum | Taslakta seçtiğim |
|---|---|---|---|
| 1 | **Teslimat süresi** | SSS sayfası: 1-3 iş günü. Kargo ve Teslimat sayfası: 3-5 iş günü | **3-5 iş günü** (fazla söz vermemek için). Doğrusu 1-3 ise değiştirin |
| 2 | **"Nerede üretiliyor?"** | SSS'de iki soru var: biri "Gaziantep ve çevresi", diğeri "hem yerel hem küresel" | Sadece **Gaziantep ve çevresi** cevabını aldım. Diğeri siteden silinmeli |
| 3 | **Adres** | İletişim sayfası: *Budak Mahallesi*. Google Haritalar: *Değirmiçem Mh.* | İletişim sayfasındaki adres. Hangisi doğruysa her yerde aynı olmalı |
| 4 | **Çalışma saati** | Site: 09:00-20:00. Google: 19:30'da kapanıyor | Site (09:00-20:00) |
| 5 | **Telefon numaraları** | Site: WhatsApp 0532 650 80 90, Tel 0342 321 12 13. Google'daki "Almacı Pazarı" kaydı: (numara gizlendi) | İlk ikisi. Üçüncü numara büyük ihtimalle çarşıdaki başka bir işletme |
| 6 | **İade sayfasındaki yasal dayanak** | "TTK gereğince ... cayma hakkı yok" | Yasal atıf yazmadım, sadece "yasal cayma hakkı bulunmuyor" dedim. Gıda için istisna büyük ihtimalle Mesafeli Sözleşmeler Yönetmeliği'ndedir, Türk Ticaret Kanunu'nda değil. Bir avukat veya mali müşavire doğrulatın |
| 7 | **"Ertesi gün teslim"** | Sadece SSS sayfasında geçiyor, Kargo sayfasında yok | Kullandım. Gerçekten sunuyorsanız kalsın, değilse silin |
| 8 | **Çarşı ilişkisi** | Hakkımızda: "Gaziantep'in en eski çarşısında küçük bir dükkân". Çarşının adı yazılmamış | Çarşıyı adıyla bağlamadım, sadece "karıştırılmasın" dedim. Bağlantı doğruysa Hakkımızda'ya açıkça yazın |
| 9 | **`foundingDate: 1929`** | Marka 1929'dan, ama yasal şirket (Almacılar Gıda Ltd. Şti.) daha sonra kurulmuş olabilir | 1929 yazdım. Yasal kuruluş tarihini kullanmak istiyorsanız değiştirin |

## 2. SSS sayfasını yayınlama (Shopify)

Mevcut SSS sayfası temanın bölüm blokları ile kurulmuş; başlıklar gerçek `<h1>/<h2>` değil.

1. **Online Mağaza → Temalar → Özelleştir**, açılır menüden **Sayfalar → Sıkça sorulan sorular** şablonunu seçin.
2. Mevcut metin bloklarını silin (veya gizleyin).
3. **Bölüm ekle → Özel Liquid** (Custom Liquid) ekleyin, `sss-ozel-liquid.html` dosyasının **tamamını** yapıştırın, kaydedin.
4. Sayfa başlığı temada görünüyorsa iki "Sıkça Sorulan Sorular" başlığı çıkabilir. O zaman sayfanın kendi başlığını gizleyin ya da dosyadaki `<h1>` satırını silin. Sayfada **tek** H1 olmalı.
5. Özel Liquid bloğu yoksa temanızın kod düzenleyicisinde `templates/page.sikca-sorulan-sorular.json` bölümüne aynı içeriği bir Liquid bölümü olarak ekleyin.

## 3. Organization schema'sını yayınlama

Temada zaten çok kısa bir `Organization` bloğu var (sadece ad, logo, URL). İkisi birlikte kalırsa çakışır.

1. **Online Mağaza → Temalar → ⋯ → Kodu düzenle**.
2. Arama kutusuna `application/ld+json` yazın. İçinde `"@type": "Organization"` ve `"name": "Almacı Pazarı"` geçen bloğu bulun (büyük ihtimalle `layout/theme.liquid` veya bir `snippets/` dosyası).
3. O bloğu silip yerine `organization-schema.html` içeriğini koyun.
4. Önce temanın kopyasını alın (Temalar → ⋯ → Çoğalt).

## 4. Doğrulama

1. [Rich Results Test](https://search.google.com/test/rich-results) ile hem SSS sayfasını hem ana sayfayı test edin (JS ile eklenen işaretlemeyi de görür).
2. [Schema Markup Validator](https://validator.schema.org/) ile `Organization` ve `WebSite` hatasız çıkmalı.
3. Sayfayı **Google Search Console → URL Denetleme** ile yeniden indekslemeye gönderin.

> **Beklenti:** Google, 2023'ten beri SSS zengin sonuçlarını büyük ölçüde devlet ve sağlık sitelerine ayırıyor, yani bu sayfa arama sonucunda açılır soru kutusu göstermeyebilir. `FAQPage` yine de motorların sayfayı anlamasına yardımcı olur, ama etkisini ölçmeden söz vermeyin. Asıl kazanç, çelişkili cevapların kalkması ve markanın tek tutarlı kimlikle anlatılması.

## 5. SSS'ye eklemeniz gereken ama benim bilmediğim bilgiler

Aşağıdaki sorular yapay zeka cevaplarında çıkıyor, ama doğru cevabı sadece siz biliyorsunuz. Yazın, ben `build.py`'ye ekleyeyim:

- İade kabulünde süre (kaç gün içinde bildirim?), ürünü geri göndermek gerekiyor mu, kargo ücretini kim karşılıyor, para ne zaman iade ediliyor? **Şikayetvar'daki şikayetin kökü bu süreç belirsizliği.**
- Ödeme yöntemleri: kredi kartı, havale/EFT, 3D Secure?
- Ürünler nasıl saklanır (fıstık, baharat, salça)? Raf ömrü ne kadar?
- Taze fıstık sezonu: hangi aylarda, hasat yılı nasıl belirtiliyor?
- Yurt dışına gönderim var mı?
- Toplu ve kurumsal sipariş kabul ediyor musunuz?
- Fıstıkta hangi çeşitler var (boz, kırmızı, iç, kavrulmuş) ve ne zaman hangisi tercih edilmeli?
- Analizler hangi laboratuvarda, hangi partiler için yapılıyor, ne sıklıkla güncelleniyor?
