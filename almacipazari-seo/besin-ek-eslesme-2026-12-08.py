# TürKomp'ta karşılığı olmayan ürünler için ek kaynak eşleşmesi (2026-12-08). Shopify'a yazmaz.
# Kaynak sırası (kullanıcı isteği 2026-12-08): TürKomp -> USDA FoodData Central -> genel kaynak (benzer ürün etiketleri, Open Food Facts).
# Biçim: handle -> (kaynak, referans, tür, not, birim)
#   kaynak: "TK" TürKomp no | "USDA" fdcId | "OFF" off-aday anahtarı | "GENEL" özel hesap
#   tür: D doğrudan, Y yakın (çıkarım), G genel (benzer ürün ortalaması / hesap)
#   birim: "100g" ya da "100ml" (demlenmiş çay)
EK = {
 # --- TürKomp, yakın eşleşme ---
 "peynirli-borek-sekerli": ("TK", 752, "Y", "kayıt dondurulmuş peynirli börek", "100g"),
 "peynirli-borek-sebzeli": ("TK", 752, "Y", "kayıt dondurulmuş peynirli börek", "100g"),
 "fitil-lokum-bol-fistikli": ("TK", 471, "Y", "kayıt Safranbolu safranlı, Antep fıstıklı lokum", "100g"),
 "corbalik-antep-tarhana": ("TK", 516, "Y", "kayıt Maraş tarhanası", "100g"),
 "antep-peynir-salamura-tuzlu": ("TK", 8, "Y", "Antep peyniri kaydı yok; tam yağlı beyaz peynir", "100g"),
 "antep-peyniri-taze-tuzsuz-inek": ("TK", 8, "Y", "Antep peyniri kaydı yok; tam yağlı beyaz peynir; ürün az tuzlu", "100g"),
 "keci-antep-peyniri-taze-cok-az-tuzlu-vakumlu": ("TK", 13, "Y", "kayıt keçi peyniri", "100g"),
 "sirke-alic-500-cc": ("TK", 739, "Y", "alıç sirkesi kaydı yok; elma sirkesi", "100g"),
 "sirke-form-500-cc": ("TK", 739, "Y", "karışım sirke; elma sirkesi", "100g"),
 "sirke-vitamin-500-cc": ("TK", 739, "Y", "karışım sirke; elma sirkesi", "100g"),
 "nar-sirkesi": ("TK", 439, "Y", "nar sirkesi kaydı yok; üzüm sirkesi", "100g"),
 "isot-biber-orta-aci": ("TK", 184, "Y", "isot kaydı yok; acılı pul biber", "100g"),
 "atom-sus-biber": ("TK", 185, "Y", "kuru süs biberi kaydı yok; dolmalık kuru kırmızı biber", "100g"),
 "tahin-helva-kakaolu": ("TK", 598, "Y", "kakaolu helva kaydı yok; sade tahin helvası", "100g"),
 "tahin-helva-fistikli": ("TK", 598, "Y", "fıstıklı helva kaydı yok; sade tahin helvası", "100g"),
 "corek-otu-bali": ("TK", 288, "Y", "karışım; değer çiçek balı", "100g"),
 "zeytinyagli-dolma": ("TK", 571, "Y", "kayıt İzmir zeytinyağlı yaprak sarma (aynı iç harcı)", "100g"),
 "antep-tursusu-karisik": ("TK", 247, "Y", "karışık turşu kaydı yok; lahana turşusu", "100g"),
 "ozel-sobiyet": ("TK", 586, "Y", "şöbiyet kaydı yok; Antep fıstıklı baklava", "100g"),
 "sobiyet": ("TK", 586, "Y", "şöbiyet kaydı yok; Antep fıstıklı baklava", "100g"),
 "yaprak-sobiyet": ("TK", 586, "Y", "şöbiyet kaydı yok; Antep fıstıklı baklava", "100g"),
 "bulbul-yuvasi": ("TK", 586, "Y", "kayıt Antep fıstıklı baklava", "100g"),
 "dolama": ("TK", 586, "Y", "kayıt Antep fıstıklı baklava", "100g"),
 "midye-baklava": ("TK", 586, "Y", "kayıt Antep fıstıklı baklava", "100g"),
 "burmali-kadayif": ("TK", 586, "Y", "kadayıf kaydı yok; Antep fıstıklı baklava", "100g"),
 "muska-antep-fistikli": ("TK", 536, "Y", "kayıt Gaziantep üzüm pestili; fıstık dolgu hariç", "100g"),
 # --- USDA SR Legacy / Foundation ---
 "kimyon-tane": ("USDA", 170923, "D", "", "100g"), "kimyon-toz": ("USDA", 170923, "D", "", "100g"),
 "kisnis": ("USDA", 170922, "D", "", "100g"),
 "tarcin-toz": ("USDA", 171320, "D", "", "100g"),
 "kabuk-tarcin": ("USDA", 171320, "Y", "kayıt toz tarçın", "100g"),
 "seylan-tarcini-kabuk": ("USDA", 171320, "Y", "kayıt toz tarçın", "100g"),
 "zencefil-toz": ("USDA", 170926, "D", "", "100g"), "zencefil-tane": ("USDA", 170926, "Y", "kayıt toz zencefil", "100g"),
 "zerdecal-toz": ("USDA", 172231, "D", "", "100g"), "zerdecal-tane": ("USDA", 172231, "Y", "kayıt toz zerdeçal", "100g"),
 "yenibahar-toz": ("USDA", 171315, "D", "", "100g"), "yenibahar-tane": ("USDA", 171315, "Y", "kayıt toz yenibahar", "100g"),
 "muskat-hint-cevizi": ("USDA", 171326, "Y", "kayıt toz muskat", "100g"),
 "karanfil": ("USDA", 171321, "Y", "kayıt toz karanfil", "100g"),
 "kakule": ("USDA", 170919, "D", "", "100g"),
 "defne-yapragi": ("USDA", 170917, "D", "", "100g"),
 "biberiye": ("USDA", 171333, "D", "", "100g"),
 "tarhun": ("USDA", 170937, "D", "", "100g"),
 "kori": ("USDA", 170924, "D", "", "100g"),
 "sogan-tozu": ("USDA", 171327, "D", "", "100g"),
 "rezene": ("USDA", 171323, "D", "", "100g"),
 "yesil-karabiber": ("USDA", 170931, "Y", "yeşil karabiber kaydı yok; siyah karabiber", "100g"),
 "chia-tohumu": ("USDA", 170554, "D", "", "100g"),
 "kinoa": ("USDA", 168874, "D", "", "100g"),
 "kendir-tohumu-cig": ("USDA", 170148, "Y", "kayıt kabuksuz kendir tohumu", "100g"),
 "kendir-tohumu-kavrulmus": ("USDA", 170148, "Y", "kayıt kabuksuz, kavrulmamış kendir tohumu", "100g"),
 "mas-fasulyesi-yerli": ("USDA", 174256, "D", "", "100g"),
 "sehriye-kavrulmus-tel": ("USDA", 169736, "Y", "kayıt kuru makarna; kavurma farkı", "100g"),
 "bademici-cig-yerli-xl-1": ("USDA", 170567, "D", "", "100g"),
 "bademici-cig-kabuksuz": ("USDA", 170567, "D", "", "100g"),
 "file-badem": ("USDA", 170567, "Y", "kayıt bütün çiğ badem", "100g"),
 "kaju-cig": ("USDA", 170162, "D", "", "100g"),
 "kaju-firinda-kavrulmus-kabuklu-xl-1": ("USDA", 170571, "D", "tuzsuz kuru kavrulmuş", "100g"),
 "kaju-firinda-kavrulmus-kabuksuz-xl": ("USDA", 170571, "D", "tuzsuz kuru kavrulmuş", "100g"),
 "ay-cekirdegi-ici-cig": ("USDA", 170562, "D", "", "100g"),
 "karpuz-cekirdek-kavrulmus-xl": ("USDA", 169407, "Y", "kayıt kuru karpuz çekirdeği içi", "100g"),
 "sadeyag": ("USDA", 173412, "D", "susuz tereyağı (sadeyağ)", "100g"),
 "uzum-cekirdeksiz-ozbek": ("USDA", 168165, "D", "siyah çekirdeksiz kuru üzüm (2758980 Foundation kaydında enerji yok)", "100g"),
 "cennet-hurmasi": ("USDA", 169942, "Y", "kayıt kuru Japon hurması (Trabzon hurması)", "100g"),
 "kirmizi-erik": ("USDA", 168162, "Y", "kayıt kuru erik", "100g"),
 "badem-sekeri": ("USDA", 170656, "D", "", "100g"),
 # Bitki çayları: 100 ml demlenmiş çay
 "papatya": ("USDA", 174156, "D", "demlenmiş papatya çayı", "100ml"),
 "yesil-cay-seylan": ("USDA", 2710490, "D", "demlenmiş yeşil çay", "100ml"),
 "ada-cayi": ("USDA", 173232, "Y", "demlenmiş bitki çayı (papatya dışı)", "100ml"),
 "kiraz-sapi": ("USDA", 173232, "Y", "demlenmiş bitki çayı (papatya dışı)", "100ml"),
 "misir-puskulu": ("USDA", 173232, "Y", "demlenmiş bitki çayı (papatya dışı)", "100ml"),
 "deve-gozu": ("USDA", 173232, "Y", "demlenmiş bitki çayı (papatya dışı)", "100ml"),
 "limonlu-melisa-1": ("USDA", 173232, "Y", "demlenmiş bitki çayı (papatya dışı)", "100ml"),
 "mate-cayi": ("USDA", 173232, "Y", "demlenmiş bitki çayı (papatya dışı)", "100ml"),
 "sinameki": ("USDA", 173232, "Y", "demlenmiş bitki çayı (papatya dışı)", "100ml"),
}

