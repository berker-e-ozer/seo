# Taslak ürünlerin SEO başlık ve açıklamaları (2026-12-01). Kalıp: mevcut dolu alanlar (başlık ~20-40, açıklama ~110-150 karakter).
# Bilgiler yeni ürün metinlerinden ve satıcı paket bilgisinden. Shopify'a yazmaz; onay dosyası üretir.
import json, pathlib, re
d = pathlib.Path(__file__).parent
S = {  # handle: (başlık, açıklama)
 # --- boş olanlar ---
 "ay-cekirdek-siyah-tuzlu-dakota-xl": ("Ay Çekirdeği Siyah Tuzlu, Dakota XL",
   "İri taneli siyah Dakota XL ay çekirdeği, tuzlu kavrulmuş. Çay, maç ve film saatleri için çitlemesi kolay çerez. 1 kg, 500 g, 250 g."),
 "basmati-pirinc": ("Basmati Pirinç, Uzun Taneli",
   "Uzun ve ince taneli, kokulu basmati pirinç. Piştiğinde taneleri birbirine yapışmaz; tane tane pilav ve biryani için. 1 kg paket."),
 "chia-tohumu": ("Chia Tohumu, Bütün Tane",
   "Süt ya da yoğurtta bekletilince jel kıvamı alan chia tohumu. Chia puding, yulaf, smoothie ve hamur işlerinde kullanılır. 1 kg-250 g."),
 "corek-otu-bali": ("Çörek Otu Balı, 630 g",
   "Kovanları çörek otu tarlalarında bulunan arıların yaptığı bal, 630 g kavanoz. Tohum eklenmez; koyu rengi ve tadı çiçekten gelir."),
 "hurma-medine-mebrum-kucuk": ("Medine Mebrum Hurma, Küçük Tane",
   "Medine hurması olarak bilinen Mebrum çeşidinin küçük taneli olanı. Tadı iri Mebrum ile aynı; iftarda ve kahve yanında. 1 kg, 500 g."),
 "hurma-medjul-ozel": ("Medjul Hurma, İri Tane",
   "İri, yumuşak ve etli Medjul hurma. Tek başına, içi cevizle doldurularak ya da ev yapımı şekersiz tatlılarda kullanılır. 1 kg, 500 g."),
 "isirgan-tohumu": ("Isırgan Tohumu, Kurutulmuş",
   "Isırgan otunun kurutulmuş küçük tohumu. Yoğurt, yulaf ve salatanın üzerine serpilir, ekmek hamuruna eklenir. 1 kg, 500 g, 250 g."),
 "kinoa": ("Kinoa Tanesi, Pilavlık ve Salatalık",
   "Tahıl gibi pişirilen kinoa tohumu. Soğuk suda yıkanıp 1'e 2 suyla 15 dakikada pişer; salata ve pilavda kullanılır. 1 kg paket."),
 "kirik-leblebi": ("Kırık Leblebi, Leblebi Tozu İçin",
   "Kavurma ve elemede ikiye ayrılan leblebi taneleri, tadı bütün leblebiyle aynı. Leblebi tozu ve tatlı tarifleri için. 1 kg-250 g."),
 "kirmizi-cin-biber-kurusu": ("Kırmızı Cin Biber Kurusu",
   "Küçük ve acı kırmızı biberlerin kurusu, bütün olarak. Tencere yemeğine, kızdırma yağına ve turşuya acılık verir. 1 kg-100 g paket."),
 "leblebi-sekeri": ("Leblebi Şekeri, Bayram İkramlık",
   "Şeker şurubuyla kat kat kaplanmış çıtır leblebi. Bayram, düğün ve misafir ikramlarında şekerlikte sunulur. 1 kg ve 500 g paket."),
 "luks-karisik-cerez": ("Lüks Karışık Çerez",
   "Kaju, badem, fındık ve Antep fıstığından oluşan karışık çerez; leblebi ve ay çekirdeği gibi dolgu çerezi yok. 1 kg ve 500 g paket."),
 "makadamya-findigi-kabuklu": ("Kabuklu Makadamya Fındığı",
   "Sert kabuğunda çentik açılmış makadamya; açacakla kolay açılır. Kabuk içinde kaldığı için tazeliğini uzun korur. 1 kg, 500 g, 250 g."),
 "mor-reyhan-cayi": ("Mor Reyhan Çayı, Kurutulmuş Yaprak",
   "Mor yapraklı fesleğenin kurutulmuş yaprak ve çiçekleri. Demlenince mor-kırmızı, fesleğen kokulu bir bitki çayı olur. 1 kg-100 g."),
 "sarimsak-tozu": ("Sarımsak Tozu, İnce Öğütülmüş",
   "Kurutulup ince öğütülmüş sarımsak. 1 diş sarımsak yerine yaklaşık 1/8 çay kaşığı; marinasyon, köfte ve soslarda. 1 kg, 500 g, 250 g."),
 "seylan-tarcini-kabuk": ("Seylan Tarçını Kabuk, Sri Lanka",
   "Sri Lanka'dan ince ve kat kat kabuklu Seylan tarçını. Kokusu yumuşak, evde kolay öğütülür; sütlü tatlı ve kahvede. 1 kg-100 g."),
 "sogan-tozu": ("Soğan Tozu, İnce Öğütülmüş",
   "Kurutulup ince öğütülmüş soğan. Köfte harcına su bırakmadan soğan tadı verir; 1 yemek kaşığı 1 orta soğana denk. 1 kg, 500 g, 250 g."),
 "sut-tozu": ("Tam Yağlı Süt Tozu",
   "Suyu buharlaştırılarak toz hâline getirilmiş tam yağlı süt. Kek, kurabiye, ekmek ve sütlü tatlılarda kullanılır. 1 kg, 500 g, 250 g."),
 "yer-fistigi-ici-kavrulmus-az-tuzlu": ("Yer Fıstığı İçi Kavrulmuş, Az Tuzlu",
   "Kabuğu ayrılmış, kavrulmuş ve az tuzlu yer fıstığı; 100 gramında yaklaşık 1-2 g tuz. Çerez olarak ve fıstık ezmesinde. 1 kg-250 g."),
 # --- düzeltmeler (dolu ama çelişkili) ---
 "biber-salca-aci-kavanoz": ("Acı Biber Salçası, Cam Kavanoz 1,1 kg",
   "Acı kırmızı biberlerden buharda yoğunlaştırılarak hazırlanan az tuzlu acı biber salçası, yaklaşık 1,1 kg cam kavanozda."),
 "biber-salca-tatli-kavanoz": ("Tatlı Biber Salçası, Cam Kavanoz 1,1 kg",
   "Tatlı kırmızı biberlerden buharda yoğunlaştırılarak hazırlanan az tuzlu tatlı biber salçası, yaklaşık 1,1 kg cam kavanozda."),
 "sivri-biber-salcasi": ("Sivri Biber Salçası, Acı ve Tatlı",
   "Sivri biberlerden buharda yoğunlaştırılarak yapılan biber salçası, acı ve tatlı seçenekli. Yemeklerde ve kahvaltıda. 1 kg, 500 g."),
 "turk-cayi-mayis-ozel-hasat-500-gr": ("Türk Çayı Mayıs Hasadı, 500 g",
   "Doğu Karadeniz'de yılın ilk sürgünlerinden mayıs hasadı Türk çayı. Demlikte 10-15 dakika demlenir. 500 g paket."),
 "hibiskus": ("Hibiskus Çayı, Kurutulmuş Çiçek",
   "Kurutulmuş hibiskus çiçek kapları. Demlendiğinde koyu kırmızı, ekşimsi bir çay olur; sıcak ya da soğuk içilir. 1 kg-100 g."),
}
DUZELTME = {"biber-salca-aci-kavanoz": "benmari kaldırıldı", "biber-salca-tatli-kavanoz": "benmari kaldırıldı",
            "sivri-biber-salcasi": "benmari kaldırıldı", "turk-cayi-mayis-ozel-hasat-500-gr": "demleme süresi metinle eşitlendi (10-15 dk)",
            "hibiskus": "yazım: ekşimsı > ekşimsi"}
