# Besin tablosu, TürKomp örneği, 4 ürün (2026-12-08)

Durum: öneri. Shopify'a yazılmadı. Betik `besin-turkomp-ornek-2026-12-08.py`, yükleme değerleri `besin-turkomp-ornek-gonder-2026-12-08.json`.

Kaynak: TürKomp Ulusal Gıda Kompozisyon Veri Tabanı (turkomp.tarimorman.gov.tr), 100 g yenilebilir kısım, "Ort." sütunu. Değerler 2026-12-08'de sayfalardan okundu.

## Biçim kararları

- Alan: sayfada görünen `custom.nutritional_info`. Biçim aynı kalır (kalın etiket, virgül, değer).
- % günlük değer satırları kalkar. Eski tablolar ABD'nin 2000 kcal GD'sini kullanıyordu ve kaynağı belli değildi.
- TürKomp'ta olmayan satır yazılmaz (doymuş yağ, trans yağ, kolesterol, D vitamini gibi). Satır sayısı eskisinden az.
- Ondalık ayırıcı virgül (Türkçe yazım, TürKomp ile aynı). Mağazadaki diğer tablolar nokta kullanıyor; set geneline geçince hepsi virgül olur.
- Alt not (italik): "Değerler 100 g içindir ve TürKomp (Ulusal Gıda Kompozisyon Veri Tabanı) ortalamalarından alınmıştır; ürünün kendi analizi değildir. Karbonhidrata lif dahil değildir. TürKomp kaydı: <ad, kod>."
- "Antioksidan kapasitesi" ve "Aktif Bileşen" satırları yeni tabloda yok.
- Gizli ikinci tablo `custom.nutritions` (sayfada görünmüyor, değerleri çelişkili): silinmesi önerilir.

## Çörek otu (`corekotu`), TürKomp 12.02.0003 "Çörek otu"

| Satır | Eski | Yeni |
|---|---|---|
| Enerji | 345 kcal | 387 kcal / 1617 kJ |
| Yağ | 22 g | 20,2 g |
| Karbonhidrat | 44 g (lif dahil) | 10,2 g (lif hariç) |
| Lif | 10,5 g | 37,1 g |
| Protein | 16,5 g | 22,5 g |
| Mineraller, vitaminler | 8 satır | yok (TürKomp kaydında mineral yok) |

Eşleşme: doğrudan.

## Çiğ köftelik bulgur (`bulgur-cig`), TürKomp 12.02.0058 "Bulgur, pilavlık, Gaziantep"

Enerji 357 kcal / 1495 kJ; Yağ 4,0 g; Karbonhidrat 65,0 g; Lif 6,8 g; Protein 12,1 g; Tuz 0,01 g; Potasyum 273 mg; Fosfor 182 mg; Magnezyum 59 mg; Kalsiyum 19 mg; Demir 1,0 mg; Çinko 1,1 mg; B1 vitamini (tiamin) 0,25 mg; B3 vitamini (niasin) 6,2 mg.

Eşleşme: yakın, çıkarım. TürKomp'ta köftelik bulgur kaydı yok. Pilavlık ile köftelik aynı buğdaydan, tane boyu farklı. Gaziantep kaydı seçildi; Karaman kaydı (12.02.0077) protein 8,8 g, yağ 2,1 g ile belirgin farklı. Alt not "Bulgur, pilavlık, Gaziantep" diye yazdığı için okuyan kaydın farklı olduğunu görür.

## Besni sarı üzüm (`uzum-besni-sari`): karar gerekli

TürKomp'ta Besni ya da sarı çekirdekli kuru üzüm kaydı yok. İki aday:

| | A: 09.02.0044 "Üzüm, siyah, çekirdekli, kuru" | B: 09.02.0045 "Üzüm, yuvarlak, çekirdeksiz, Sultaniye, kuru" |
|---|---|---|
| Benzerlik | çekirdekli (Besni de çekirdekli), renk farklı | sarı renk, ama çekirdeksiz ve ürün metniyle çelişir |
| Enerji | 312 kcal | 305 kcal |
| Karbonhidrat | 71,5 g | 70,8 g |
| Şekerler (glukoz, fruktoz) | 32,6 g | 45,0 g |
| Lif | 7,2 g | 5,1 g |
| Protein | 2,4 g | 2,4 g |
| Potasyum | 969 mg | 1043 mg |
| Demir | 5,1 mg | 2,7 mg |

Öneri: A (çekirdekli). Ya da tablo boş bırakılır. Eski alt metin zaten yanlış olarak "çekirdeksiz Sultaniye" diyordu; B seçilirse aynı karışıklık sayfaya geri gelir.

## Sinameki (`sinameki`)

TürKomp ve USDA'da kayıt yok. Öneri: `nutritional_info` silinir, sayfada besin bölümü görünmez. Eski tablo (20 kcal, Aktif Bileşen: Sennosid A-B, Antioksidan kapasitesi) kaynaksız.

## Set geneli (onaydan sonra)

- `nutritional_info` olan aktif ürünler TürKomp kayıtlarıyla eşlenecek. Doğrudan eşleşme, yakın eşleşme (çıkarım) ve kayıt yok diye üç listeye ayrılacak. Kayıt olmayanlarda tablo silinir.
- Yüklemeden önce mevcut değerlerin tarihli yedeği alınır.
