# Ürün adresi düzeltme listesi (2026-11-26)

Bu liste onayın için hazırlandı. Henüz hiçbir adres değişmedi.

Her değişiklikte Shopify eski adresten yeni adrese kalıcı (301) yönlendirme kuracak. Eski bağlantılar, Google kayıtları ve reklam linkleri çalışmaya devam eder.

Yedek: `yedek-urun-handle-2026-11-26.json`

## A. Yanlış ürünü anlatan adresler (öncelikli)

Bu dört üründe adres başka bir ürünün adını taşıyor. Google ve yapay zekâ araçları sayfayı yanlış ürünle eşleştirebilir.

| # | Ürün | Şimdiki adres | Önerilen adres |
|---|---|---|---|
| A1 | Pul Biber Acı Ev Tipi (Cam Baharatlık 100gr) | `/products/mangal-seti-et-baharati-tavuk-baharati-aci-pul-biber-kekik-ve-karabiber-kopya` | `/products/pul-biber-aci-ev-tipi-cam-baharatlik-100gr` |
| A2 | Mangal Seti (Et Baharatı, Tavuk Baharatı, Acı Pul Biber, Kekik ve Karabiber) | `/products/pul-biberle-tanisma-seti-7li-set-kopya` | `/products/mangal-seti` |
| A3 | Pul Biberle Tanışma Seti (7li Set) | `/products/pul-biberle-tanisma-seti-ev-tipi-aci-i̇pek-aci-psikopat-aci-kopya` | `/products/pul-biberle-tanisma-seti-7li` |
| A4 | Toz Biber Acı (Cam Baharatlık 100gr) | `/products/pul-biber-i̇pek-aci-cam-baharatlik-100gr-kopya` | `/products/toz-biber-aci-cam-baharatlik-100gr` |

Neden bu adresler:
- A1 ve A4, kardeş ürünlerin kalıbını izliyor: `pul-biber-tatli-ev-tipi-cam-baharatlik-100gr`, `toz-biber-tatli-cam-baharatlik-100gr`.
- `pul-biber-aci-ev-tipi` ve `toz-biber-aci` adresleri paketli ürünlerde kullanılıyor. Bu yüzden cam ürünlere "cam-baharatlik-100gr" eki gerekiyor.
- A2 ve A3 kısa tutuldu. İçerik listesi adreste olmak zorunda değil; ürün başlığında zaten yazıyor.

## B. Adreste bozuk "İ" harfi (isteğe bağlı)

Bu üç adreste "İ" harfi "i" yerine "i + nokta işareti" olarak kaydedilmiş. Tarayıcıda `i%CC%87` diye görünüyor, paylaşınca adres bozuk duruyor. Sayfa çalışıyor; düzeltme yalnızca adres temizliği.

| # | Ürün | Şimdiki adres | Önerilen adres |
|---|---|---|---|
| B1 | Acı Pul Biber Seti (Ev Tipi Acı, İpek Acı, Psikopat Acı) | `/products/aci-pul-biber-seti-ev-tipi-aci-i̇pek-aci-psikopat-aci` | `/products/aci-pul-biber-seti` |
| B2 | Pul Biber İpek Acı (Cam Baharatlık 100gr) | `/products/pul-biber-i̇pek-aci-cam-baharatlik-100gr` | `/products/pul-biber-ipek-aci-cam-baharatlik-100gr` |
| B3 | Antep Fıstık İçi Toz | `/products/antep-fistik-i̇ci-cekilmis` | `/products/antep-fistik-ici-toz` |

## Kontrol etmen gerekenler

1. Önerilen adresler sana uygun mu? Değiştirmek istediğin varsa yaz.
2. B grubunu da yapalım mı, yoksa yalnızca A grubu mu?
3. Bu adresleri bir reklamda, Instagram biyografisinde, QR kodda veya basılı malzemede kullandınız mı? Kullandıysanız yönlendirme onları da karşılar, yine de bilmen iyi olur.

## Onaydan sonra yapılacaklar

1. Her ürün için `productUpdate` ile yeni adres yazılacak ve "eski adresten yönlendir" seçeneği açılacak.
2. Eski adreslerin yeni adrese 301 ile gittiği canlı sitede tek tek kontrol edilecek.
3. Koleksiyon metinlerinde ve blog yazılarında eski adrese verilmiş bağlantı varsa yenisiyle değiştirilecek.
4. Search Console'da yeni adresler için dizin isteği gönderilecek (bunu sen yapacaksın).

## Sonuç (2026-11-26)

Kullanıcı A ve B gruplarının tamamını onayladı. Yedi adres `productUpdate` ile `redirectNewHandle: true` seçeneğiyle değiştirildi.
- Shopify'da yedi yönlendirme kaydı oluştu.
- Canlı sitede her eski adres yeni adrese gidiyor. Yeni sayfalar 200 dönüyor ve doğru H1'i gösteriyor.
- Antep Fıstıkları koleksiyon metnindeki eski "toz iç fıstık" bağlantısı yeni adrese çevrildi. Metnin önceki hali `yedek-koleksiyon-antep-fistiklari-link-2026-11-26.json` dosyasında.
- Diğer koleksiyonlarda, sayfalarda, blog yazılarında ve menülerde eski adrese verilmiş bağlantı yok.
- Search Console'da 4 yeni A adresi için dizin isteği gönderildi (2026-11-26). Her biri "Dizine eklenmesi istendi" onayı aldı. B grubu için istek gönderilmedi.