# --- 2026-12-08 ek tur: kalan ürünler ---
EK.update({
 # TürKomp, yakın eşleşme
 "zeytinli-borek": ("TK", 752, "Y", "zeytinli börek kaydı yok; dondurulmuş peynirli börek", "100g"),
 "sucuk-baharati": ("TK", 436, "Y", "kayıt köfte harcı baharat karışımı", "100g"),
 "ozel-et-kofte-baharati": ("TK", 436, "D", "kayıt köfte harcı baharat karışımı", "100g"),
 "koruk-tursusu": ("TK", 247, "Y", "koruk turşusu kaydı yok; lahana turşusu", "100g"),
 "sarimsak-tursusu": ("TK", 233, "Y", "kayıt taze sarımsak; salamura tuzu dahil değil, tuz satırı çıkarıldı", "100g"),
 "sumak-eksisi": ("TK", 534, "Y", "sumak ekşisi kaydı yok; Gaziantep nar ekşisi", "100g"),
 "antep-kahkesi": ("TK", 115, "Y", "kahke kaydı yok; tatlı bisküvi (petit beurre)", "100g"),
 "ramazan-kahkesi": ("TK", 115, "Y", "kahke kaydı yok; tatlı bisküvi (petit beurre)", "100g"),
 "pikan-cevizi": ("TK", 402, "D", "", "100g"),
 # Taslak / arşiv ürünler: kardeş ürünle aynı kayıt
 "bulgur-pilavlik-kepekli-tam-bugday": ("TK", 460, "Y", "kayıt pilavlık bulgur; kepekli farkı", "100g"),
 "antep-fistik-ici-kirmizi": ("TK", 405, "Y", "kayıt taze iç fıstık", "100g"),
 "erik-kurusu-siyah-cekirdekli": ("TK", 343, "Y", "kayıt Avrupa erik grubu, kuru", "100g"),
 "incir-naturel": ("TK", 529, "Y", "kayıt İzmir kuru inciri", "100g"),
 "kayisi-sari-klasik": ("TK", 348, "D", "kükürtlü kuru kayısı", "100g"),
 "cir-kayisi-eski": ("TK", 347, "Y", "kayıt günkurusu bütün kayısı", "100g"),
 "turk-cayi-mayis-ozel-hasat-500-gr": ("TK", 411, "D", "kuru çay yaprağı", "100g"),
 "eski-kasar-peyniri-2-yillik": ("TK", 544, "D", "", "100g"),
 "hurma-medine-mebrum-kucuk": ("TK", 320, "Y", "çeşit belirtilmemiş kuru hurma", "100g"),
 "hurma-medjul-ozel": ("TK", 320, "Y", "çeşit belirtilmemiş kuru hurma", "100g"),
 "yer-fistigi-ici-kavrulmus-az-tuzlu": ("TK", 161, "Y", "kayıt kuru, kavrulmamış, tuzsuz", "100g"),
 # USDA
 "ozel-tavuk-baharati": ("USDA", 171331, "Y", "kayıt ABD tipi tavuk baharatı karışımı", "100g"),
 "cemen-otu": ("USDA", 171324, "D", "", "100g"),
 "sut-tozu": ("USDA", 173454, "D", "tam yağlı süt tozu", "100g"),
 "makadamya-findigi": ("USDA", 170178, "D", "", "100g"),
 "makadamya-findigi-kabuklu": ("USDA", 170178, "D", "değer yenilebilir iç içindir", "100g"),
 "basmati-pirinc": ("USDA", 169756, "Y", "kayıt uzun taneli beyaz pirinç", "100g"),
 # Open Food Facts (benzer ürün etiketleri)
 "lahmacun": ("OFF", "lahmacun", "G", "46 ürün etiketi ortancası", "100g"),
 "uzum-sucuk-cevizli": ("OFF", "uzum-sucuk", "G", "12 cevizli sucuk etiketi ortancası", "100g"),
 "uzum-sucuk-fistikli": ("OFF", "uzum-sucuk", "G", "fıstıklı etiket yok; cevizli sucuk ortancası", "100g"),
 "fistik-ezmesi-sivi-kahvaltilik": ("OFF", "fistik-ezmesi", "G", "tek ürün etiketi", "100g"),
 "fistik-ezmesi-sargili": ("OFF", "fistik-ezmesi", "G", "tek ürün etiketi", "100g"),
 "firik-bulguru": ("OFF", "firik", "G", "tek ürün etiketi", "100g"),
 "ozel-kahvaltilik-zahter": ("OFF", "salata-zahter", "G", "tek ürün etiketi", "100g"),
})

