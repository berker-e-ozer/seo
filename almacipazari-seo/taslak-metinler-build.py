# 62 taslak ürünün ad, adres, açıklama, Nasıl Hazırlanır, Nerede Kullanılır, SEO, alt metin ve besin taslağı (2026-11-27).
# Kurallar: satış dili yok, sağlık iddiası yok, doğrulanmamış üretim iddiası yok. [SOR] işaretli yerler kullanıcıya sorulur.
# Çıktı: taslak-metinler-2026-11-27.json (uygulama) ve taslak-metinler-taslak-2026-11-27.md (onay).
import json, pathlib, importlib.util
d = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("m", d / "meta-alan-metinleri-build.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rt, besin = m.rt, m.besin

L = lambda h, t: f'<a href="/products/{h}">{t}</a>'
K = lambda h, t: f'<a href="/collections/{h}">{t}</a>'
p = lambda s: f"<p>{s}</p>"
CAYMA = ('<div class="cayma-notu"><p><strong>Cayma hakkı:</strong> Bu ürün çabuk bozulan bir gıda olduğu için '
         'cayma hakkı kapsamı dışındadır (Mesafeli Sözleşmeler Yönetmeliği md. 15/1-c). Hasarlı veya bozuk gelirse '
         'değişim ya da para iadesi yaparız. <a href="/pages/iptal-ve-iade">İptal ve iade koşulları</a></p></div>')
KATKI = "Koruyucu, kimyasal ya da katkı maddesi kullanmıyoruz."

def nut(kcal, fat, sat, na, carb, fib, sug, prot, chol=0):
    g = lambda v, base: f"%{round(v / base * 100)}"
    return [("Enerji", f"{kcal} kcal"), ("Toplam Yağ", f"{fat} g — {g(fat, 70)}"), ("Doymuş Yağ", f"{sat} g — {g(sat, 20)}"),
            ("Trans Yağ", "0 g"), ("Kolesterol", f"{chol} mg — {g(chol, 300)}"), ("Sodyum", f"{na} mg — {g(na, 2300)}"),
            ("Toplam Karbonhidrat", f"{carb} g — {g(carb, 275)}"), ("Lif", f"{fib} g — {g(fib, 28)}"),
            ("Toplam Şeker", f"{sug} g"), ("Protein", f"{prot} g")]

N = dict(  # 100 g için genel kaynak (USDA) ortalamaları
 chia=nut(486, 30.7, 3.3, 16, 42.1, 34.4, 0, 16.5), kinoa=nut(368, 6.1, 0.7, 5, 64.2, 7.0, 0, 14.1),
 pirinc=nut(360, 0.6, 0.2, 1, 79.0, 1.3, 0.1, 7.1), bakla=nut(341, 1.5, 0.3, 13, 58.3, 25.0, 5.7, 26.1),
 bulgur=nut(342, 1.3, 0.2, 17, 75.9, 18.3, 0.4, 12.3), bugday=nut(327, 1.5, 0.3, 2, 71.2, 12.2, 0.4, 12.6),
 incir=nut(249, 0.9, 0.1, 10, 63.9, 9.8, 47.9, 3.3), kayisi=nut(241, 0.5, 0.0, 10, 62.6, 7.3, 53.4, 3.4),
 uzum=nut(299, 0.5, 0.1, 11, 79.2, 3.7, 59.2, 3.1), badem=nut(579, 49.9, 3.8, 1, 21.6, 12.5, 4.4, 21.2),
 makadamya=nut(718, 75.8, 12.1, 5, 13.8, 8.6, 4.6, 7.9), pikan=nut(691, 72.0, 6.2, 0, 13.9, 9.6, 4.0, 9.2),
 kabakic=nut(559, 49.0, 8.7, 7, 10.7, 6.0, 1.4, 30.2), kabak=nut(446, 19.4, 3.7, 18, 53.8, 18.4, 1.0, 18.6),
 findik=nut(628, 60.8, 4.5, 0, 16.7, 9.7, 4.3, 15.0), fistikic=nut(560, 45.3, 5.9, 1, 27.2, 10.6, 7.7, 20.2),
 leblebi=nut(369, 6.0, 0.8, 25, 58.0, 16.0, 10.0, 22.0), suttozu=nut(496, 26.7, 16.7, 371, 38.4, 0.0, 38.4, 26.3, chol=97),
 bal=nut(304, 0.0, 0.0, 4, 82.4, 0.2, 82.1, 0.3), tarcin=nut(247, 1.2, 0.3, 10, 80.6, 53.1, 2.2, 4.0),
 kakule=nut(311, 6.7, 0.7, 18, 68.5, 28.0, 0, 10.8), karabiber=nut(251, 3.3, 1.4, 20, 64.0, 25.3, 0.6, 10.4),
 beyazkb=nut(296, 2.1, 0.6, 5, 68.6, 26.2, 0, 10.4), cemen=nut(323, 6.4, 1.5, 67, 58.4, 24.6, 0, 23.0),
 sarimsak=nut(331, 0.7, 0.2, 60, 72.7, 9.0, 2.4, 16.6), sogan=nut(341, 1.0, 0.2, 73, 79.1, 15.2, 6.6, 10.4),
)

U = []
def add(h, pid, title, intro, body, prod, use, seo, meta, alt, nh=None, nutk=None, cayma=False, sor=None, paket=None, kol=None):
    assert len(seo) <= 45, (h, len(seo), seo)
    assert 100 <= len(meta) <= 160, (h, len(meta))
    for bad in ("hemen", "eşsiz", "kaçırma", "!", "şifa", "bağışıklık", "sağlığına", "faydalı", "prostat"):
        assert bad not in (intro + " ".join(body) + meta).lower(), (h, bad)
    html = p(intro) + "".join(p(x) for x in body)
    if paket: html += p(f"<strong>Paket:</strong> {paket}." + (f" Diğer ürünler için {kol}." if kol else ""))
    if cayma: html += CAYMA
    U.append(dict(handle=h, new_handle=nh, id=f"gid://shopify/Product/{pid}", title=title, html=html,
                  production=rt(prod), usage=rt(use), seo_title=seo, meta=meta, alt=alt,
                  nutrition=besin(N[nutk]) if nutk else None, sor=sor or []))

def pu(ad, hazir, kullanim, ozet):
    """Nasıl Hazırlanır / Nerede Kullanılır satırları"""
    return ([f"## {ad} Nasıl Hazırlanır?"] + hazir, [f"## {ad} Nerede Kullanılır?"] + kullanim + [ozet])

BH, CY, KY, KM = K("baharatlar", "Baharatlar"), K("caylar", "Çay, Bitki Çayı ve Kahve"), K("kuruyemisler", "Kuruyemişler"), K("kuru-meyveler", "Kuru Meyve Çeşitleri")
BK, SK, TT, YY = K("bakliyatlar", "Bakliyat"), K("sarkuteri", "Şarküteri"), K("yoresel-tatlilar", "Yöresel Tatlılar"), K("yoresel-yemekler", "Yöresel Yemekler")
G4 = "1 kg, 500 g, 250 g ve 100 g"; G3 = "1 kg, 500 g ve 250 g"; G2 = "1 kg ve 500 g"

# ================= BAHARAT ve OT =================
pr, us = pu("Beyaz Karabiber", ["Beyaz karabiber, olgunlaşan karabiber tanelerinin **dış kabuğu soyularak** kurutulmasıyla elde edilir. Kabuğu ayrıldığı için rengi açık, tadı siyah karabibere göre daha yumuşaktır."],
  ["### Açık Renkli Yemeklerde", "Beşamel sos, patates püresi ve kremalı çorbalarda yemeğin rengini koyulaştırmadan acılık verir.", "### Değirmende", "Tane hâlinde gönderilir; kullanmadan önce öğütülmesi önerilir."],
  "**Beyaz karabiber**, açık renkli yemeklerde siyah karabiberin yerine kullanılır.")
add("beyaz-karabiber", 10251323015468, "Beyaz Karabiber", "Beyaz karabiber, dış kabuğu soyulmuş karabiber tanesidir. Siyah karabibere göre <strong>daha yumuşak</strong> ve hafif topraksı bir tadı vardır.",
    ["Açık renkli sos, püre ve çorbalarda yemeğin görünüşünü değiştirmeden acılık katar. Siyahı için " + L("karabiber-tane", "Karabiber Tane") + "."],
    pr, us, "Beyaz Karabiber Tane", "Dış kabuğu soyulmuş beyaz karabiber tanesi. Beşamel, püre ve kremalı çorbalarda renk değiştirmeden acılık verir. 1 kg, 500 g, 250 g.",
    "Beyaz karabiber taneleri", nutk="beyazkb", paket=G3, kol=BH)
pr, us = pu("Kırmızı Karabiber", ["Kırmızı karabiber (pembe biber), olgunlaşmış meyvelerin **kurutulmasıyla** elde edilen pembe-kırmızı renkli tanelerdir. Tadı hafif tatlı ve meyvemsi, acılığı karabibere göre azdır."],
  ["### Süslemede", "Rengi sayesinde salata, balık ve peynir tabaklarının üstüne bütün ya da hafif ezilmiş olarak serpilir.", "### Karışımlarda", "Siyah, beyaz ve yeşil karabiberle karıştırılarak değirmende kullanılır."],
  "**Kırmızı karabiber**, tabaklara renk ve hafif meyvemsi bir tat katar.")
add("kirmizi-karabiber", 10251324784940, "Kırmızı Karabiber", "Kırmızı karabiber, pembe-kırmızı renkli, <strong>hafif tatlı ve meyvemsi</strong> tadı olan bir baharat tanesidir.",
    ["Daha çok süsleme ve renk için kullanılır. Diğer karabiberler: " + L("beyaz-karabiber", "Beyaz Karabiber") + ", " + L("yesil-karabiber", "Yeşil Karabiber") + "."],
    pr, us, "Kırmızı Karabiber (Pembe Biber) Tane", "Pembe-kırmızı renkli, hafif tatlı kırmızı karabiber tanesi. Salata, balık ve peynir tabaklarında renk için kullanılır. 1 kg-250 g.",
    "Kırmızı karabiber taneleri", paket=G3, kol=BH, sor=["Kırmızı Karabiber 'pembe biber' (pink pepper) mi, yoksa kırmızıya dönmüş gerçek karabiber mi?"])
pr, us = pu("Yeşil Karabiber", ["Yeşil karabiber, karabiber tanelerinin **olgunlaşmadan toplanıp** kurutulmasıyla elde edilir. Siyah karabibere göre daha taze ve hafif bir acılığı vardır."],
  ["### Soslarda", "Et ve tavuk soslarında, kremalı soslarda kullanılır.", "### Karışımlarda", "Diğer karabiberlerle karıştırılarak değirmende öğütülür."],
  "**Yeşil karabiber**, soslara hafif ve taze bir biber tadı verir.")
add("yesil-karabiber", 10251326652716, "Yeşil Karabiber", "Yeşil karabiber, olgunlaşmadan toplanan karabiber tanesidir. <strong>Hafif ve taze</strong> bir acılığı vardır.",
    ["Et, tavuk ve kremalı soslarda kullanılır. Siyahı için " + L("karabiber-tane", "Karabiber Tane") + "."],
    pr, us, "Yeşil Karabiber Tane", "Olgunlaşmadan toplanıp kurutulan yeşil karabiber tanesi. Et, tavuk ve kremalı soslara hafif acılık verir. 1 kg, 500 g, 250 g paket.",
    "Yeşil karabiber taneleri", nutk="karabiber", paket=G3, kol=BH)
pr, us = pu("Çemen Otu", ["Çemen otu (çemen tohumu), çemen bitkisinin **sarı renkli, sert tohumlarıdır**. Tohumlar kurutulup ayıklanarak tane hâlinde paketlenir."],
  ["### Çemende", "Öğütülüp kırmızı biber, sarımsak ve baharatlarla karıştırılarak pastırma çemeni yapılır.", "### Yemeklerde", "Az miktarda kavrulup öğütülerek köri karışımlarında ve sebze yemeklerinde kullanılır."],
  "**Çemen otu**, belirgin ve hafif acımsı kokusuyla az miktarda kullanılan bir baharattır.")
add("cemen-otu", 10251323179308, "Çemen Otu", "Çemen otu, çemen bitkisinin sarı renkli tohumudur. Pastırma çemeninin temel baharatıdır ve <strong>kendine özgü, hafif acımsı</strong> bir kokusu vardır.",
    ["Tane hâlinde gönderilir; kullanmadan önce öğütülür."],
    pr, us, "Çemen Otu Tohumu, Tane", "Pastırma çemeninin temel baharatı çemen otu tohumu, tane hâlinde. Öğütülüp çemen ve köri karışımlarında kullanılır. 1 kg-250 g paket.",
    "Çemen otu tohumları", nutk="cemen", paket=G3, kol=BH)
pr, us = pu("Isırgan Tohumu", ["Isırgan tohumu, ısırgan otunun çiçeklenmeden sonra oluşan **küçük tohumlarıdır**. Toplanan tohumlar kurutulup elenerek paketlenir."],
  ["### Kahvaltıda", "Yoğurt, yulaf ve salatanın üstüne serpilir.", "### Tariflerde", "Ekmek ve kraker hamuruna eklenebilir."],
  "**Isırgan tohumu**, kahvaltılıklara ve hamur işlerine eklenen küçük bir tohumdur.")
add("isirgan-tohumu", 10251324129580, "Isırgan Tohumu", "Isırgan tohumu, ısırgan otunun kurutulmuş <strong>küçük tohumlarıdır</strong>.",
    ["Yoğurt, yulaf ve salatanın üstüne serpilir ya da ekmek hamuruna eklenir."],
    pr, us, "Isırgan Tohumu", "Isırgan otunun kurutulmuş küçük tohumları. Yoğurt, yulaf ve salatanın üstüne serpilir, ekmek hamuruna eklenir. 1 kg, 500 g, 250 g.",
    "Isırgan tohumu", paket=G3, kol=BH)
pr, us = pu("Chia Tohumu", ["Chia tohumu, Orta Amerika kökenli *Salvia hispanica* bitkisinin **küçük, gri-siyah tohumlarıdır**. Sıvıyla bekletildiğinde çevresinde jelimsi bir tabaka oluşur."],
  ["### Puding ve Kahvaltıda", "Süt ya da yoğurtla birkaç saat bekletilerek chia puding yapılır; yulaf ve granolaya eklenir.", "### Tariflerde", "Ekmek, kek ve smoothie tariflerinde kullanılır."],
  "**Chia tohumu**, sıvıyla şişip jel kıvamı aldığı için puding ve kahvaltılıklarda kullanılır.")
add("chia-tohumu", 10251323244844, "Chia Tohumu", "Chia tohumu, sıvıyla bekletildiğinde <strong>jelimsi bir kıvam</strong> alan küçük, gri-siyah tohumlardır.",
    ["Süt ya da yoğurtla bekletilerek chia puding yapılır; yulaf, granola ve smoothie tariflerine eklenir."],
    pr, us, "Chia Tohumu", "Sıvıyla bekletildiğinde jel kıvamı alan chia tohumu. Chia puding, yulaf, granola ve smoothie tariflerinde kullanılır. 1 kg-250 g paket.",
    "Chia tohumu", nutk="chia", paket=G3, kol=BH)
pr, us = pu("Mahlep Tane", ["Mahlep, idris ağacı (*Prunus mahaleb*) meyvesinin **çekirdek içidir**. Çekirdekler kırılıp içleri ayrılır, kurutularak tane hâlinde paketlenir."],
  ["### Çörek ve Poğaçada", "Öğütülerek paskalya çöreği, açma, poğaça ve kurabiye hamuruna eklenir.", "### Taze Öğütme", "Tane hâlinde saklanıp kullanmadan hemen önce öğütüldüğünde kokusu daha belirgindir."],
  "**Mahlep**, çörek ve hamur işlerine kendine özgü kokusunu veren bir baharattır.")
add("mahlep-tane", 10251325243692, "Mahlep Tane", "Mahlep tane, idris ağacı meyvesinin <strong>çekirdek içidir</strong>. Çörek ve hamur işlerine kendine özgü kokusunu verir.",
    ["Tane hâlinde gönderilir; kullanmadan önce öğütülür. Öğütülmüş hâli için " + L("mahlep", "Mahlep") + "."],
    pr, us, "Mahlep Tane, Çörek Baharatı", "İdris ağacı çekirdeğinin içi, tane mahlep. Öğütülerek çörek, açma, poğaça ve kurabiye hamuruna eklenir. 1 kg, 500 g, 250 g.",
    "Tane mahlep", paket=G3, kol=BH)
pr, us = pu("Sarımsak Tozu", ["Sarımsak tozu, sarımsak dişlerinin soyulup **kurutulduktan sonra toz hâlinde öğütülmesiyle** elde edilir."],
  ["### Marinasyonda", "Et, tavuk ve sebze marinasyonlarında taze sarımsak yerine kullanılır.", "### Sos ve Çorbalarda", "Yoğurtlu soslara, çorbalara ve baharat karışımlarına eklenir."],
  "**Sarımsak tozu**, taze sarımsağın pratik ve uzun saklanan hâlidir.")
add("sarimsak-tozu", 10251325866284, "Sarımsak Tozu", "Sarımsak tozu, kurutulmuş sarımsağın <strong>toz hâlinde öğütülmüş</strong> şeklidir. Taze sarımsak soymadan sarımsak tadı verir.",
    ["Marinasyon, yoğurtlu sos, çorba ve baharat karışımlarında kullanılır. Soğan tozu için " + L("sogan-tozu", "Soğan Tozu") + "."],
    pr, us, "Sarımsak Tozu", "Kurutulup öğütülmüş sarımsak tozu. Marinasyon, yoğurtlu sos, çorba ve baharat karışımlarında taze sarımsak yerine kullanılır.",
    "Sarımsak tozu", nutk="sarimsak", paket=G3, kol=BH)
pr, us = pu("Soğan Tozu", ["Soğan tozu, kuru soğanın doğranıp **kurutulduktan sonra toz hâlinde öğütülmesiyle** elde edilir."],
  ["### Köfte ve Marinasyonda", "Köfte harcına, et ve tavuk marinasyonuna soğan doğramadan eklenir.", "### Sos ve Çorbalarda", "Soslara, çorbalara ve baharat karışımlarına katılır."],
  "**Soğan tozu**, yemeğe soğan tadını su bırakmadan verir.")
add("sogan-tozu", 10251326030124, "Soğan Tozu", "Soğan tozu, kurutulmuş soğanın <strong>toz hâlinde öğütülmüş</strong> şeklidir. Köfte harcına su bırakmadan soğan tadı verir.",
    ["Köfte, marinasyon, sos ve çorbalarda kullanılır. Sarımsak tozu için " + L("sarimsak-tozu", "Sarımsak Tozu") + "."],
    pr, us, "Soğan Tozu", "Kurutulup öğütülmüş soğan tozu. Köfte harcına, marinasyona, sos ve çorbalara soğan doğramadan ve su bırakmadan eklenir.",
    "Soğan tozu", nutk="sogan", paket=G3, kol=BH)
pr, us = pu("Üzüm Çekirdeği", ["Üzüm çekirdeği, üzümün içinden ayrılan **çekirdeklerin kurutulmasıyla** elde edilir."],
  ["### Kullanım", "[SOR] Ürünün nasıl kullanıldığını netleştirdikten sonra yazılacak."],
  "**Üzüm çekirdeği**, kurutulmuş tane hâlinde gönderilir.")
add("uzum-cekirdegi", 10251326357804, "Üzüm Çekirdeği", "Üzüm çekirdeği, üzümden ayrılıp <strong>kurutulmuş çekirdeklerdir</strong>.",
    ["Tane hâlinde gönderilir."],
    pr, us, "Üzüm Çekirdeği, Kurutulmuş Tane", "Üzümden ayrılıp kurutulmuş üzüm çekirdeği, tane hâlinde. 1 kg, 500 g ve 250 g paketlerde gönderilir. Baharat ve aktar ürünü.",
    "Kurutulmuş üzüm çekirdeği", paket=G3, kol=BH, sor=["Üzüm Çekirdeği tane mi, toz mu? Müşteri nasıl kullanıyor (çay, toz, kavurma)?"])
pr, us = pu("Tarçın Kabuk", ["Kabuk tarçın, tarçın ağacının **iç kabuğunun** soyulup kurutulmasıyla elde edilir. Kuruyan kabuk kendiliğinden rulo hâline gelir."],
  ["### Sıcak İçeceklerde", "Salep, sıcak şarap, ıhlamur ve süt gibi içeceklere çubuk hâlinde atılır.", "### Yemek ve Tatlıda", "Sütlaç, aşure, komposto ve etli pilavda pişirme sırasında kullanılıp sonra çıkarılır."],
  "**Kabuk tarçın**, toz tarçına göre kokusunu daha yavaş ve yumuşak verir.")
add("kabuk-tarcin", 10251324358956, "Tarçın Kabuk", "Kabuk tarçın, tarçın ağacının <strong>kurutulmuş iç kabuğudur</strong>. Çubuk hâlinde gönderilir.",
    ["Sıcak içeceklerde, sütlaç, aşure ve kompostoda pişirme sırasında kullanılır. Daha ince ve yumuşak kokulu Seylan tarçını için " + L("seylan-tarcini-kabuk", "Seylan Tarçını Kabuk") + ", toz hâli için " + L("tarcin-toz", "Tarçın Toz") + "."],
    pr, us, "Tarçın Kabuk, Çubuk Tarçın", "Tarçın ağacının kurutulmuş iç kabuğu, çubuk tarçın. Salep, sütlaç, aşure, komposto ve etli pilavda kullanılır. 1 kg-100 g paket.",
    "Çubuk kabuk tarçın", nutk="tarcin", paket=G4, kol=BH)
pr, us = pu("Seylan Tarçını Kabuk", ["Seylan tarçını (*Cinnamomum verum*), Sri Lanka'da yetişen tarçın ağacının **ince iç kabuğundan** yapılır. Kabuklar kat kat sarılarak ince, kolay kırılan çubuklar oluşturur."],
  ["### Tatlı ve İçeceklerde", "Sütlaç, salep, sıcak çikolata ve kahvede kullanılır.", "### Öğütmede", "İnce ve kırılgan olduğu için evde kolayca öğütülür."],
  "**Seylan tarçını**, kat kat ince kabuğu ve daha yumuşak kokusuyla sıradan kabuk tarçından ayrılır.")
add("kabuk-tarcin-2", 10251324391724, "Seylan Tarçını Kabuk", "Seylan tarçını, Sri Lanka'dan gelen <strong>özel bir tarçın çeşididir</strong>. Kabuğu ince ve kat kat, kokusu sıradan kabuk tarçına göre daha yumuşaktır.",
    ["Tatlılarda, sütlü içeceklerde ve kahvede kullanılır; ince olduğu için evde kolayca öğütülür. Sıradan kabuk tarçın için " + L("kabuk-tarcin", "Tarçın Kabuk") + "."],
    pr, us, "Seylan Tarçını Kabuk", "Sri Lanka'dan Seylan tarçını, ince ve kat kat kabuk. Kokusu yumuşaktır; sütlaç, salep ve kahvede kullanılır. 1 kg, 500 g, 250 g, 100 g.",
    "Seylan tarçını çubukları", nh="seylan-tarcini-kabuk", nutk="tarcin", paket=G4, kol=BH)
pr, us = pu("Kakule", ["Kakule, zencefilgiller ailesinden bir bitkinin **yeşil tohum kapsüllerinin** kurutulmasıyla elde edilir. Her kapsülün içinde küçük, siyah ve kokulu tohumlar bulunur."],
  ["### Kahvede", "Türk kahvesine ve Arap kahvesine bir iki tane ezilerek eklenir.", "### Tatlı ve Pilavda", "Sütlü tatlılarda, kurabiyede ve pilavda kullanılır."],
  "**Kakule**, güçlü kokusu nedeniyle az miktarda kullanılan bir baharattır.")
add("kakule", 10251324522796, "Kakule", "Kakule, içinde küçük siyah tohumlar bulunan <strong>yeşil baharat kapsülleridir</strong>. Güçlü ve ferah bir kokusu vardır.",
    ["Kahveye, sütlü tatlılara ve pilava eklenir. Kokusu güçlü olduğu için birkaç tane yeterlidir."],
    pr, us, "Kakule Tane (Yeşil Kakule)", "Yeşil kakule kapsülleri. Türk kahvesine, Arap kahvesine, sütlü tatlılara ve pilava ezilerek eklenir. 1 kg, 500 g, 250 g, 100 g paket.",
    "Yeşil kakule kapsülleri", nutk="kakule", paket=G4, kol=BH)
pr, us = pu("Mor Reyhan", ["Mor reyhan, fesleğenin **mor yapraklı** bir çeşididir. Yapraklar toplanıp gölgede kurutulur ve ayıklanarak paketlenir."],
  ["### Yemeklerde", "Domatesli yemeklere, salatalara ve soslara serpilir.", "### Şerbet ve Çayda", "Reyhan şerbeti ve bitki çayı yapımında kullanılır."],
  "**Mor reyhan**, Güneydoğu mutfağında hem yemekte hem şerbette kullanılan kokulu bir ottur.")
add("mor-reyhan", 10251325604140, "Mor Reyhan", "Mor reyhan, fesleğenin <strong>mor yapraklı</strong> bir çeşididir. Kurutulmuş yaprak hâlinde gönderilir.",
    ["Domatesli yemeklerde, salatada ve reyhan şerbetinde kullanılır. Çay için ayrılmış hâli " + L("mor-reyhan-cayi", "Mor Reyhan Çayı") + "."],
    pr, us, "Kuru Mor Reyhan Yaprağı", "Fesleğenin mor yapraklı çeşidi, kurutulmuş mor reyhan. Domatesli yemeklerde, salatada ve reyhan şerbetinde kullanılır. 1 kg-100 g.",
    "Kurutulmuş mor reyhan yaprakları", paket=G4, kol=BH)

# ================= BİTKİ ÇAYLARI =================
def cay(h, pid, title, intro, body, ad, hazir, demle, ozet, seo, meta, alt, **kw):
    pr, us = pu(ad, hazir, ["### Demleme", demle, "### Soğuk Olarak", "Demlendikten sonra soğutulup buzla içilebilir."], ozet)
    add(h, pid, title, intro, body, pr, us, seo, meta, alt, paket=G4, kol=CY, **kw)
cay("altin-otu", 10251322753324, "Altın Otu", "Altın otu, sarı çiçekli ölmez çiçek bitkisinin (<em>Helichrysum</em>) <strong>kurutulmuş çiçekleridir</strong>. Bitki çayı olarak demlenir.",
    ["Hafif ve otsu bir tadı vardır."], "Altın Otu", ["Altın otunun sarı çiçekleri **çiçeklenme döneminde** toplanır, gölgede kurutulur ve ayıklanarak paketlenir."],
    "Bir tatlı kaşığı altın otu, bir bardak sıcak suda 5-7 dakika demlenir.", "**Altın otu**, sarı çiçekleriyle bilinen bir bitki çayıdır.",
    "Altın Otu Çayı (Kurutulmuş Çiçek)", "Sarı çiçekli altın otunun kurutulmuş çiçekleri. Bitki çayı olarak 5-7 dakika demlenir. 1 kg, 500 g, 250 g ve 100 g paket.",
    "Kurutulmuş altın otu çiçekleri")
cay("hibiskus", 10251323834668, "Hibiskus", "Hibiskus, <em>Hibiscus sabdariffa</em> bitkisinin <strong>kurutulmuş kırmızı çiçek kaplarıdır</strong>. Demlendiğinde koyu kırmızı renkli, ekşimsi bir çay olur.",
    ["Sıcak ya da soğuk içilir."], "Hibiskus", ["Hibiskus bitkisinin etli çiçek kapları (kaliks) toplanır, **güneşte ya da gölgede kurutulur** ve ayıklanarak paketlenir."],
    "Bir tatlı kaşığı hibiskus, bir bardak sıcak suda 5 dakika demlenir.", "**Hibiskus çayı**, koyu kırmızı rengi ve ekşimsi tadıyla bilinir.",
    "Hibiskus Çayı, Kurutulmuş Çiçek", "Kurutulmuş hibiskus çiçek kapları. Demlendiğinde koyu kırmızı, ekşimsi bir çay olur; sıcak ya da soğuk içilir. 1 kg-100 g.",
    "Kurutulmuş hibiskus çiçekleri")
cay("lavanta", 10251325047084, "Lavanta", "Lavanta, <strong>kurutulmuş lavanta çiçekleridir</strong>. Bitki çayı olarak demlenir, kokusu belirgindir.",
    ["Çay olarak ya da tatlılarda az miktarda kullanılır."], "Lavanta", ["Lavanta başakları **çiçeklenme döneminde** toplanır, gölgede kurutulur ve çiçekleri saplarından ayrılarak paketlenir."],
    "Yarım tatlı kaşığı lavanta, bir bardak sıcak suda 3-5 dakika demlenir. Kokusu güçlü olduğu için az miktarla başlanır.", "**Lavanta**, güçlü kokulu bir bitki çayıdır.",
    "Lavanta Çiçeği, Kurutulmuş", "Kurutulmuş lavanta çiçekleri. Bitki çayı olarak 3-5 dakika demlenir; tatlılarda az miktarda kullanılır. 1 kg, 500 g, 250 g, 100 g.",
    "Kurutulmuş lavanta çiçekleri")
cay("mor-reyhan-cay", 10251325636908, "Mor Reyhan Çayı", "Mor reyhan çayı, mor yapraklı fesleğenin <strong>kurutulmuş yaprak ve çiçeklerinden</strong> hazırlanan bir bitki çayıdır.",
    ["Yemeklik hâli için " + L("mor-reyhan", "Mor Reyhan") + "."], "Mor Reyhan Çayı", ["Mor reyhanın yaprak ve çiçekli uçları toplanır, **gölgede kurutulur** ve çaya uygun şekilde ayıklanarak paketlenir."],
    "Bir tatlı kaşığı mor reyhan, bir bardak sıcak suda 5 dakika demlenir.", "**Mor reyhan çayı**, fesleğenin kokusunu taşıyan bir bitki çayıdır.",
    "Mor Reyhan Çayı", "Mor yapraklı fesleğenin kurutulmuş yaprak ve çiçekleri. Bitki çayı olarak 5 dakika demlenir. 1 kg, 500 g, 250 g ve 100 g paket.",
    "Kurutulmuş mor reyhan çayı", nh="mor-reyhan-cayi")
cay("kusburnu", 10251324981548, "Kuşburnu", "Kuşburnu, yabani gülün <strong>kurutulmuş kırmızı meyvesidir</strong>. Çay ve marmelat yapımında kullanılır.",
    ["Demlendiğinde turuncu-kırmızı renkli, hafif ekşi bir çay olur."], "Kuşburnu", ["Yabani gül meyveleri olgunlaşınca toplanır, **kurutulur** ve paketlenir."],
    "Bir yemek kaşığı kuşburnu hafifçe ezilir, bir bardak suda 10 dakika kaynatılıp demlenir.", "**Kuşburnu çayı**, hafif ekşi tadıyla kış aylarında sık içilen bir çaydır.",
    "Kuşburnu Kurusu, Çaylık", "Yabani gülün kurutulmuş meyvesi kuşburnu. Kaynatılarak hafif ekşi bir çay yapılır; marmelatta da kullanılır. 1 kg-100 g paket.",
    "Kurutulmuş kuşburnu meyveleri")

# ================= KURUYEMİŞ =================
FIS = K("antep-fistiklari", "Antep Fıstığı Çeşitleri")
pr, us = pu("File Badem", ["File badem, kabuğu soyulmuş badem içlerinin **ince dilimler hâlinde kesilmesiyle** hazırlanır."],
  ["### Tatlı ve Pastada", "Kek, pasta ve kurabiyelerin üstüne serpilir; fırında hafifçe kızarır.", "### Kahvaltı ve Salatada", "Yulaf, granola, yoğurt ve salataya eklenir."],
  "**File badem**, dilimli olduğu için süslemede ve tariflerde doğrudan kullanılır.")
add("file-badem", 10251323670828, "File Badem", "File badem, <strong>ince dilimlenmiş</strong> badem içidir. Pasta, kurabiye ve tatlıların üstünü süslemek için kullanılır.",
    ["Yulaf, granola ve salataya da eklenir. Bütün badem için " + L("bademici-cig-yerli-xl-1", "Bademiçi Çiğ Yerli XL") + "."],
    pr, us, "File Badem, Dilimlenmiş Badem", "İnce dilimlenmiş file badem. Pasta, kek ve kurabiye süslemede, yulaf, granola ve salatada kullanılır. 1 kg, 500 g, 250 g paket.",
    "Dilimlenmiş file badem", nutk="badem", paket=G3, kol=KY)
pr, us = pu("Makadamya Fındığı", ["Makadamya, Avustralya kökenli makadamya ağacının **sert kabuklu meyvesidir**. Kabuğu kırılarak çıkarılan içler paketlenir."],
  ["### Çerez Olarak", "Tek başına ya da kuruyemiş karışımlarında yenir.", "### Tatlılarda", "Kurabiye, brownie ve pastalarda kullanılır."],
  "**Makadamya**, yağlı ve yumuşak dokusuyla bilinen bir kuruyemiştir.")
add("makedemya-findigi", 10251325276460, "Makadamya Fındığı İçi", "Makadamya fındığı, <strong>yumuşak ve tereyağımsı</strong> dokusuyla bilinen bir kuruyemiştir. Kabuğu çıkarılmış iç olarak gönderilir.",
    ["Çerez olarak ya da kurabiye ve pastalarda kullanılır. Kabuklu hâli için " + L("makadamya-findigi-kabuklu", "Kabuklu Makadamya") + "."],
    pr, us, "Makadamya Fındığı İçi", "Kabuğu çıkarılmış makadamya fındığı içi. Yumuşak, tereyağımsı dokusuyla çerez olarak ve kurabiyelerde kullanılır. 1 kg-250 g.",
    "Makadamya fındığı içi", nh="makadamya-findigi", nutk="makadamya", paket=G3, kol=KY, sor=["Makadamya içi çiğ mi, kavrulmuş mu? Tuzlu mu?"])
pr, us = pu("Kabuklu Makadamya", ["Kabuklu makadamya, sert kabuğu üzerinde **çentik açılmış** olarak gönderilir; böylece kabuk evde kolayca açılır."],
  ["### Çerez Olarak", "Kabuğu açılarak taze taze yenir.", "### İkramda", "Kuruyemiş tabaklarında ve hediye kutularında kullanılır."],
  "**Kabuklu makadamya**, kabuğunda saklandığı için tazeliğini uzun süre korur.")
add("makedemya-findigi-kabuklu", 10251325341996, "Kabuklu Makadamya Fındığı", "Kabuklu makadamya, <strong>sert kabuğu içinde</strong> gönderilen makadamya fındığıdır.",
    ["Kabuk içinde olduğu için tazeliğini uzun süre korur. Kabuksuz hâli için " + L("makadamya-findigi", "Makadamya Fındığı İçi") + "."],
    pr, us, "Kabuklu Makadamya Fındığı", "Sert kabuğu içinde makadamya fındığı. Kabuğu açılarak taze yenir; ikram ve hediye tabaklarına uygundur. 1 kg, 500 g, 250 g paket.",
    "Kabuklu makadamya fındıkları", nh="makadamya-findigi-kabuklu", nutk="makadamya", paket=G3, kol=KY, sor=["Kabuklu makadamyanın kabuğunda çentik/yarık var mı?"])
pr, us = pu("Pikan Cevizi", ["Pikan cevizi, Kuzey Amerika kökenli pikan ağacının meyvesidir. **İnce kabuğu** kırılarak çıkarılan içler paketlenir."],
  ["### Tatlılarda", "Pikan turtası, kek, brownie ve kurabiyelerde kullanılır.", "### Çerez ve Salatada", "Tek başına ya da salatalarda ve kahvaltı tabaklarında yenir."],
  "**Pikan cevizi**, cevize göre daha tatlı ve yumuşak bir tada sahiptir.")
add("pikan-cevizi", 10251325735212, "Pikan Cevizi", "Pikan cevizi, cevize benzeyen ama <strong>daha tatlı ve yumuşak</strong> tadı olan bir kuruyemiştir.",
    ["Pikan turtasında, kek ve kurabiyede, salatada kullanılır. Ceviz içi için " + L("cevizici", "Ceviziçi Özel") + "."],
    pr, us, "Pikan Cevizi İçi", "Cevize göre daha tatlı ve yumuşak pikan cevizi içi. Pikan turtası, kek, kurabiye ve salatalarda kullanılır. 1 kg, 500 g, 250 g.",
    "Pikan cevizi içi", nutk="pikan", paket=G3, kol=KY)
pr, us = pu("Menengiç", ["Menengiç (çitlembik), Güneydoğu Anadolu'da yetişen yabani menengiç ağacının **küçük meyvesidir**. Meyveler toplanıp kurutularak paketlenir."],
  ["### Kahve Yapımında", "Kavrulup dövülerek menengiç kahvesi yapılır.", "### Çerez Olarak", "Kavrulmuş hâliyle çitlenerek yenir."],
  "**Menengiç**, Güneydoğu'nun kahve ve çerez olarak tüketilen yabani meyvesidir.")
add("menengic", 10251325374764, "Menengiç", "Menengiç (çitlembik), yabani menengiç ağacının <strong>küçük, kokulu meyvesidir</strong>. Kavrulup dövülerek menengiç kahvesi yapılır.",
    ["Kahve olarak hazır hâli için " + L("menengic-kahvesi", "Menengiç Kahvesi") + "."],
    pr, us, "Menengiç (Çitlembik) Tane", "Yabani menengiç ağacının küçük meyvesi çitlembik. Kavrulup dövülerek menengiç kahvesi yapılır, çerez olarak yenir. 1 kg-250 g.",
    "Menengiç taneleri", paket=G3, kol=KY, sor=["Menengiç çiğ mi, kavrulmuş mu gönderiliyor?"])
pr, us = pu("Kabak Çekirdeği İçi", ["Kabak çekirdeği içi, çekirdeklerin **kabuğu ayrılarak** çıkarılan yeşil içleridir."],
  ["### Kahvaltı ve Salatada", "Yoğurt, yulaf ve salatanın üstüne serpilir.", "### Ekmek ve Tariflerde", "Ekmek, kraker ve granola tariflerinde kullanılır."],
  "**Kabak çekirdeği içi**, kabuksuz olduğu için doğrudan tariflerde kullanılır.")
add("kabak-cekirdegi-ici", 10251324227884, "Kabak Çekirdeği İçi", "Kabak çekirdeği içi, <strong>kabuğu ayrılmış</strong> yeşil kabak çekirdeğidir.",
    ["Salataya, yulafa ve ekmek hamuruna eklenir. Kabuklu çekirdek için " + L("kabak-cekirdegi-cig", "Kabak Çekirdeği Çiğ") + "."],
    pr, us, "Kabak Çekirdeği İçi", "Kabuğu ayrılmış yeşil kabak çekirdeği içi. Salata, yoğurt, yulaf, granola ve ekmek tariflerinde kullanılır. 1 kg, 500 g, 250 g.",
    "Yeşil kabak çekirdeği içi", nutk="kabakic", paket=G3, kol=KY, sor=["Kabak çekirdeği içi çiğ mi, kavrulmuş mu?"])
pr, us = pu("Kırık Leblebi", ["Kırık leblebi, leblebi kavrulurken ve elenirken **ikiye ayrılan ya da kırılan** tanelerden oluşur. Tadı bütün leblebiyle aynıdır."],
  ["### Toz Leblebi ve Tatlıda", "Öğütülüp leblebi tozu yapılır; helva, kurabiye ve tatlılarda kullanılır.", "### Çerez Olarak", "Bütün leblebi gibi çerez olarak yenir."],
  "**Kırık leblebi**, öğütülecek tarifler için pratik ve uygun fiyatlı bir seçenektir.")
add("kirik-leblebi", 10251324719404, "Kırık Leblebi", "Kırık leblebi, kavurma ve eleme sırasında <strong>ikiye ayrılan leblebi taneleridir</strong>. Tadı bütün leblebiyle aynıdır.",
    ["Öğütülüp leblebi tozu yapmak ve tatlı tariflerinde kullanmak için uygundur. Bütün tane için " + L("leblebi-citir", "Leblebi Çıtır") + "."],
    pr, us, "Kırık Leblebi", "Kavurma sırasında ikiye ayrılan leblebi taneleri. Leblebi tozu, helva, kurabiye ve tatlı tarifleri için uygundur. 1 kg, 500 g, 250 g.",
    "Kırık leblebi taneleri", nutk="leblebi", paket=G3, kol=KY)
pr, us = pu("Kabak Çekirdeği Çiğ", ["Kabak çekirdeği **Nevşehir'den** getirilir. Çekirdekler ayıklanıp kavrulmadan, çiğ olarak paketlenir."],
  ["### Evde Kavurma", "Çiğ olduğu için evde istenen tuz ve kavrulma derecesinde kavrulabilir.", "### Tariflerde", "Ekmek ve granola tariflerinde kullanılır."],
  "**Çiğ kabak çekirdeği**, evde kavurmak isteyenler için uygundur.")
add("kabak-cekirdegi-cig", 9321742237996, "Kabak Çekirdeği Çiğ", "Kabak çekirdeği çiğ, <strong>Nevşehir'den</strong> getirilen, kavrulmamış kabuklu kabak çekirdeğidir. " + KATKI,
    ["Evde istenen tuz ve kavrulma derecesinde kavrulabilir. Kavrulmuş seçmesi için " + L("kabak-cekirdegi-super-secme", "Kabak Çekirdeği Süper Seçme") + "."],
    pr, us, "Çiğ Kabak Çekirdeği, Nevşehir", "Nevşehir'den kavrulmamış, kabuklu kabak çekirdeği. Evde istenen tuz ve kavrulma derecesinde kavrulabilir. 1 kg, 500 g, 250 g.",
    "Çiğ kabuklu kabak çekirdeği", nutk="kabak", paket=G3, kol=KY)
pr, us = pu("Kabak Çekirdeği Süper Seçme", ["Kabak çekirdeği **Nevşehir'den** getirilir. İri taneler seçilir ve **uygun ateşte kavrulur**. Tuzlu, tuzsuz ve çiğ seçenekleri vardır."],
  ["### Çerez Olarak", "Çay ve maç saatlerinde çitlenerek yenir.", "### İkramda", "Kuruyemiş tabaklarında sunulur."],
  "**Süper seçme kabak çekirdeği**, iri taneli seçilmiş bir çerezdir.")
add("kabak-cekirdek-super-secme-2", 9327274852652, "Kabak Çekirdeği Süper Seçme", "Kabak çekirdeği süper seçme, <strong>Nevşehir'den</strong> getirilen iri taneli kabak çekirdeğidir. Kavrulmuş tuzlu, kavrulmuş tuzsuz ve çiğ seçenekleri vardır. " + KATKI,
    ["Çiğ hâli için " + L("kabak-cekirdegi-cig", "Kabak Çekirdeği Çiğ") + "."],
    pr, us, "Kabak Çekirdeği Süper Seçme, Nevşehir", "Nevşehir'den iri taneli seçme kabak çekirdeği. Kavrulmuş tuzlu, kavrulmuş tuzsuz ve çiğ seçenekleri; 1 kg ve 500 g paket.",
    "Süper seçme kabak çekirdeği", nh="kabak-cekirdegi-super-secme", nutk="kabak", paket=G2, kol=KY)
pr, us = pu("Antep Fıstığı İçi Kırmızı", ["Kırmızı fıstık içi, **tam olgunlaşmış** Antep fıstıklarının kabuğu kırılarak çıkarılan içleridir. Olgun hasat edildiği için içinin rengi yeşilden çok sarı-kırmızıya döner."],
  ["### Tatlılarda", "Baklava, kadayıf ve kurabiye içinde kullanılır.", "### Çerez ve Kahvaltıda", "Tek başına ya da yoğurt ve granolaya eklenerek yenir."],
  "**Kırmızı fıstık içi**, olgun hasat edilmiş Antep fıstığının içidir.")
add("antep-fistik-ici-kirmizi", 9327273804076, "Antep Fıstık İçi Kırmızı", "Antep fıstık içi kırmızı, <strong>olgun hasat edilmiş</strong> Antep fıstıklarının kabuksuz içidir.",
    ["Tatlılarda ve çerez olarak kullanılır. Yeşil, erken hasat fıstık içi için " + L("antep-fistik-ici-gulic", "Antep Fıstık İçi Güliç") + ". Tüm çeşitler için " + FIS + "."],
    pr, us, "Antep Fıstığı İçi Kırmızı, Olgun Hasat", "Olgun hasat edilmiş Antep fıstıklarının kabuksuz içi. Baklava, kadayıf, kurabiye ve çerez olarak kullanılır. 1 kg, 500 g, 250 g.",
    "Kırmızı Antep fıstığı içi", nutk="fistikic", paket=G3, sor=["Kırmızı fıstık içinin tanımı doğru mu (olgun hasat, sarı-kırmızı iç)? Çiğ mi?"])
pr, us = pu("Fındık İçi Kavrulmuş Pikola", ["Pikola, **Giresun'da** yetişen küçük ve yuvarlak taneli bir fındık çeşididir. Fındık içleri **kavrularak** paketlenir."],
  ["### Çerez Olarak", "Kavrulmuş olduğu için doğrudan yenir.", "### Tatlılarda", "Kek, kurabiye, fındık ezmesi ve tatlılarda kullanılır."],
  "**Pikola fındık**, küçük ve yuvarlak tanesiyle bilinen bir Giresun fındığıdır.")
add("findikici-kavrulmus-pikola", 9327274754348, "Fındıkiçi Kavrulmuş Pikola", "Pikola, <strong>Giresun'da yetişen</strong> küçük ve yuvarlak taneli bir fındık çeşididir. Kavrulmuş iç olarak gönderilir. " + KATKI,
    ["Çiğ ve iri Giresun fındığı için " + L("findikici-giresun-cig", "Fındıkiçi Giresun Çiğ") + "."],
    pr, us, "Kavrulmuş Pikola Fındık İçi, Giresun", "Giresun'un küçük ve yuvarlak taneli pikola fındığı, kavrulmuş iç. Çerez olarak ve kek, kurabiye, tatlılarda kullanılır.",
    "Kavrulmuş pikola fındık içi", nutk="findik", paket=G3, kol=KY)

# ================= KURU MEYVE =================
pr, us = pu("İncir Naturel", ["İncirler **Aydın'ın Nazilli ilçesinin köylerinden** getirilir. Seçilen kuru incirler ahşap tabaklara **defne yapraklarıyla** dizilerek paketlenir."],
  ["### Kahvaltıda", "Peynir ve cevizle birlikte kahvaltı tabağında sunulur.", "### Tatlılarda", "İncir tatlısı ve kompostoda kullanılır."],
  "**Naturel incir**, defne yapraklı ahşap tabakta gönderilen kuru incirdir.")
add("incir-naturel", 9327277146412, "İncir Naturel", "İncir naturel, <strong>Aydın Nazilli'den</strong> gelen ve ahşap tabaklarda defne yapraklarıyla paketlenen kuru incirdir. " + KATKI,
    ["Kahvaltıda, incir tatlısında ve kompostoda kullanılır. İri çeşit için " + L("incir-duble", "İncir Duble") + "."],
    pr, us, "Kuru İncir Naturel, Nazilli", "Aydın Nazilli köylerinden kuru incir, ahşap tabakta defne yapraklarıyla paketlenir. Kahvaltıda ve incir tatlısında. 1 kg, 500 g.",
    "Ahşap tabakta naturel kuru incir", nutk="incir", paket=G2, kol=KM)
pr, us = pu("Kayısı Sarı Klasik", ["Kayısılar **Malatya bölgesinden** toplanır. Seçilen kayısılar kurutulur ve **kükürtle sarartma** işleminden geçirilir; bu işlem kayısının sarı rengini korur."],
  ["### Atıştırmalık Olarak", "Tek başına ya da kuruyemişle yenir.", "### Tatlı ve Kompostoda", "Kayısı tatlısı, komposto ve hoşafta kullanılır."],
  "**Sarı kayısı**, kükürtle sarartıldığı için parlak turuncu rengini korur.")
add("kayisi-sari-klasik", 9327277736236, "Kayısı Sarı Klasik", "Kayısı sarı klasik, <strong>Malatya</strong> kayısısının kükürtle sarartılmış kurusudur. Rengi parlak turuncudur.",
    ["Atıştırmalık olarak, kayısı tatlısında ve kompostoda kullanılır. Kükürtsüz, güneşte kurutulmuş kayısı için " + L("kayisi-gunkurusu", "Kayısı Günkurusu") + "."],
    pr, us, "Sarı Kayısı Kurusu, Malatya", "Malatya kayısısı, kurutulup kükürtle sarartılmış sarı kayısı. Atıştırmalık olarak, kayısı tatlısında ve kompostoda. 1 kg, 500 g.",
    "Sarı kuru kayısı", nutk="kayisi", paket=G2, kol=KM, sor=["Eski açıklamada hem 'kükürtle sarartma' hem 'katkı kullanmıyoruz' yazıyordu. Kükürt bir katkıdır; metinde yalnızca 'kükürtle sarartılır' yazdım. Doğru mu?"])
pr, us = pu("Çir Kayısı", ["Çir, kayısıların **çekirdeği çıkarılıp ikiye bölünerek** güneşte kurutulmuş hâlidir."],
  ["### Hoşaf ve Kompostoda", "Suda bekletilip kaynatılarak hoşaf yapılır.", "### Atıştırmalık Olarak", "Tek başına ya da kuruyemişle yenir."],
  "**Çir kayısı**, ikiye bölünüp kurutulmuş kayısıdır.")
add("cir-kayisi", 10251323343148, "Çir Kayısı", "Çir kayısı, çekirdeği çıkarılıp <strong>ikiye bölünerek kurutulmuş</strong> kayısıdır.",
    ["Hoşaf, komposto ve atıştırmalık olarak kullanılır. Bütün kuru kayısı için " + L("kayisi-gunkurusu", "Kayısı Günkurusu") + "."],
    pr, us, "Çir Kayısı Kurusu", "Çekirdeği çıkarılıp ikiye bölünerek kurutulmuş çir kayısı. Hoşaf, komposto ve atıştırmalık olarak kullanılır. 1 kg ve 500 g paket.",
    "Çir kayısı kurusu", nutk="kayisi", paket=G2, kol=KM, sor=["Çir kayısı güneşte mi kurutuluyor, kükürtlü mü?"])
pr, us = pu("Salkım Üzüm", ["Salkım üzüm, üzümlerin **salkımından ayrılmadan** kurutulmasıyla elde edilir."],
  ["### Çerez ve İkramda", "Salkım hâlinde çerez tabağında sunulur.", "### Hoşafta", "Taneleri ayrılarak hoşaf yapılır."],
  "**Salkım üzüm**, salkımıyla kurutulup gönderilen kuru üzümdür.")
add("uzum-salkim", 10254902722860, "Salkım Kuru Üzüm", "Salkım kuru üzüm, <strong>salkımından ayrılmadan kurutulmuş</strong> üzümdür.",
    ["Salkım hâlinde ikram tabağında sunulur. Diğer kuru üzümler için " + KM + "."],
    pr, us, "Salkım Kuru Üzüm", "Salkımından ayrılmadan kurutulmuş kuru üzüm. Salkım hâlinde ikram tabağında sunulur, hoşafta kullanılır. 1 kg ve 500 g paket.",
    "Salkım kuru üzüm", nutk="uzum", paket=G2, sor=["Salkım üzüm hangi üzüm çeşidi (çekirdekli/çekirdeksiz, renk)?"])

# ================= BAKLİYAT ve TAHIL =================
pr, us = pu("Bakla", ["Kuru bakla, olgunlaşan bakla tanelerinin **kurutulmasıyla** elde edilir."],
  ["### Fava", "Suda bekletilip haşlanarak ve zeytinyağıyla ezilerek fava yapılır.", "### Yemeklerde", "Kuru baklalı etli ve zeytinyağlı yemeklerde kullanılır."],
  "**Kuru bakla**, fava ve zeytinyağlıların temel malzemesidir.")
add("bakla", 10251322884396, "Kuru Bakla", "Kuru bakla, olgunlaşıp <strong>kurutulmuş bakla tanesidir</strong>. Fava ve zeytinyağlı yemeklerde kullanılır.",
    ["Pişirmeden önce bir gece suda bekletilmesi önerilir."],
    pr, us, "Kuru Bakla, Favalık", "Kurutulmuş bakla tanesi. Bir gece suda bekletilip haşlanarak fava ve zeytinyağlı yemekler yapılır. 1 kg paket.",
    "Kuru bakla taneleri", nutk="bakla", paket="1 kg", kol=BK)
pr, us = pu("Basmati Pirinç", ["Basmati, **uzun ve ince taneli**, kokulu bir pirinç çeşididir. Pişince taneleri uzar ve birbirine yapışmaz."],
  ["### Pilavda", "Tane tane pilav, biryani ve garnitürlerde kullanılır.", "### Pişirme", "Yıkanıp 20-30 dakika suda bekletildikten sonra pişirilmesi önerilir."],
  "**Basmati pirinç**, uzun taneli ve kokulu pilav için tercih edilir.")
add("basmati-pirinc", 10251322949932, "Basmati Pirinç", "Basmati pirinç, <strong>uzun ve ince taneli</strong>, kokulu bir pirinç çeşididir. Pişince taneleri birbirine yapışmaz.",
    ["Tane tane pilav ve biryani için uygundur. Yerli pirinç için " + L("pirinc-baldo-xl", "Pirinç Baldo Özel XL") + "."],
    pr, us, "Basmati Pirinç", "Uzun ve ince taneli, kokulu basmati pirinç. Pişince taneleri yapışmaz; tane tane pilav ve biryani için uygundur. 1 kg paket.",
    "Basmati pirinç taneleri", nutk="pirinc", paket="1 kg", kol=BK)
pr, us = pu("Kinoa", ["Kinoa, Güney Amerika kökenli bir bitkinin **küçük tohumlarıdır**. Tahıl gibi pişirilip kullanılır."],
  ["### Salatada", "Haşlanıp soğutulduktan sonra salatalarda kullanılır.", "### Pilav ve Garnitürde", "Bulgur ve pirinç yerine pilav ya da garnitür olarak pişirilir."],
  "**Kinoa**, haşlanıp salata ve pilavda kullanılan küçük tanelerdir.")
add("kinoa", 10251324653868, "Kinoa", "Kinoa, tahıl gibi pişirilen <strong>küçük tohumlardır</strong>. Salata ve pilavda kullanılır.",
    ["Pişirmeden önce soğuk suda iyice yıkanması önerilir."],
    pr, us, "Kinoa", "Tahıl gibi pişirilen kinoa tohumu. Haşlanıp salatalarda, bulgur ve pirinç yerine pilav ya da garnitür olarak kullanılır. 1 kg paket.",
    "Kinoa taneleri", nutk="kinoa", paket="1 kg", kol=BK)
pr, us = pu("Şehriyeli Bulgur", ["Şehriyeli bulgur, pilavlık bulgurun **kavrulmuş arpa şehriye** ile karıştırılmasıyla hazırlanır."],
  ["### Pilavda", "Tereyağında kavrulup suyla pişirilerek şehriyeli bulgur pilavı yapılır.", "### Yemek Yanında", "Etli ve sebzeli yemeklerin yanında sunulur."],
  "**Şehriyeli bulgur**, pilav için şehriyesi hazır karıştırılmış bulgurdur.")
add("sehriye-bulgur", 10251325899052, "Şehriyeli Bulgur", "Şehriyeli bulgur, pilavlık bulgurun <strong>şehriye ile hazır karıştırılmış</strong> hâlidir.",
    ["Tereyağında kavrulup pişirilerek pilav yapılır. Sade bulgur için " + L("bulgur-pilavlik-altin-iri", "Bulgur Pilavlık Altın İri") + "."],
    pr, us, "Şehriyeli Bulgur, Pilavlık", "Pilavlık bulgur ve şehriye hazır karışım. Tereyağında kavrulup pişirilerek şehriyeli bulgur pilavı yapılır. 1 kg ve 500 g paket.",
    "Şehriyeli bulgur", nh="sehriyeli-bulgur", paket=G2, kol=BK, sor=["Şehriyeli bulgurdaki şehriye kavrulmuş mu? Bulgur/şehriye oranı?"])
pr, us = pu("Buğday Hediklik", ["Hediklik buğday, **kabuğu soyulmamış bütün buğday** tanesidir. Haşlanarak hedik yapılır."],
  ["### Hedikte", "Bir gece suda bekletilip haşlanır; diş hediği ve hedik ikramlarında kullanılır.", "### Aşurede", "Aşure ve buğday salatasında kullanılır."],
  "**Hediklik buğday**, haşlanarak hedik ve aşure yapılan bütün buğdaydır.")
add("bugday-hediklik", 9321742729516, "Buğday Hediklik", "Buğday hediklik, haşlanarak <strong>hedik yapılan bütün buğday</strong> tanesidir. " + KATKI,
    ["Diş hediğinde, aşurede ve buğday salatasında kullanılır. Kabuğu soyulmuş aşurelik buğday için " + L("bugday-asurelik-dogme", "Buğday Aşurelik Döğme") + "."],
    pr, us, "Hediklik Buğday", "Haşlanarak hedik yapılan bütün buğday tanesi. Diş hediğinde, aşurede ve buğday salatasında kullanılır. 1 kg plastik torba.",
    "Hediklik bütün buğday", nutk="bugday", paket="1 kg", kol=BK)
pr, us = pu("Bulgur Pilavlık Kepekli Tam Buğday", ["Kepekli bulgur, buğdayın **kepeği ayrılmadan** haşlanıp kurutulması ve iri kırılmasıyla yapılır."],
  ["### Pilavda", "Pilav olarak pişirilir; rengi sarı bulgura göre daha koyudur.", "### Salatada", "Haşlanıp soğutularak salatalarda kullanılır."],
  "**Kepekli bulgur**, tam buğdaydan yapılan koyu renkli pilavlık bulgurdur.")
add("bulgur-pilavlik-kepekli-tam-bugday", 9321742991660, "Bulgur Pilavlık Kepekli Tam Buğday", "Kepekli tam buğday bulguru, <strong>kepeği ayrılmamış buğdaydan</strong> yapılan pilavlık bulgurdur. Rengi sarı bulgura göre daha koyudur. " + KATKI,
    ["Pilav ve salatada kullanılır. Sarı pilavlık bulgur için " + L("bulgur-pilavlik-altin-iri", "Bulgur Pilavlık Altın İri") + "."],
    pr, us, "Kepekli Tam Buğday Bulguru, Pilavlık", "Kepeği ayrılmamış tam buğdaydan pilavlık bulgur. Sarı bulgura göre koyu renklidir; pilav ve salatada kullanılır. 1 kg paket.",
    "Kepekli pilavlık bulgur", nutk="bulgur", paket="1 kg", kol=BK)

# ================= SALÇA, TUZ, SÜT TOZU =================
pr, us = pu("Sivri Biber Salçası", ["Sivri biber salçası, **sivri biberlerin** ayıklanıp ezilmesi ve koyulaştırılmasıyla yapılır."],
  ["### Yemeklerde", "Kıymalı yemeklere, sulu yemeklere ve soslara eklenir.", "### Kahvaltıda", "Zeytinyağıyla karıştırılarak kahvaltıda ekmeğe sürülür."],
  "**Sivri biber salçası**, sivri biberin kendine özgü tadını taşıyan bir salçadır.")
add("sivri-biber-salcasi", 10251325964588, "Sivri Biber Salçası", "Sivri biber salçası, <strong>sivri biberlerden</strong> yapılan bir biber salçasıdır.",
    ["Yemeklerde ve kahvaltıda kullanılır. Diğer salçalar için " + K("salcalar", "Salçalar") + "."],
    pr, us, "Sivri Biber Salçası", "Sivri biberlerden yapılan biber salçası. Kıymalı ve sulu yemeklerde, soslarda ve kahvaltıda kullanılır. 1 kg ve 500 g kutu.",
    "Sivri biber salçası", paket="1 kg ve 500 g gıdaya uygun plastik kutu", sor=["Sivri biber salçası acı mı, tatlı mı? Güneşte mi kurutuluyor?"])
pr, us = pu("Himalaya Tuzu İri", ["Himalaya tuzu, Pakistan'daki tuz madenlerinden çıkarılan **pembe renkli kaya tuzudur**. İri taneler hâlinde paketlenir."],
  ["### Değirmende", "İri taneli olduğu için tuz değirmeninde öğütülerek kullanılır.", "### Pişirmede", "Yemeklere, salamuraya ve turşuya eklenir."],
  "**İri Himalaya tuzu**, değirmende öğütülen pembe kaya tuzudur.")
add("himalaya-tuzu-iri", 10251323900204, "Himalaya Tuzu İri", "Himalaya tuzu iri, <strong>pembe renkli kaya tuzunun</strong> iri taneli hâlidir. Tuz değirmeninde öğütülerek kullanılır.",
    ["Toz hâli için " + L("himalaya-tuzu-toz", "Himalaya Tuzu Toz") + "."],
    pr, us, "Himalaya Tuzu İri, Pembe Kaya Tuzu", "İri taneli pembe Himalaya kaya tuzu. Tuz değirmeninde öğütülerek yemeklerde, salamura ve turşuda kullanılır. 1 kg-250 g.",
    "İri taneli pembe Himalaya tuzu", paket=G3, kol=BH)
pr, us = pu("Himalaya Tuzu Toz", ["Himalaya tuzu, Pakistan'daki tuz madenlerinden çıkarılan **pembe renkli kaya tuzudur**. İnce öğütülerek toz hâlinde paketlenir."],
  ["### Sofrada", "Tuzluktan doğrudan kullanılır.", "### Pişirmede", "Yemeklere, hamura ve salatalara eklenir."],
  "**Toz Himalaya tuzu**, sofrada doğrudan kullanılan ince pembe tuzdur.")
add("toz-himalaya-tuzu", 10251326259500, "Himalaya Tuzu Toz", "Himalaya tuzu toz, <strong>pembe renkli kaya tuzunun</strong> ince öğütülmüş hâlidir. Tuzluktan doğrudan kullanılır.",
    ["İri taneli hâli için " + L("himalaya-tuzu-iri", "Himalaya Tuzu İri") + "."],
    pr, us, "Himalaya Tuzu Toz, Pembe Kaya Tuzu", "İnce öğütülmüş pembe Himalaya kaya tuzu. Tuzluktan doğrudan sofrada, yemeklerde ve hamurda kullanılır. 1 kg, 500 g, 250 g.",
    "Toz pembe Himalaya tuzu", nh="himalaya-tuzu-toz", paket=G3, kol=BH)
pr, us = pu("Süt Tozu", ["Süt tozu, sütün suyunun **buharlaştırılarak** toz hâline getirilmesiyle elde edilir."],
  ["### Tatlı ve Hamurda", "Kek, kurabiye, ekmek ve sütlü tatlılarda kullanılır.", "### İçeceklerde", "Suyla karıştırılarak süt hâline getirilir."],
  "**Süt tozu**, uzun saklanabilen ve tariflerde pratik kullanılan bir süt ürünüdür.")
add("sut-tozu", 10251326062892, "Süt Tozu", "Süt tozu, suyu buharlaştırılarak <strong>toz hâline getirilmiş süttür</strong>. Pasta ve hamur tariflerinde kullanılır.",
    ["Kek, kurabiye, ekmek ve sütlü tatlılarda kullanılır."],
    pr, us, "Süt Tozu", "Suyu buharlaştırılarak toz hâline getirilmiş süt. Kek, kurabiye, ekmek ve sütlü tatlı tariflerinde kullanılır. 1 kg, 500 g, 250 g.",
    "Süt tozu", nutk="suttozu", paket=G3, sor=["Süt tozu tam yağlı mı, yağsız mı? (Besin değerini tam yağlıya göre yazdım.)"])

# ================= ŞEKERLEME ve HELVA =================
pr, us = pu("Leblebi Şekeri", ["Leblebi şekeri, leblebilerin **şeker şurubuyla kat kat kaplanmasıyla** yapılır."],
  ["### İkramda", "Bayram ve misafir ikramlarında sunulur.", "### Çerez Olarak", "Kuruyemiş tabaklarına eklenir."],
  "**Leblebi şekeri**, şekerle kaplanmış leblebidir.")
add("leblebi-sekeri", 10251325079852, "Leblebi Şekeri", "Leblebi şekeri, <strong>şekerle kaplanmış</strong> leblebidir. Bayram ve misafir ikramlarında sunulur.",
    ["Bademli hâli için " + L("badem-sekeri", "Badem Şekeri") + "."],
    pr, us, "Leblebi Şekeri", "Şeker şurubuyla kat kat kaplanmış leblebi şekeri. Bayram, misafir ikramı ve kuruyemiş tabakları için. 1 kg ve 500 g paket.",
    "Leblebi şekeri", paket=G2, kol=K("sekerleme", "Şekerleme"))
pr, us = pu("Kızamık Şekeri", ["Kızamık şekeri (lohusa şekeri), **kırmızı renkli, sert kalıp** şekerdir."],
  ["### Lohusa Şerbetinde", "Suda eritilerek geleneksel lohusa şerbeti yapılır.", "### İkramda", "Doğum ve lohusa ziyaretlerinde ikram edilir."],
  "**Kızamık şekeri**, lohusa şerbeti yapımında kullanılan geleneksel bir şekerdir.")
add("kizamik-sekeri", 9327285240108, "Kızamık Şekeri", "Kızamık şekeri, halk arasında <strong>lohusa şekeri</strong> olarak da bilinen kırmızı renkli, sert kalıp şekerdir.",
    ["Suda eritilerek geleneksel lohusa şerbeti yapılır."],
    pr, us, "Kızamık Şekeri (Lohusa Şekeri)", "Lohusa şekeri olarak da bilinen kırmızı, sert kalıp kızamık şekeri. Suda eritilerek geleneksel lohusa şerbeti yapılır. 1 kg, 500 g.",
    "Kırmızı kızamık şekeri", paket=G2, kol=K("sekerleme", "Şekerleme"), sor=["Kızamık şekerinin içinde baharat (karanfil, tarçın) var mı?"])
pr, us = pu("Yaprak Helva", ["[SOR] Yaprak helvanın içeriği ve yapılışı netleştirildikten sonra yazılacak."],
  ["### İkramda", "Çay ve kahve yanında sunulur."], "**Yaprak helva**, ince katlı bir helvadır.")
add("yaprak-helva", 10251326554412, "Yaprak Helva", "Yaprak helva, <strong>ince katlar hâlinde</strong> hazırlanan bir helvadır.",
    ["Çay ve kahve yanında ikram edilir. Leblebili hâli için " + L("leblebili-yaprak-helva", "Leblebili Yaprak Helva") + "."],
    pr, us, "Yaprak Helva", "İnce katlar hâlinde hazırlanan yaprak helva. Çay ve kahve yanında ikram edilir; leblebili çeşidi de vardır. 1 kg ve 500 g paket.",
    "Yaprak helva", paket=G2, kol=TT, sor=["Yaprak helva nedir: içinde ne var (şeker, susam, tahin, un)? Nasıl yapılıyor?"])
pr, us = pu("Leblebili Yaprak Helva", ["[SOR] Leblebili yaprak helvanın içeriği ve yapılışı netleştirildikten sonra yazılacak."],
  ["### İkramda", "Çay ve kahve yanında sunulur."], "**Leblebili yaprak helva**, leblebi katılmış yaprak helvadır.")
add("leblebili-yaprak-helva", 10251325145388, "Leblebili Yaprak Helva", "Leblebili yaprak helva, katları arasına <strong>leblebi</strong> katılmış yaprak helvadır.",
    ["Sade hâli için " + L("yaprak-helva", "Yaprak Helva") + "."],
    pr, us, "Leblebili Yaprak Helva", "Katları arasına leblebi katılmış yaprak helva. Çay ve kahve yanında ikram edilir. 1 kg ve 500 g paket. Gaziantep yöresel tatlısı.",
    "Leblebili yaprak helva", paket=G2, kol=TT, sor=["Leblebili yaprak helvanın içeriği? Leblebi tozu mu, tane mi?"])

# ================= BAL, KAHVE =================
pr, us = pu("Süzme Çiçek Balı", ["Çiçek balı, arıların çiçek nektarından yaptığı baldır. Petekten **süzülerek** kavanozlanır."],
  ["### Kahvaltıda", "Ekmeğe sürülür, tereyağı ve kaymakla yenir.", "### Tatlandırmada", "Yoğurda, çaya ve tatlı tariflerine eklenir."],
  "**Süzme çiçek balı**, kahvaltının ve tatlandırmanın temel ürünüdür.")
add("suzme-cicek-bali", 10251326128428, "Süzme Çiçek Balı", "Süzme çiçek balı, petekten <strong>süzülerek kavanozlanan</strong> çiçek balıdır.",
    ["Kahvaltıda ve tatlandırmada kullanılır. Çörek otlu bal için " + L("corek-otu-bali", "Çörek Otu Balı") + "."],
    pr, us, "Süzme Çiçek Balı", "Petekten süzülerek kavanozlanan çiçek balı. Kahvaltıda tereyağı ve kaymakla, yoğurt, çay ve tatlılarda kullanılır.",
    "Kavanozda süzme çiçek balı", nutk="bal", sor=["Çiçek balı nereden geliyor? Kavanoz kaç gram?"])
pr, us = pu("Çörek Otu Balı", ["[SOR] Çörek otu balının bal ile çörek otu karışımı mı, yoksa çörek otu çiçeğinden yapılan bal mı olduğu netleştirildikten sonra yazılacak."],
  ["### Kahvaltıda", "Ekmeğe sürülerek ya da kaşıkla yenir."], "**Çörek otu balı**, kahvaltılık bir baldır.")
add("corek-otu-bali", 10251323441452, "Çörek Otu Balı", "Çörek otu balı, <strong>çörek otu</strong> ile hazırlanan kahvaltılık bir baldır.",
    ["Kahvaltıda ekmeğe sürülerek yenir. Sade bal için " + L("suzme-cicek-bali", "Süzme Çiçek Balı") + "."],
    pr, us, "Çörek Otu Balı", "Çörek otu ile hazırlanan kahvaltılık bal. Kahvaltıda ekmeğe sürülerek ya da kaşıkla yenir. Kavanozda gönderilir.",
    "Kavanozda çörek otu balı", sor=["Çörek otu balı: bal + çörek otu karışımı mı, çörek otu çiçeği balı mı? Kavanoz kaç gram?"])
pr, us = pu("Menengiç Kahvesi", ["Menengiç kahvesi, menengiç (çitlembik) meyvelerinin **kavrulup dövülmesiyle** hazırlanır. Kafein içermez."],
  ["### Pişirme", "Bir tatlı kaşığı menengiç kahvesi bir fincan sütle cezvede kısık ateşte karıştırılarak pişirilir.", "### İkramda", "Türk kahvesi gibi lokum ya da kurabiyeyle sunulur."],
  "**Menengiç kahvesi**, Güneydoğu'da sütle pişirilerek içilen kafeinsiz bir kahvedir.")
add("menengic-kahvesi", 10251325440300, "Menengiç Kahvesi", "Menengiç kahvesi, kavrulup dövülmüş menengiç (çitlembik) meyvesinden yapılan <strong>kafeinsiz</strong> bir kahvedir. Sütle pişirilir.",
    ["Türk kahvesi için " + L("turk-kahvesi", "Türk Kahvesi") + ", menengiç tanesi için " + L("menengic", "Menengiç") + "."],
    pr, us, "Menengiç Kahvesi (Çitlembik Kahvesi)", "Kavrulup dövülmüş menengiçten kafeinsiz menengiç kahvesi. Cezvede sütle pişirilir, lokum ya da kurabiyeyle sunulur.",
    "Menengiç kahvesi", kol=CY, sor=["Menengiç kahvesi toz mu, ezme (macun) mu? Paket gramajı?"])
pr, us = pu("Menengiç Kahvesi Sıvı", ["[SOR] Sıvı menengiç kahvesinin ezme mi, içime hazır sıvı mı olduğu netleştirildikten sonra yazılacak."],
  ["### Pişirme", "Sütle karıştırılarak ısıtılır."], "**Sıvı menengiç kahvesi**, pratik hazırlanan menengiç kahvesidir.")
add("menengic-kahvesi-sivi", 10251325505836, "Menengiç Kahvesi Sıvı", "Sıvı menengiç kahvesi, <strong>sütle karıştırılarak</strong> hazırlanan pratik bir menengiç kahvesidir.",
    ["Toz hâli için " + L("menengic-kahvesi", "Menengiç Kahvesi") + "."],
    pr, us, "Menengiç Kahvesi Sıvı", "Sütle karıştırılarak hazırlanan pratik sıvı menengiç kahvesi. Kafein içermez; cezvede ya da süt ısıtıcısında hazırlanır.",
    "Sıvı menengiç kahvesi", kol=CY, sor=["Sıvı menengiç kahvesi ezme mi, içime hazır sıvı mı? Kavanoz/şişe kaç gram?"])
pr, us = pu("Türk Çayı Mayıs Özel Hasat", ["Mayıs hasadı çay, Doğu Karadeniz'de yılın **ilk sürgünlerinden** toplanan yapraklardan yapılır."],
  ["### Demleme", "Demliğe kişi başı bir tatlı kaşığı çay konur, kaynar suyla 15-20 dakika demlenir.", "### Kahvaltı ve İkramda", "Kahvaltıda ve gün boyu ince belli bardakta içilir."],
  "**Mayıs hasadı çay**, yılın ilk sürgünlerinden yapılan Türk çayıdır.")
add("turk-cayi-mayis-ozel-hasat-500-gr", 9327281307948, "Türk Çayı Mayıs Özel Hasat", "Türk çayı mayıs özel hasat, Doğu Karadeniz'de <strong>yılın ilk sürgünlerinden</strong> toplanan yapraklardan yapılan siyah çaydır.",
    ["Seylan çayları için " + L("seylan-cayi-klasik-kacak", "Seylan Çayı Klasik") + "."],
    pr, us, "Türk Çayı Mayıs Hasadı, 500 g", "Doğu Karadeniz'de yılın ilk sürgünlerinden mayıs hasadı Türk çayı. Demlikte 15-20 dakika demlenir. 500 g paket.",
    "Mayıs hasadı Türk çayı", paket="500 g", kol=CY)

# ================= HAZIR YEMEK ve PEYNİR =================
pr, us = pu("Lorlu Börek", ["Lorlu börek, yufka katları arasına **lor peyniri** konarak fırında pişirilir."],
  ["### Kahvaltıda", "Fırında ya da tavada ısıtılarak kahvaltıda sunulur.", "### Çay Saatinde", "Çay yanında ikram edilir."],
  "**Lorlu börek**, lor peynirli bir Antep böreğidir.")
add("lorlu-borek", 10251325210924, "Lorlu Börek", "Lorlu börek, katları arasına <strong>lor peyniri</strong> konan bir böreğidir. 20 adetlik paketlerde gönderilir.",
    ["Isıtılarak kahvaltıda ve çay saatinde sunulur. Diğer börekler için " + YY + "."],
    pr, us, "Lorlu Börek, 20 Adet", "Yufka katları arasına lor peyniri konan lorlu börek, 20 adetlik paket. Fırında ya da tavada ısıtılarak kahvaltıda sunulur.",
    "Lorlu börek", paket="Paket (20 adet)", cayma=True, sor=["Lorlu börek taze pişirilip soğuk mu gönderiliyor? Dondurulmuş mu? Diğer börekler gibi VIP kargo şartı var mı?"])
pr, us = pu("Fıstıklı Pide", ["Fıstıklı pide, hamurun içine **Antep fıstığı ve şeker** konarak fırında pişirilen tatlı bir Antep pidesidir."],
  ["### Kahvaltıda", "Isıtılarak çay ile sunulur.", "### Tatlı Yerine", "Yemek sonrası tatlı olarak ikram edilir."],
  "**Fıstıklı pide**, tatlı ve tuzlu dengesiyle bilinen bir Antep pidesidir.")
add("fistikli-pide", 10251323736364, "Fıstıklı Pide", "Fıstıklı pide, içine <strong>Antep fıstığı ve şeker</strong> konarak pişirilen tatlı bir Antep pidesidir.",
    ["Isıtılarak kahvaltıda ya da tatlı olarak sunulur."],
    pr, us, "Antep Fıstıklı Pide, Şekerli", "Antep fıstığı ve şekerle pişirilen tatlı Antep usulü fıstıklı pide. Isıtılarak kahvaltıda ya da tatlı olarak sunulur.",
    "Antep fıstıklı şekerli pide", cayma=True, kol=YY, sor=["Fıstıklı pidede peynir var mı? Kaç adet/paket? Taze mi, dondurulmuş mu?"])
pr, us = pu("Ekşili Köfteli Çorba", ["Ekşili köfteli çorba, bulgur ve kıymayla yapılan **küçük köftelerin** nohutla birlikte ekşili suda pişirildiği bir Antep yemeğidir."],
  ["### Pişirme", "[SOR] Ürünün nasıl gönderildiği netleştirildikten sonra yazılacak.", "### Sunum", "Üzerine nane ve pul biberli yağ gezdirilerek sıcak servis edilir."],
  "**Ekşili köfteli çorba**, Gaziantep mutfağının köfteli, ekşili bir yemeğidir.")
add("eksili-kofteli-corba", 10251323539756, "Ekşili Köfteli Çorba", "Ekşili köfteli çorba, bulgurlu <strong>küçük köftelerin</strong> nohutla ekşili suda pişirildiği bir Gaziantep yemeğidir.",
    ["Tarif için " + '<a href="/blogs/antep-yemekleri-tarifleri">Antep yemekleri tarifleri</a>' + " sayfamıza bakabilirsiniz."],
    pr, us, "Ekşili Köfteli Çorba, Antep Usulü", "Bulgurlu küçük köftelerin nohutla ekşili suda pişirildiği Antep usulü ekşili köfteli çorba. Gaziantep mutfağından.",
    "Ekşili köfteli çorba", cayma=True, kol=YY, sor=["Ekşili köfteli çorba nasıl gönderiliyor: pişmiş çorba mı, kuru köfte mi? Ne kadar/kaç kişilik?"])
pr, us = pu("Öcce", ["Öcce, maydanoz, taze soğan ve yumurtayla hazırlanan harcın **kızgın yağda kızartılmasıyla** yapılan bir Antep mücveridir. 25 adetlik kutularda gönderilir."],
  ["### Kahvaltıda", "Isıtılarak kahvaltıda ve çay yanında sunulur.", "### Meze Olarak", "Yoğurtla birlikte meze tabağında sunulur."],
  "**Öcce**, otlu bir Antep mücveridir.")
add("occe-mucver-kizartma", 9321745842476, "Öcce Mücver Kızartma", "Öcce, maydanoz ve taze soğanla hazırlanan, <strong>kızartılarak pişirilen</strong> bir Antep mücveridir. 25 adetlik kutuda gönderilir.",
    ["Isıtılarak kahvaltıda ya da yoğurtla meze olarak sunulur. Diğer yöresel yemekler için " + YY + "."],
    pr, us, "Antep Öccesi, Mücver Kızartma 25 Adet", "Maydanoz ve taze soğanla hazırlanıp kızartılan Antep öccesi, 25 adetlik kutu. Kahvaltıda ve yoğurtla meze olarak sunulur.",
    "Antep öccesi mücver kızartma", paket="Plastik kutu (25 adet)", cayma=True, sor=["Öccenin içinde un ve yumurta var mı (alerjen için)? Taze mi, dondurulmuş mu?"])
pr, us = pu("Dil Peyniri", ["Dil peyniri, **gerçek peynir mayası (şirden mayası)** ile mayalanan sütten yapılır. Haşlanan peynir hamuru çekilerek lif lif ayrılan bir yapı kazanır. İçinde süt, maya ve az miktarda kaya tuzu bulunur."],
  ["### Kahvaltıda", "Lif lif ayrılarak kahvaltı tabağında sunulur.", "### Pişirmede", "Tost, pide, börek ve gözlemede eriyerek uzar."],
  "**Dil peyniri**, lif lif ayrılan ve ısıtınca uzayan bir peynirdir.")
add("dil-peyniri", 10251323506988, "Dil Peyniri", "Dil peyniri, <strong>şirden mayasıyla</strong> mayalanan ve lif lif ayrılan bir peynirdir. İçinde süt, şirden mayası ve az miktarda kaya tuzu bulunur.",
    ["Kahvaltıda, tost ve börekte kullanılır. Diğer peynirler için " + K("peynir-zeytin-1", "Peynir ve Zeytin") + "."],
    pr, us, "Dil Peyniri, Şirden Mayalı", "Şirden mayasıyla mayalanan, lif lif ayrılan dil peyniri. Süt, şirden mayası ve kaya tuzu. Kahvaltıda, tost ve börekte kullanılır.",
    "Lif lif dil peyniri", paket=G2, cayma=True, sor=["Dil peyniri inek sütünden mi? Vakumlu mu gönderiliyor?"])
pr, us = pu("Havuçlu Turşu", ["Havuçlu turşu, havuçların doğranıp **tuzlu suda (salamura)** bekletilmesiyle yapılır."],
  ["### Yemek Yanında", "Kebap, pilav ve etli yemeklerin yanında sunulur.", "### Turşu Suyu", "Suyu ayrıca içilebilir."],
  "**Havuçlu turşu**, çıtır havuçlarla yapılan bir turşudur.")
add("havuclu-tursu", 10251323769132, "Havuçlu Turşu", "Havuçlu turşu, <strong>salamurada bekletilmiş</strong> çıtır havuç turşusudur.",
    ["Kebap ve etli yemeklerin yanında sunulur. Antep turşuları için " + K("tursu", "Turşu") + "."],
    pr, us, "Havuçlu Turşu", "Salamurada bekletilmiş çıtır havuç turşusu. Kebap, pilav ve etli yemeklerin yanında sunulur. 4,5 L ve 1,5 L pet ambalaj.",
    "Havuçlu turşu", paket="Plastik pet (4,5 L ve 1,5 L)", sor=["Havuçlu turşuda havuçtan başka sebze var mı (lahana, sarımsak)? Pet boyutları doğru mu?"])

# ================= DİĞER =================
pr, us = pu("Mini Biber", ["[SOR] Mini biberin ne olduğu (dolmalık kuru biber mi, süs biberi mi) netleştirildikten sonra yazılacak."],
  ["### Kullanım", "[SOR]"], "**Mini biber**, küçük boy kurutulmuş biberdir.")
add("mini-biber", 10251325538604, "Mini Biber", "Mini biber, <strong>küçük boy</strong> kurutulmuş biberdir.",
    ["Kurutulmuş sebzeler için " + K("kuruluklar-ve-kurutulmus-sebzeler", "Kuruluklar") + "."],
    pr, us, "Mini Biber Kurusu", "Küçük boy kurutulmuş mini biber. Kurutulmuş sebzeler arasında yer alır; yemeklerde ve dolmalarda kullanılır.",
    "Kurutulmuş mini biber", sor=["Mini biber nedir: dolmalık mini kuru biber mi, acı süs biberi mi? Gramaj/ip?"])
pr, us = pu("Asma Yaprağı", ["Asma yaprağı, genç asma yapraklarının toplanıp **salamurada** saklanmasıyla hazırlanır."],
  ["### Sarmada", "Yıkanıp tuzu alındıktan sonra zeytinyağlı ve etli sarma yapılır.", "### Yemeklerde", "Antep usulü yaprak sarmasında kullanılır."],
  "**Asma yaprağı**, sarmanın temel malzemesidir.")
add("yaprak", 10251326488876, "Asma Yaprağı", "Asma yaprağı, <strong>sarma yapmak için</strong> hazırlanmış genç asma yapraklarıdır.",
    ["Yıkanıp tuzu alındıktan sonra zeytinyağlı ve etli sarmada kullanılır. Hazır sarma için " + L("zeytinyagli-sarma", "Zeytinyağlı Sarma") + "."],
    pr, us, "Asma Yaprağı, Sarmalık", "Sarmalık genç asma yaprağı. Yıkanıp tuzu alındıktan sonra zeytinyağlı ve etli sarma, Antep usulü yaprak sarması yapılır.",
    "Sarmalık asma yaprağı", nh="asma-yapragi", sor=["Asma yaprağı salamura mı, kuru mu? Kavanoz/paket kaç gram?"])
pr, us = pu("Antep Fıstık Kıracağı", ["Antep fıstık kıracağı, kabuğu açılmamış (çıtlamamış) Antep fıstıklarını kırmak için kullanılan **pirinç döküm** bir el aletidir."],
  ["### Kullanım", "Fıstık aletin ağzına yerleştirilip sıkılarak kabuk açılır.", "### Mutfakta", "Fındık ve badem gibi sert kabukları kırmak için de kullanılabilir."],
  "**Fıstık kıracağı**, çıtlamamış fıstıkları açmak için kullanılır.")
add("antep-fistik-kiracagi-sari-dokme", 9327273050412, "Antep Fıstık Kıracağı (Sarı Dökme)", "Antep fıstık kıracağı, kabuğu açılmamış fıstıkları kırmak için kullanılan <strong>pirinç döküm</strong> bir el aletidir.",
    ["Antep fıstıkları için " + FIS + "."],
    pr, us, "Antep Fıstık Kıracağı, Pirinç Döküm", "Kabuğu açılmamış Antep fıstıklarını kırmak için pirinç döküm fıstık kıracağı. Fındık ve badem kabuğunda da kullanılır.",
    "Pirinç döküm Antep fıstık kıracağı", paket="1 adet", sor=["Fıstık kıracağı pirinç (sarı) döküm mü, malzemesi ne?"])

# ================= ÇIKTI =================
assert len(U) == 62, len(U)
assert len({u["seo_title"] for u in U}) == 62
if __name__ == "__main__":
    json.dump(U, open(d / "taslak-metinler-2026-11-27.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md = ["# 62 taslak ürün: ad, adres ve metinler (2026-11-27)\n\nTümü taslak kalır. [SOR] işaretli maddeler sana sorulacak bilgilerdir.\n"]
    for u in U:
        prod = json.loads(u["production"]); use = json.loads(u["usage"])
        txt = lambda r: "\n".join(("**" if c["type"] == "heading" else "") + "".join(x.get("value", "") for x in c["children"]) + ("**" if c["type"] == "heading" else "") for c in r["children"])
        md.append(f"\n## {u['title']}\n\n`/products/{u['new_handle'] or u['handle']}`" + (f" (eski adres: {u['handle']})" if u["new_handle"] else "") +
                  f"\n\n**SEO başlığı:** {u['seo_title']} – Almacı Pazarı\n\n**Google açıklaması ({len(u['meta'])} kr):** {u['meta']}\n\n**Görsel alt metni:** {u['alt']}\n\n"
                  f"**Besin değeri:** {'var (genel kaynak)' if u['nutrition'] else 'yok'}\n\n" +
                  ("".join(f"> **SORU:** {s}\n>\n" for s in u["sor"]) + "\n" if u["sor"] else "") +
                  f"**Açıklama:**\n\n```html\n{u['html']}\n```\n\n**Nasıl Hazırlanır:**\n\n{txt(prod)}\n\n**Nerede Kullanılır:**\n\n{txt(use)}\n")
    (d / "taslak-metinler-taslak-2026-11-27.md").write_text("".join(md), encoding="utf-8")
    print("ok", len(U), "soru:", sum(len(u["sor"]) for u in U))
