# Yedek: tema şablonlarında değişecek kısımlar (2026-12-01, değişiklikten önce)

Tema: "Horizon çalışma kopyası 2026-11-26" (`gid://shopify/OnlineStoreTheme/187711783212`, MAIN). Geri almak için aşağıdaki değerler aynı yerlerine yazılır. Silinen akordeon blokları kendi `block_order` listesindeki ikinci sıraya geri eklenir.

## templates/product.json

- Satır 158, blok `custom_liquid_6fyNzV` (custom_liquid içinde ilk ikon metni):
  `<p class=\"almaci-product-icons__text\">Doğal</p>`
- Satır 1148 (katkı sorusu cevabı):
  `<p>Almacı Pazarı’nda satışa sunulan ürünler mümkün olduğunca katkısız ve geleneksel yöntemlerle üretilmiş ürünlerden oluşur. Ürün içerikleri ve üretim bilgileri ürün sayfalarında açık şekilde belirtilir.</p>`
- Satır 1228 ("Ürünler nerede üretiliyor?"):
  `<p>Almacı Pazarı’nda yer alan ürünlerin önemli bir kısmı Gaziantep ve çevresinde üretilmektedir. Bölgenin geleneksel lezzetlerini doğrudan üreticilerden temin ederek müşterilerimize ulaştırıyoruz.</p>`
- Satır 1269 ("Ürünleriniz analiz ediliyor mu?"):
  `<p>Ürünlerimiz kalite kontrol süreçlerinden geçirilir ve gerekli durumlarda laboratuvar analizleri yapılır. Ürün güvenliği ve kalite standartları önceliğimizdir.</p>`
- Silinen blok `accordion_row_XJTr4G` (block_order'da 2. sıra, `accordion_row_zdnHqL`'den sonra): `_accordion-row`, heading "Ürünleriniz doğal mı?", open_by_default false, icon none, width 20; içinde `text_w8RW4G` (type text, type_preset rte, width 100%, max_width normal, alignment left, font var(--font-body--family), font_size 1rem, color var(--color-foreground), diğer ayarlar varsayılan) metni:
  `<p>Ürünlerimiz doğal üretim süreçlerinden geçen, geleneksel yöntemlerle hazırlanan ürünlerden seçilmektedir. Ürünlerin büyük bölümü Gaziantep ve çevresindeki üreticilerden temin edilmektedir.</p>`

## templates/index.json

- Satır 2379, 2459, 2500: product.json 1148, 1228, 1269 ile aynı metinler.
- Silinen blok `accordion_row_xWWCka` (2. sıra, `accordion_row_MxzJ6q`'dan sonra), içindeki metin bloğu `text_hMh8M9`; metin ve ayarlar product.json'daki silinen blokla aynı.

## templates/collection.json

- Satır 823, 903, 944: aynı metinler.
- Silinen blok `accordion_row_ULPbVX` (2. sıra, `accordion_row_T3mfKb`'den sonra), içindeki metin bloğu `text_4aBNqY`; aynı metin ve ayarlar.

## templates/page.sikca-sorulan-sorular.json

- Satır 189: `<p>Almacı Pazarı'nda satışa sunulan ürünler mümkün olduğunca katkısız ve geleneksel yöntemlerle üretilmiş ürünlerden oluşur. Ürün içerikleri ve üretim bilgileri ürün sayfalarında açık şekilde belirtilir.</p>`
- Satır 230: `<p>Almacı Pazarı'nda yer alan ürünlerin önemli bir kısmı Gaziantep ve çevresinde üretilmektedir. Bölgenin geleneksel lezzetlerini doğrudan üreticilerden temin ederek müşterilerimize ulaştırıyoruz.</p>`
- Satır 875 (FAQPage JSON-LD): aynı iki cevap metni, düz yazı olarak. Yerel kopya: `sss-ozel-liquid.html`.
- Satır 271 (analiz cevabı, Analizlerimiz bağlantılı): DEĞİŞMİYOR.

## Koleksiyon

- `gid://shopify/Collection/474998571308` (`sarkuteri`) eski adı: "Doğal Şarküteri Lezzetleri".

## Ürün etiketleri (custom.healthy_label), değişmeden önce

- kars-eski-kasar-peynir: "En Az 6 Ay Olgunlaştırılmış"
- tulum-peynir-erzincan: "4-6 Ay Olgunlaştırılmış"
- keci-antep-peyniri-taze-cok-az-tuzlu-vakumlu: "Keçi ve Koyun Sütlü"
- peynirli-borek-sekerli, peynirli-borek-sebzeli: boş
- dil-peyniri, eski-kasar-peyniri-2-yillik (taslak): "Doğal"
