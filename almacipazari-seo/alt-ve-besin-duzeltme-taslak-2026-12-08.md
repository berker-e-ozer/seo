# Görsel alt metni ve besin tablosu düzeltme taslağı (2026-12-08)

Durum: öneri. Shopify'a yazılmadı. Kullanılan skill'ler: seo-audit (görsel alt metni), ai-seo, schema dışı; mevzuat dayanağı `ornek-uyum-duzeltme-2026-12-07.md` ile aynı (Sağlık Beyanı Yönetmeliği, RG 20.04.2023/32169, md.4(1)(i), md.5(2)(a), md.10(1)). Hukuki görüş değildir.

## 1. Görsel alt metni (28 ürün, 81 görsel)

Tarama: 274 aktif ürünün `/products/<handle>.js` media alt metinleri, 42 ifadeyle (önceki 18 ifadelik tarama öksürük, antibiyotik, süt artırıcı, ödem gibi iddiaları kaçırmıştı). Betik `alt-metin-duzelt-2026-12-08.py`, yükleme değerleri `alt-metin-gonder-2026-12-08.json` (her görsel için media id, yeni alt, eski alt başı).

Kural: alt metin görselde ne olduğunu anlatır. Sağlık, şifa, kür, diyet ifadesi yok. Görselde görülemeyen bilgi (çekirdekli, tuzsuz gibi) yalnız ürünün kendi bilgisiyse yazıldı.

| Ürün | Eski alt metindeki iddia | Yeni alt metin |
|---|---|---|
| sinameki | bağırsakları çalıştıran, kabızlığa iyi gelen | Paketli sinameki sunumu, kurutulmuş sinameki yaprakları. |
| ada-cayi | boğaz enfeksiyonlarına iyi gelen, doğal antibiyotik | Fincanda demlenmiş ada çayı, bütün dallı kurutulmuş ada çayı. |
| rezene | bebeklerde gaz sancısı, emziren anneler için süt artırıcı | Fincanda demlenmiş rezene çayı. / Paketli rezene tohumu sunumu. |
| bamya-tohumu | diz ağrıları ve eklem sıvısı desteği | Paketli kurutulmuş bamya tohumu sunumu. |
| dut-pekmezi | kansızlık ve soğuk algınlığı için | Cam kavanozda Almacı dut pekmezi ve yanında kuru dut taneleri. |
| andiz-pekmezi-630-gr | öksürük ve bağışıklık için, şifalı | Cam kavanozda Almacı andız pekmezi ve tadım kasesi, siyah renkli ve yoğun kıvamlı pekmez. |
| zahter-cayi | öksürük ve boğaz ağrısına iyi gelen, antiseptik | Fincanda demlenmiş dağ kekiği (zahter) çayı. |
| deve-gozu | tokluk hissi, yağ yakımı, metabolizma hızlandırıcı | Fincanda demlenmiş açlık otu (deve gözü) çayı. |
| misir-puskulu | şişkinliği alan, böbrek sağlığını destekleyen | Fincanda demlenmiş kızıl renkli mısır püskülü çayı. |
| kiraz-sapi | şişkinliği ve ödemi atmaya yardımcı | Fincanda demlenmiş kiraz sapı çayı. |
| sirke-form-500-cc | metabolizma hızlandırıcı, ödem atıcı | Almacı Pazarı form sirkesi şişeleri, yanında kuru kayısı ve elma dilimleri. |
| sirke-vitamin-500-cc | C vitamini deposu, bağışıklık güçlendirici | Almacı Pazarı vitamin sirkesi şişeleri, yanında taze ayva ve kuru kuşburnu. |
| sarimsak-tursusu | probiyotik, doğal antibiyotik | Yakından görünüm bütün baş sarımsak turşusu, dişleri ayrılmamış kelle sarımsakla kurulmuş. |
| corekotu | bağışıklık destekleyici | Paketli çörek otu sunumu, küçük siyah çörek otu tohumları. |
| keciboynuzu-tane | akciğer dostu, doğal enerji kaynağı | Yakından görünüm bütün keçiboynuzu, koyu kahverengi ve parlak yüzeyli etli harnup. |
| keciboynuzu-pekmezi | akciğer sağlığı ve enerji için | Cam kavanozda Almacı keçiboynuzu pekmezi ve arka planda harnup meyveleri, koyu kıvamlı pekmez. |
| uzum-antep-karasi, uzum-cekirdeksiz-ozbek | kan yapıcı | Metal kasede saplı siyah kuru üzüm ve arkada Almacı Pazarı paketi. |
| zerdecal-tane | yüksek kurkumin oranı, şifalı | Kuru zerdeçal kökü yakın çekim, yoğun sarı renkli bütün zerdeçal. |
| zencefil-tane | şifa kürü | Kurutulmuş bütün zencefil kökü parçaları yakın çekim. |
| karanfil | şifalı | Tane karanfil yakın çekim, dolgun tomurcuklu bütün karanfil. |
| hurma-acve-ozel-xl-1 | şifalı | Elde tutulan Acve hurması ve arka planda Türk kahvesi, siyah renkli ve yuvarlak Medine hurması. |
| keten-tohumu | sindirim ve diyet için, bitkisel omega 3 | Tahta kaşıkta keten tohumu yakın çekim, parlak kızıl kahverengi bütün taneler. |
| uzum-sucuk-fistikli | enerji deposu | Kesilmiş Antep fıstıklı üzüm sucuğu yakın çekim, boz iç fıstık dolgulu ve üzüm pekmezli. |
| uzum-besni-sari | yanlış ürün: "çekirdeksiz Sultaniye" | Metal fincanda Besni sarı kuru üzümü ve arkada Almacı Pazarı paketi, iri ve kehribar renkli çekirdekli taneler. |
| keciboynuzu-toz (hafif) | bebek mamaları için, sağlıklı tatlılar | Paketli keçiboynuzu tozu (harnup unu) sunumu, tatlılarda kakao yerine kullanılır. |
| kaju-cig (hafif) | diyet için uygun sağlıklı atıştırmalık | Kasede çiğ kaju yakın çekim, kavrulmamış ve tuzsuz fildişi rengi iri taneler. |
| bademici-cig-yerli-xl-1 (hafif) | diyet yapanlar ve sporcular için | Metal kasede çiğ badem içi ve arkada Almacı Pazarı paketi, tuzsuz ve kavrulmamış. |