YASAK = ("organik", "laboratuvar", "sağlık", "şifa", "faydalı", "benmari", "!", "eşsiz")
ham = json.load(open(d / "taslak-hazirlik-2026-12-01.json", encoding="utf-8"))["data"]["products"]["nodes"]
by = {p["handle"]: p for p in ham}
sorun, satir = [], ["# SEO başlık ve açıklamaları (24 ürün), 2026-12-01", "", "Durum: onay bekliyor. Shopify'a yüklenmedi.", "",
                    "| Ürün | SEO başlık | SEO açıklama | Not |", "|---|---|---|---|"]
for h, (t, a) in S.items():
    assert h in by, h
    if not (18 <= len(t) <= 45): sorun.append((h, "başlık", len(t)))
    if not (100 <= len(a) <= 155): sorun.append((h, "açıklama", len(a)))
    if re.search(r"[—–]", t + a) or any(w in (t + a).lower() for w in YASAK): sorun.append((h, "yasak/tire"))
    eski = by[h]["seo"]
    not_ = DUZELTME.get(h, "boştu")
    satir.append(f"| {by[h]['title']} | {t} ({len(t)}) | {a} ({len(a)}) | {not_} |")
print("SORUN:", sorun or "yok"); print("ürün:", len(S))
(d / "seo-alanlari-onay-2026-12-01.md").write_text("\n".join(satir), encoding="utf-8")
json.dump([{"id": by[h]["id"], "handle": h, "seo": {"title": t, "description": a}} for h, (t, a) in S.items()],
          open(d / "seo-alanlari-gonder-2026-12-01.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump({h: by[h]["seo"] for h in S}, open(d / "yedek-seo-alanlari-2026-12-01.json", "w", encoding="utf-8"), ensure_ascii=False)
