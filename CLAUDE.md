# Çalışma kuralları (AI-SEO / almacipazari)

## Skill kullanımı
- Bir işe uyan skill varsa kullanıcıya sormadan çağır. Uygunluk ihtimali düşük olsa bile önce skill'i yükle, uymuyorsa bırak.
- Her işin başında hangi skill'lerin uyduğunu kontrol et. Kullandığın skill'i cevapta tek satırla belirt.
- Skill'in önerdiği adımların ve kuralların hepsine uy (ör. seo-audit: başlıktan önce arama sonuçlarına bak, meta açıklama 150-160 karakter ve harekete geçiren cümle içerir). Bir öneriyi uygulayamıyorsan nedenini cevapta yaz.
- Bu dosyadaki bir kural bir skill önerisiyle çelişirse kullanıcıya sor; kendin seçme.
- Bu projede sık uyan skill'ler:
  - `ai-seo`: AI cevaplarında (ChatGPT, Perplexity, AI Overviews) görünürlük, ölçüm, içerik formatı.
  - `seo-audit`: teknik ve sayfa içi SEO, dizinleme, Search Console, yerel SEO (Google Business Profile).
  - `schema`: JSON-LD (FAQPage, Organization, Product, aggregateRating).
  - `site-architecture`: sayfa yapısı, koleksiyonlar, iç bağlantı.
  - `copywriting` / `copy-editing`: sayfa, SSS ve politika metinleri.
  - `humanizer`: yayına girecek her Türkçe metnin son kontrolü.
  - `mattpocock-skills:research`: mevzuat ve dış kaynak araştırması.
  - `mattpocock-skills:grilling`: kullanıcı kararı gereken konuları tek tek netleştirme.
  - `agent-browser:agent-browser` / `anthropic-skills:built-in-browser`: Shopify paneli, Search Console, Bing ve canlı site kontrolü.
  - `analytics`: ölçüm kaydı ve sonuçların yorumu.
  - `superpowers:verification-before-completion`: "tamam" demeden önce canlı sitede doğrulama.

## Mağaza işleri
- Shopify verisini hafızadan değil araçtan al (Shopify MCP / GraphQL).
- Canlı siteyi değiştirmeden önce yedek al. Yedek dosyası `almacipazari-seo/` altında tarihli tutulur.
- Politika, SSS ve İade sayfası aynı kuralı anlatır. Biri değişirse üçü birlikte değişir.
- Hukuki metinlerde kaynak madde numarası yaz. Hukuki tavsiye verme; son metni avukata göstermesini öner.

## Ürün metni yazma (açıklama, "Nasıl Hazırlanır", "Nerede Kullanılır")
Yazmaya başlamadan önce:
- `ai-seo`, `seo-audit` ve `humanizer` skill'lerini yükle. İş bitince değil, baştan.
- Aktif kardeş ürünün metnini aç; yapısını ve kelime sayısını ölç (`derinlik-olc.py`).
- Metnin canlı sayfada sunucu HTML'inde göründüğünü bir kez doğrula (ham HTML, JS çalışmadan).
- Ürünle ilgili güncel mevzuatı kontrol et (Türk Gıda Kodeksi tebliği). Eski tebliğe güvenme; Resmî Gazete'de yenisi çıkmış olabilir.

Yazarken:
- İlk paragraf soruya doğrudan cevap verir. Satıcının bildiği özgün bilgi (menşe, yöntem, süre, ambalaj) bu paragrafta olur.
- Alt başlıklar (H3) insanların aradığı soru biçimindedir: "Chia tohumu kaç saat bekletilir?" gibi.
- Her bilgi ya satıcı verisidir ya da kaynaklıdır. Kaynak listesi sayfada görünmez, ayrı dosyada tutulur. Kaynağı olmayan bilgi yazılmaz.
- Satıcıya özgü ama bilinmeyen bilgiyi (menşe, içerik, tesis) uydurma; kullanıcıya sor.
- Kapanışta girişi tekrar eden cümle, şablon metin, tire (— –) ve gereksiz kalın yazı yok.
- Yasak: organik, laboratuvar (pul biber ve Antep fıstığı hariç), sağlık/şifa iddiası. Harekete geçiren cümle (sipariş, satın alma çağrısı) serbesttir.
- Peynirde "köy", "doğal", "geleneksel", "çiftlik" nitelemesi yok (Peynir Tebliği 2026/24, md.17(1)(e)).

Yüklemeden önce:
- Önce 3–4 ürünlük örnek göster, kullanıcı onaylarsa kalanına geç.
- Ürünler arası benzerliği ölç; aynı şablondan çıkan metni ayrıştır.
- Bir üründe sorun bulunca aynı sorunu bütün ürün setinde ara, sonra cevap ver.
- Kullanıcı açıkça "yükle" demeden Shopify'a yazma. Ürünü aktif yapma.

## Dil
- Kullanıcıyla Türkçe konuş.