Notlar:
- Yeni alt metinler eski alt metnin görseli anlatan kısmından türetildi. Görseller tek tek açılıp bakılmadı; yalnız Besni üzümü görseli kontrol edildi (metal fincanda kehribar renkli üzüm, arkada Almacı paketi). Yükleme öncesi her ürünün ilk görseline bakılacak.
- uzum-antep-karasi ve uzum-cekirdeksiz-ozbek aynı görseli paylaşıyor; tek alt metin iki sayfada görünür.
- 53 görselin alt metni boş (taramada çıktı). Bu taslağa dahil değil.

## 2. Besin tablosu (`custom.nutritional_info`, 115 ürün)

Önerilen değişiklik: tablodan şu satırları silmek, kalan satırlara dokunmamak:
- "Antioksidan kapasitesi, ..." (112 ürün)
- "Aktif Bileşen, ..." (sinameki: Sennosid A-B, zerdecal-toz, zencefil-toz)
- "Antioksidan fenolik bileşenler, yüksek" (firik-bulguru)

Örnek (sinameki), önce:
> ... Kalsiyum, 74 mg — %6 / Demir, 1.9 mg — %11 / Potasyum, 135 mg — %3 / **Aktif Bileşen, Sennosid A-B** / **Antioksidan kapasitesi, orta**

Sonra:
> ... Kalsiyum, 74 mg — %6 / Demir, 1.9 mg — %11 / Potasyum, 135 mg — %3

Örnek (uzum-besni-sari), önce: "... Potasyum, 750 mg — %16 / **Antioksidan kapasitesi, orta düzey**"; sonra: "... Potasyum, 750 mg — %16".

### Karar gereken konu: iki besin tablosu birbirini tutmuyor

Her üründe iki ayrı besin alanı var: `custom.nutritions` (100 g ve porsiyon tablosu) ve `custom.nutritional_info` (yüzde günlük değerli liste). Değerler çelişiyor:

| Ürün | Değer | nutritions | nutritional_info |
|---|---|---|---|
| corekotu | Demir | 66.36 | 9.7 mg |
| corekotu | Kalsiyum | 931 mg | 265 mg |
| sinameki | Lif | 80-90 g | 3.2 g |
| sinameki | Karbonhidrat | 0 g | 4.8 g |
| uzum-besni-sari | Karbonhidrat | 66.774 g | 78 g |

Bu rakamların kaynağı belli değil. Yanlış besin değeri AI cevaplarında alıntılanırsa markaya yapışır. Sayfadaki besin bildiriminin etiketle ilişkisi için mevzuat kontrolü bu taslakta yapılmadı.
