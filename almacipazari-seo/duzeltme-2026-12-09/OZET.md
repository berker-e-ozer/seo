# Sağlık iddiası ve laboratuvar düzeltmesi: tam set (2026-12-10)

Durum: 2026-12-10'da Shopify'a yüklendi ve doğrulandı (sonuç en altta). 4 ürünlük örnek 2026-12-09'da onaylandı (`../saglik-iddia-duzeltme-taslak-2026-12-09.md`).

## Dosyalar

- `../yedek-metin-alanlari-2026-12-09.json`: yedek. 275 aktif ürünün açıklaması, meta açıklaması, Nasıl Üretilir (`custom.production`), Nerede Kullanılır (`custom.usage`) ve görsel alt metinleri.
- `degisiklik.py`: cümle, başlık, alt metin ve meta tablosu.
- `uygula.py`: tabloyu yedeğe uygular ve `sonuc.json` ile `rapor.md` dosyalarını yazar.
- `sonuc.json`: yüklenecek değerler. Yalnız değişen alanlar var.
- `rapor.md`: ürün bazında önce/sonra listesi (163 ürün).
- `tara.py`, `kalan2.py`: tarama ve kalan kontrolü.

## Kapsam

| Alan | Ürün |
|---|---|
| Nasıl Üretilir (laboratuvar ve test maddeleri, iddia) | 154 |
| Nerede Kullanılır | 67 |
| Açıklama | 44 |
| Meta açıklama (150-160 karakter, sipariş çağrısıyla biter) | 60 |
| Görsel alt metni | 34 ürün |
| Toplam | 163 ürün |

## Kurallar

- Laboratuvar cümleleri ve "test" maddeleri silindi. Antep fıstığı ve pul biber ürünleri istisna, onlara dokunulmadı.
- Silinen cümlenin yerine yeni bilgi yazılmadı.
- Sağlık iddiası taşıyan cümleler silindi ya da kullanım bilgisine indirildi. Kapsanan ifadeler:
  - şifa, bağışıklık, sindirim, ödem, stres, rahatlatıcı
  - antioksidan, aktif bileşen, etken madde
  - enerji kaynağı, besleyici, sağlıklı
  - fonksiyonel, bebek maması
- "Bebek Mamalarında" (pirinç unu), "Ödem Destekleyici İçeceklerde" (kiraz sapı, mısır püskülü), "Bitkisel Kürlerde" (deve gözü) ve "Bitkisel Kür ve Karışımlarda" (keçiboynuzu) bölümleri kaldırıldı.
- Beslenme beyanı koşulunu karşılayan ifadeler kaldı:
  - keten tohumu: "Omega-3 ve lif açısından zengin"
  - erik kurusu: "lif açısından zengin"
  - kendir tohumu: protein ve omega
  - yeşil mercimek: "yüksek protein ve lif"
- Kendir tohumu açıklaması keten tohumunu anlatıyordu. Yerine kendi kullanım metninden tek cümle kondu: "Kavrulmuş kendir tohumu (çedene), Anadolu’da geleneksel olarak tüketilen aromatik bir çerezdir."
- Keten tohumu açıklamasından iddialar çıkınca tek cümle kaldı. Bu iki ürüne ileride tam açıklama yazılmalı.

## Son tarama

Düzeltilmiş veride 0 eşleşmeyen satır var. Kalan 14 eşleşme bilinçli olarak bırakıldı:
- Antep fıstığı ürünlerinde laboratuvar ve analiz cümleleri (istisna).
- Beslenme beyanları (yukarıda).
- Yanlış pozitifler: "kemikli et", "lezzeti güçlendiren", "nişasta açısından zengin endosperm", "koruyucu eklemiyoruz".

## Satıcıya sorulacaklar (bu yüklemede değişmedi)

- incir-duble, incir-ozel-xl: "UV ışık altında aflatoksin kontrolünden geçirilir" / "UV ışık altında kalite kontrolünden geçer". Gerçekten yapılıyorsa kalabilir.
- 46 ürün: "herhangi bir koruyucu, kimyasal veya katkı maddesi kullanmıyoruz".
- Sirke, defne, hindistan cevizi, et köfte baharatı: "ilaçsız yetiştiriyoruz" ve "genetik olarak korunmuş meyveler".
- Laboratuvar maddesinin yanında kalan "Nem ve tazelik kontrolleri yapılır" türü maddeler.
- pirinc-unu-yuvarlamalik: "Glüten içermediği için ... glütensiz tariflerde güvenle kullanılabilir". "Glütensiz" beyanı ürün için ayrıca doğrulanmalı.
- deve-gozu Nerede Kullanılır girişi: "açlık otu (sinameki) olarak da bilinen deve gözü". Sinameki ayrı bir bitki; isim karışıklığı olabilir.

## Bu yüklemenin dışında (tema)

- Bütün ürün sayfalarındaki "Şiveydiz: Gaziantep'in Doğal Antibiyotiği" blog kartı.
- "Sizler için her paketi analiz ediyor ve sağlığınız için çalışıyoruz" cümlesi.
- "Analizli Ürün" rozeti.

## Yükleme sırası ("yükle" denince)

1. `sonuc.json` yüklemeden hemen önce yedekle karşılaştırılır. Arada panelden değişen ürün varsa o ürün atlanır.
2. `metafieldsSet` ile production ve usage alanları yazılır, `productUpdate` ile açıklama ve meta açıklama, `fileUpdate` ile alt metinler.
3. Canlı sunucu HTML'i yeniden taranır.

Dayanak: Sağlık Beyanı Yönetmeliği (RG 20.04.2023/32169) md.4(1)(i), md.5(2)(a), md.10(1). Hukuki görüş değildir; son metni avukata göstermeniz önerilir.

## Yükleme sonucu (2026-12-10)

- 163 ürün yazıldı: metafield, açıklama, meta açıklama ve 102 görselin alt metni.
- Geri okuma (`karsilastir.py`, çıktı `karsilastirma.txt`): 275 aktif üründe 1.202 alan karşılaştırıldı. 12 açıklamada yalnız görünmez boşluk karakteri farklı (andız pekmezinde ek olarak sahipsiz bir `</span>` temizlendi). Metin farkı yok.
- Yükleme sırasında bulunan "enerji veren / enerji dolu" ifadeleri de kaldırıldı: muska-antep-fistikli, uzum-sucuk-fistikli, uzum-sucuk-cevizli, fistik-ezmesi-sargili, keciboynuzu-tane, kaju-firinda-kavrulmus-kabuklu-xl-1, tahin-helvasi-sade. Bu düzeltmeler `sonuc.json` içinde var, `degisiklik.py` ve `rapor.md` içinde yok. `uygula.py` yeniden çalıştırılırsa kaybolur.
- Canlı tarama: 274 ürün sayfasının sunucu HTML'i okundu, hata yok. Ürün metinlerinde yalnız Antep fıstığı laboratuvar cümleleri (istisna) kaldı. Diğer eşleşmeler müşteri yorumları, yorum yanıtları ve tema metinleri.
- antep-fistik-agacalti-ben: mağazanın bir yorum yanıtında "şifa olsun" geçiyor. Değiştirilmedi.
