# 4 ürün yükleme kaydı (2026-12-08)

Kullanıcı "Yükle" dedi. `productUpdate` ile SEO başlığı, meta açıklama, açıklama ve `custom.production` / `custom.usage` metafield'ları yazıldı. Dört üründe de userErrors boş.

| Ürün | ID | SEO başlığı |
|---|---|---|
| corekotu | 9327278850348 | Çörek Otu Fiyatı, 250 g ve 1 kg Çörekotu |
| uzum-besni-sari | 9327278096684 | Sarı Besni Üzümü Fiyatı, Peygamber Üzümü |
| bulgur-cig | 9321742795052 | Çiğ Köftelik Bulgur Fiyatı, Simit Bulgur |
| sinameki | 9327281832236 | Sinameki Çayı Fiyatı, Kurutulmuş Yaprak |

Yedek (yükleme öncesi seo, descriptionHtml, production, usage): `yedek-ornek-4-urun-yukleme-oncesi-2026-12-08.json`. 6 Aralık denetim dökümünden üretildi; canlı değerlerle karşılaştırıldı, aynı.

Canlı doğrulama (sunucu HTML'i, JS çalıştırmadan fetch): dört sayfada title, meta açıklama, ilk paragraf ve soru biçimli H3'ler görünüyor; tek H1; Product JSON-LD var.

Yükleme kapsamı dışında kalan, sayfada hâlâ duran riskli ifadeler:
- Görsel alt metinleri: çörekotu "bağışıklık destekleyici"; sinameki "bağırsakları çalıştıran ve kabızlığa iyi gelen"; Besni "çekirdeksiz ... Sultaniye üzümü" (yanlış: Besni çekirdekli).
- `custom.nutritional_info`: Besni ve sinamekide "Antioksidan kapasitesi"; sinamekide "Aktif Bileşen, Sennosid A-B".
- Besin değeri iki metafield'da birbirini tutmuyor (ör. çörekotu demir 66.36 / 9.7, kalsiyum 931 / 265 mg; sinameki lif 80-90 g / 3.2 g).
- Bulgur ve sinameki sayfasında başka ürünü gösteren ortak bölümde "Bağışıklık güçlendiren ... Şiveydiz" cümlesi (tema bölümü).
