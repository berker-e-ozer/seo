# SEO başlık/açıklama v2 (2026-12-01): seo-audit title-tags kuralları. Başlık 33-43 kr (tema " – Almacı Pazarı" ekler, toplam 50-60),
# açıklama 150-160 kr, ana sorgu başta, gramaj ve harekete geçiren cümle. Aramada yaygın yazımlar: Makademya, Medjoul, Seylon.
import json, pathlib, re
d = pathlib.Path(__file__).parent
S = {
"ay-cekirdek-siyah-tuzlu-dakota-xl": ("Dakota Ay Çekirdeği Siyah Tuzlu XL Fiyatı",
 "İri taneli siyah Dakota XL ay çekirdeği, tuzlu kavrulmuş. Çay, maç ve film saatlerinde kolay çitlenir. 1 kg, 500 g ve 250 g paket seçenekleriyle sipariş verin."),
"basmati-pirinc": ("Basmati Pirinç 1 kg Fiyatı, Uzun Taneli",
 "Uzun ve ince taneli, kokulu basmati pirinç. Piştiğinde taneleri birbirine yapışmaz; tane tane pilav ve biryani için uygundur. 1 kg paket. Hemen sipariş verin."),
"chia-tohumu": ("Chia Tohumu Fiyatı, 250 g ile 1 kg Paket",
 "Sütte ya da yoğurtta bekletilince jel kıvamı alan chia tohumu. Chia puding, yulaf ve smoothie için kullanılır. 250 g, 500 g ve 1 kg paketle sipariş verin."),
"corek-otu-bali": ("Çörek Otu Balı 630 g Cam Kavanoz Fiyatı",
 "Kovanları çörek otu tarlalarında duran arıların yaptığı bal, 630 g cam kavanozda. Tohum eklenmez; koyu rengi ve belirgin tadı çiçekten gelir. Sipariş verin."),
"hurma-medine-mebrum-kucuk": ("Mebrum Hurma Küçük Tane Fiyatı, Medine",
 "Medine hurması olarak bilinen Mebrum çeşidinin küçük taneli olanı; tadı iri Mebrum ile aynıdır. İftarda ve kahve yanında. 1 kg ve 500 g paket. Sipariş verin."),
"hurma-medjul-ozel": ("Medjoul (Medjul) Hurma İri Tane Fiyatı",
 "İri, yumuşak ve etli Medjoul hurma. Tek başına, içi cevizle doldurularak ya da şekersiz ev tatlılarında kullanılır. 1 kg ve 500 g paket. Hemen sipariş verin."),
"isirgan-tohumu": ("Isırgan Tohumu Fiyatı, 250 g ile 1 kg Paket",
 "Isırgan otunun kurutulmuş küçük tohumu. Yoğurt, yulaf ve salatanın üzerine serpilir, ekmek hamuruna katılır. 1 kg, 500 g ve 250 g paketle sipariş verin."),
"kinoa": ("Kinoa 1 kg Fiyatı, Pilavlık ve Salatalık",
 "Tahıl gibi pişirilen kinoa. Soğuk suda yıkanıp 1 ölçüye 2 ölçü suyla yaklaşık 15 dakikada pişer; salata ve pilav için. 1 kg paket. Hemen sipariş verin."),
"kirik-leblebi": ("Kırık Leblebi Fiyatı, Leblebi Tozu İçin",
 "Kavurma ve elemede ikiye ayrılan leblebi taneleri; tadı bütün leblebiyle aynıdır. Leblebi tozu, helva ve kurabiye için. 1 kg, 500 g ve 250 g. Sipariş verin."),
"kirmizi-cin-biber-kurusu": ("Kırmızı Cin Biber Kurusu Fiyatı, Bütün",
 "Küçük ve acı kırmızı cin biberinin kurusu, bütün olarak. Tencere yemeğine, kızdırma yağına ve turşuya acılık verir. 100 g ile 1 kg arası paket. Sipariş verin."),
"leblebi-sekeri": ("Leblebi Şekeri Fiyatı, 500 g ve 1 kg Paket",
 "Şeker şurubuyla kat kat kaplanmış çıtır leblebi. Bayram, düğün ve misafir ikramlarında şekerlikte sunulur. 1 kg ve 500 g paket. Bayram öncesi sipariş verin."),
"luks-karisik-cerez": ("Lüks Karışık Çerez: Kaju, Badem, Fındık",
 "Kaju, badem, fındık ve Antep fıstığından oluşan lüks karışık çerez; leblebi ya da ay çekirdeği gibi dolgu yok. 1 kg ve 500 g paket. Hemen sipariş verin."),
"makadamya-findigi-kabuklu": ("Kabuklu Makademya (Makadamya) Fındığı",
 "Sert kabuğunda çentik açılmış makademya fındığı; açacakla kolayca açılır. Kabuk içinde kaldığı için tazeliğini uzun korur. 1 kg, 500 g ve 250 g. Sipariş verin."),
"mor-reyhan-cayi": ("Mor Reyhan Çayı Fiyatı, Kurutulmuş Yaprak",
 "Mor yapraklı fesleğenin kurutulmuş yaprak ve çiçekleri. Demlenince mor-kırmızı, fesleğen kokulu bir bitki çayı olur. 100 g ile 1 kg arası paket. Sipariş verin."),
"sarimsak-tozu": ("Sarımsak Tozu Fiyatı, İnce Öğütülmüş",
 "Kurutulup ince öğütülmüş sarımsak. Bir diş sarımsak yerine yaklaşık 1/8 çay kaşığı yeter; marinasyon, köfte ve soslarda. 1 kg, 500 g, 250 g. Sipariş verin."),
"seylan-tarcini-kabuk": ("Seylan (Seylon) Tarçını Kabuk Fiyatı",
 "Sri Lanka'dan ince ve kat kat kabuklu Seylan tarçını. Kokusu yumuşaktır, evde kolay öğütülür; sütlü tatlı ve kahvede kullanılır. 100 g ile 1 kg. Sipariş verin."),
"sogan-tozu": ("Soğan Tozu Fiyatı, İnce Öğütülmüş Soğan",
 "Kurutulup ince öğütülmüş soğan. Köfte harcına su bırakmadan soğan tadı verir; 1 yemek kaşığı 1 orta boy soğana denk gelir. 1 kg, 500 g, 250 g. Sipariş verin."),
"sut-tozu": ("Tam Yağlı Süt Tozu Fiyatı, 250 g ile 1 kg",
 "Suyu buharlaştırılarak toz hâline getirilmiş tam yağlı süt. Kek, kurabiye, ekmek ve sütlü tatlılarda kullanılır. 1 kg, 500 g ve 250 g paket. Sipariş verin."),
"yer-fistigi-ici-kavrulmus-az-tuzlu": ("Yer Fıstığı İçi Kavrulmuş Az Tuzlu Fiyatı",
 "Kabuğu ayrılmış, kavrulmuş ve az tuzlu yer fıstığı; 100 gramında yaklaşık 1 ila 2 g tuz var. Çerez ve fıstık ezmesi için. 1 kg, 500 g, 250 g. Sipariş verin."),
"biber-salca-aci-kavanoz": ("Acı Biber Salçası Cam Kavanoz 1,1 kg",
 "Acı kırmızı biberden buharda yoğunlaştırılarak yapılan az tuzlu acı biber salçası, yaklaşık 1,1 kg cam kavanozda. Açınca buzdolabında saklayın. Sipariş verin."),
"biber-salca-tatli-kavanoz": ("Tatlı Biber Salçası Cam Kavanoz 1,1 kg",
 "Tatlı kırmızı biberden buharda yoğunlaştırılarak yapılan az tuzlu, acısız biber salçası, yaklaşık 1,1 kg cam kavanozda. Yemeğe renk verir. Hemen sipariş verin."),
"sivri-biber-salcasi": ("Sivri Biber Salçası Fiyatı, Acı ve Tatlı",
 "Sivri biberden buharda yoğunlaştırılarak yapılan biber salçası; acı ve tatlı seçenekli. Yemekte, ezmede ve kahvaltıda kullanılır. 1 kg ve 500 g. Sipariş verin."),
"turk-cayi-mayis-ozel-hasat-500-gr": ("İlk Hasat Mayıs Çayı, Türk Çayı 500 g",
 "Doğu Karadeniz'de yılın ilk sürgünlerinden toplanan mayıs hasadı siyah Türk çayı. Demlikte 10 ila 15 dakika demlenir. 500 g paket. Hemen sipariş verin."),
"hibiskus": ("Hibiskus Çayı Fiyatı, Kurutulmuş Çiçek",
 "Hibiskus bitkisinin kurutulmuş kırmızı çiçek kapları. Demlenince koyu kırmızı, ekşimsi bir çay olur; sıcak ya da soğuk içilir. 100 g ile 1 kg. Sipariş verin."),
}
YASAK = ("organik", "laboratuvar", "sağlık", "şifa", "faydalı", "benmari", "!", "eşsiz")
ham = {p["handle"]: p for p in json.load(open(d/"taslak-hazirlik-2026-12-01.json", encoding="utf-8"))["data"]["products"]["nodes"]}
sorun = []
for h,(t,a) in S.items():
    if not 33 <= len(t) <= 43: sorun.append((h,"başlık",len(t)))
    if not 150 <= len(a) <= 160: sorun.append((h,"açıklama",len(a)))
    if re.search(r"[—–]", t+a) or any(w in (t+a).lower() for w in YASAK): sorun.append((h,"yasak"))
print("SORUN:", sorun or "yok")
if not sorun:
    L=["# SEO başlık ve açıklamaları v2 (24 ürün), 2026-12-01","","seo-audit kuralları: başlık 33-43 karakter (tema ' – Almacı Pazarı' ekler, toplam 50-60), açıklama 150-160 karakter, gramaj ve harekete geçiren cümle. Durum: onay bekliyor.","","| Ürün | SEO başlık | SEO açıklama |","|---|---|---|"]
    L+=[f"| {ham[h]['title']} | {t} ({len(t)}) | {a} ({len(a)}) |" for h,(t,a) in S.items()]
    (d/"seo-alanlari-v2-onay-2026-12-01.md").write_text("\n".join(L),encoding="utf-8")
    json.dump([{"id":ham[h]["id"],"handle":h,"seo":{"title":t,"description":a}} for h,(t,a) in S.items()],open(d/"seo-alanlari-v2-gonder-2026-12-01.json","w",encoding="utf-8"),ensure_ascii=False)
