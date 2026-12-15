# Besin tablosu, TürKomp ile tüm set taslağı (2026-12-08)

Durum: öneri. Shopify'a yazılmadı. Kullanıcı 4 ürünlük örneği ve Besni için "Üzüm, siyah, çekirdekli, kuru" kaydını onayladı.

Dosyalar:
- Eşleşme: `besin-turkomp-eslesme-2026-12-08.py` (ürün, tür, TürKomp no, gerekçe)
- Üretim: `besin-turkomp-build-2026-12-08.py`
- TürKomp verisi (önbellek, kaynak URL'li): `turkomp-veri-2026-12-08.json`
- Yükleme değerleri: `besin-turkomp-gonder-2026-12-08.json`
- Her ürünün satırları: `besin-turkomp-ozet-2026-12-08.txt`

Biçim örnekteki gibi: 100 g, TürKomp "Ort." değeri, % GD yok, ondalık virgül, alt notta kayıt adı ve kodu. Değeri 0 olan mineral ve vitamin satırı yazılmaz (TürKomp'ta çoğu "ölçülmedi" anlamına geliyor, ör. domates salçasında fosfor 0).

## Sayılar

`nutritional_info` alanı dolu aktif ürün: 241.

| Grup | Ürün | Ne olur |
|---|---|---|
| D: doğrudan eşleşme | 59 | TürKomp tablosu yazılır |
| Y: yakın eşleşme (çıkarım) | 77 | TürKomp tablosu yazılır, alt notta kaydın adı görünür |
| N: TürKomp'ta karşılığı yok | 105 | tablo silinir |

N grubu: listede açıkça yazılı 36 ürün, ayrıca eşleşme listesine hiç girmeyen 69 ürün. Bu 69 ürün bitki çayları (ada çayı, papatya, sinameki…), tek baharatlar (kimyon, tarçın, zencefil, zerdeçal…), baharat karışımları, şöbiyet, dolama ve kadayıf türleri, börek, lahmacun, lokum, sucuk ve çerez karışımlarıdır. Yükleme öncesinde tam liste Shopify'dan yeniden çekilip yedeklenir.

## Karar gereken konular

1. **105 ürünün besin tablosu silinsin mi?** Kural "kaynağı olmayan bilgi yazılmaz" diyor. Bu ürünlerin bugünkü tabloları kaynaksız ve çoğunda ABD %GD'si var. Silinince sayfada besin bölümü görünmez. Diğer seçenek: bunlar için USDA FoodData Central kullanmak (baharatların çoğu orada var). Bu ayrı bir iş olur.
2. **Y grubu (77 ürün) yazılsın mı?** Değerler başka çeşide ya da yöreye ait. Alt not bunu söylüyor, ama okuyan dikkat etmeyebilir. En zayıf eşleşmeler:
   - Tatlı pul biber ve tatlı toz biber → TürKomp'ta yalnız acılı pul ve ayrımsız toz biber var.
   - Baklava türleri (kuru, karışık, havuç dilimi) → "Antep baklavası, fıstıklı".
   - Zahter çayı → "Kekik, kuru".
   - Baklavalık un → "tip 550 ekmeklik un".

## TürKomp verisinde şüpheli değerler

Değerler TürKomp'tan aynen alındı, ama şunlar diğer kaynaklardan belirgin farklı:
- Susam (susam, susam-kabuklu): demir 44,7 mg. USDA'da yaklaşık 14,6 mg.
- Kabak çekirdeği içi: demir 0,4 mg. USDA'da yaklaşık 8,8 mg.
- Kavrulmuş Antep fıstığı (agacalti-ben, siirt-asi, klasik, super-secme, ozel): tuz 0,72 g. TürKomp örneği tuzlu kavrulmuş; bizim ürünler tuzsuzsa değer yüksek kalır.

Öneri: bu üç kayıtta şüpheli satırı (susamda demir, kabak çekirdeğinde demir, fıstıkta tuz) çıkarmak.

## Yükleme planı (onaydan sonra, "yükle" ile)

1. 241 ürünün `nutritional_info` ve `nutritions` değerleri tarihli yedeğe alınır.
2. 136 ürüne `metafieldsSet` ile yeni değer yazılır (25'lik gruplar).
3. 105 üründe `nutritional_info` silinir. `nutritions` (sayfada görünmeyen eski tablo) bütün ürünlerde silinir.
4. Canlı sayfada 4 örnek ürün sunucu HTML'inde kontrol edilir.