# Düzeltme 2026-12-08: ürün açıklamasına göre kırmızı karabiber olgunlaşmış Piper nigrum tanesidir (pembe biber/Schinus değil).
EK["kirmizi-karabiber"] = ("TK", 676, "Y", "kırmızı karabiber kaydı yok; karabiber top (aynı bitki, olgun tane)", "100g")

# Düzeltme 2026-12-09: çaylar satışa sunulduğu hâliyle (kuru ürün, 100 g) verilir; Gıda Etiketleme Yönetmeliği md.36(2).
EK["ada-cayi"] = ("USDA", 170935, "Y", "kayıt öğütülmüş adaçayı; ürün yaprak", "100g")
EK["yesil-cay-seylan"] = ("TK", 411, "Y", "yeşil çay kaydı yok; kuru siyah çay (aynı bitki, farklı işlem)", "100g")
for _h in ("papatya", "misir-puskulu"):
    EK.pop(_h, None)  # genel-deger literatür kaydı kullanılır
# Zahter: tarif satıcıya özel; benzer zahter/za'atar karışımı etiketlerinin ortancası
EK["ozel-kahvaltilik-zahter"] = ("OFF", "zahter-karisim", "G", "13 zahter/za'atar karışımı etiketinin ortancası; ürün tarifi açıklanmıyor", "100g")
