# Mükerrer taslaklardan ayrı ürüne dönüşen 9 ürünün metinleri (2026-11-30).
# Kaynak bilgiler: kullanıcı cevapları (30.11), aktif kardeş ürün açıklamaları, fotoğraflar. Besin: USDA ortalamaları.
# Çıktı: mukerrer-metinler-2026-11-30.json (uygulama), mukerrer-metinler-taslak-2026-11-30.md (onay).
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
SIPARIS = ("<p><strong>Sipariş notları:</strong></p><ul>"
  "<li>Taze pişirip soğuduktan sonra gönderiyoruz. <strong>Dondurulmuş ürün gönderimi yapmıyoruz.</strong></li>"
  "<li>Siparişlerin zamanında ulaşması için lütfen \"VIP KARGO\" seçeneğini tercih edin. Yurtiçi Kargo seçeneğiyle verilen siparişler <strong>kabul edilmemektedir</strong>.</li>"
  "<li>VIP KARGO ile ertesi gün teslim kampanyası bu ürün için <strong>geçerli değildir</strong>.</li>"
  "<li>Siparişlerin hazırlanma süresi 2-3 gündür. Yemek organizasyonunuz varsa net tarih için bizimle iletişime geçin. "
  "Hazırlık süreci nedeniyle çok nadir durumlarda sipariş iptal hakkımızı saklı tutuyoruz.</li>"
  "<li>Bilgi için: <strong>+90 532 650 80 90</strong></li></ul>")
SALCA_NOT = ("<p><strong>Saklama:</strong> Salçayı çok az tuzla hazırladığımız için açtıktan sonra buzdolabında saklayın. "
             "Kuru ve metal olmayan bir kaşık kullanın. Kullandıktan sonra yüzeye biraz zeytinyağı gezdirmek havayla teması keser.</p>")
ZEYTIN_NOT = ("<p><strong>Not:</strong> Zeytinler kendi acı suyunda gönderilir. Daha hafif bir tat için suyu süzüp zeytinleri "
              "birkaç kez temiz suda bekletebilir, suyunu değiştirebilirsiniz.</p>")

def nut(kcal, fat, sat, na, carb, fib, sug, prot, chol=0):
    g = lambda v, base: f"%{round(v / base * 100)}"
    return [("Enerji", f"{kcal} kcal"), ("Toplam Yağ", f"{fat} g — {g(fat, 70)}"), ("Doymuş Yağ", f"{sat} g — {g(sat, 20)}"),
            ("Trans Yağ", "0 g"), ("Kolesterol", f"{chol} mg — {g(chol, 300)}"), ("Sodyum", f"{na} mg — {g(na, 2300)}"),
            ("Toplam Karbonhidrat", f"{carb} g — {g(carb, 275)}"), ("Lif", f"{fib} g — {g(fib, 28)}"),
            ("Toplam Şeker", f"{sug} g"), ("Protein", f"{prot} g")]
N = dict(  # 100 g, USDA ortalamaları
 medjul=nut(277, 0.2, 0.0, 1, 75.0, 6.7, 66.5, 1.8), hurma=nut(282, 0.4, 0.0, 2, 75.0, 8.0, 63.4, 2.5),
 aycig=nut(584, 51.5, 4.5, 9, 20.0, 8.6, 2.6, 20.8), aytuzlu=nut(582, 49.8, 5.2, 410, 24.1, 11.1, 2.7, 19.3),
 badem=nut(579, 49.9, 3.8, 1, 21.6, 12.5, 4.4, 21.2), zeytin=nut(145, 15.3, 2.0, 1556, 3.8, 3.3, 0.5, 1.0),
)

U = []
def add(pid, title, intro, body, prod, use, seo, meta, alt, media, nutk=None, extra="", paket=None, kol=None, cayma=False, sor=None):
    assert len(seo) <= 45, (title, len(seo), seo)
    assert 100 <= len(meta) <= 160, (title, len(meta))
    for bad in ("hemen", "eşsiz", "kaçırma", "!", "şifa", "bağışıklık", "sağlığına", "faydalı", "enerji dolu"):
        assert bad not in (intro + " ".join(body) + meta).lower(), (title, bad)
    html = p(intro) + "".join(p(x) for x in body) + extra
    if paket: html += p(f"<strong>Paket:</strong> {paket}." + (f" Diğer ürünler için {kol}." if kol else ""))
    if cayma: html += CAYMA
    U.append(dict(id=f"gid://shopify/Product/{pid}", title=title, html=html, production=rt(prod), usage=rt(use),
                  seo_title=seo, meta=meta, alt=alt, media=[f"gid://shopify/MediaImage/{x}" for x in media],
                  nutrition=besin(N[nutk]) if nutk else None, sor=sor or [],
                  _prod=prod, _use=use))

def pu(ad, hazir, kullanim, ozet):
    return ([f"## {ad} Nasıl Hazırlanır?"] + hazir, [f"## {ad} Nerede Kullanılır?"] + kullanim + [ozet])

KY, KM, SL = K("kuruyemisler", "Kuruyemişler"), K("kuru-meyveler", "Kuru Meyve Çeşitleri"), K("salcalar", "Salçalar")
G3, G2 = "1 kg, 500 g ve 250 g", "1 kg ve 500 g"

# ---------- Lahmacun ----------
pr, us = pu("Nar Ekşili Soğanlı Lahmacun",
  ["İnce açılan hamurun üzerine **kuzu kıyması**, **soğan ve nar ekşisiyle** hazırlanan harç yayılır ve lahmacunlar fırında pişirilir. Taze pişirip soğuduktan sonra 15 adetlik paketlerde gönderilir."],
  ["### Isıtma", "Lahmacunlar fırında ya da tavada birkaç dakika ısıtılarak sıcak servis edilir.", "### Sunum", "Maydanoz, limon ve soğanla sarılarak yenir."],
  "**Nar ekşili soğanlı lahmacun**, klasik Antep lahmacununun soğanlı ve ekşili bir yorumudur.")
add(9321745318188, "Antep Usulü Nar Ekşili Soğanlı Lahmacun",
    "Nar ekşili soğanlı lahmacun, <strong>kuzu kıymalı</strong> harcına <strong>soğan ve nar ekşisi</strong> eklenen Antep usulü bir lahmacundur. Acılı ve acısız seçenekleri vardır.",
    ["Klasik harçlı olanı için " + L("lahmacun", "Antep Usulü Lahmacun") + ". Diğer yemekler için " + K("yoresel-yemekler", "Yöresel Yemekler") + "."],
    pr, us, "Nar Ekşili Soğanlı Lahmacun (15 Adet)",
    "Harcına soğan ve nar ekşisi eklenen Antep usulü lahmacun. Taze pişirilip soğuduktan sonra 15 adetlik paketle VIP kargoyla gönderilir.",
    "Nar ekşili soğanlı Antep lahmacunu", [43492805214508, 43492805181740, 43492805247276],
    extra=SIPARIS, paket="15 adet, acılı ya da acısız", cayma=True,
    )

# ---------- Biber salçası kavanoz ----------
SALCA_MEDIA_A = [43519727403308, 43519727468844, 43519727436076, 43519727534380, 43519727337772, 43519727370540]
SALCA_MEDIA_T = [43519727403308, 43519727468844, 43519727436076, 43519727534380, 43519727337772, 43519727370540]  # yer tutucu, uygulamada kopya ürünün görselleri okunur
for pid, tat, acik, link_h, link_t, media in [
    (10251323048236, "Acı", "acı kırmızı biberlerden", "biber-salca-aci", "Biber Salça Acı (plastik kutu)", SALCA_MEDIA_A),
    (15469593133356, "Tatlı", "tatlı kırmızı biberlerden", "biber-salca-tatli", "Biber Salça Tatlı (plastik kutu)", SALCA_MEDIA_T)]:
    ad = f"{tat} Biber Salçası"
    pr, us = pu(f"Biber Salça {tat} (Cam Kavanoz)",
      [f"Salça, yaz aylarında toplanan **{acik}** yapılır. Biberler ayıklanıp çekilir, ardından salçalarımızın hepsinde olduğu gibi **benmari usulüyle** (su banyosunda) koyulaştırılır. Çok az tuz kullanılır."],
      ["### Yemeklerde", "Tencere yemeklerine, kıymalı harçlara ve soslara eklenir.", "### Kahvaltıda", "Zeytinyağıyla karıştırılıp ekmeğe sürülür ya da kahvaltılık soslara katılır."],
      f"**{tat} biber salçası**, cam kavanozda gönderilen, az tuzlu bir salçadır.")
    add(pid, f"Biber Salça {tat} (Cam Kavanoz)",
        f"{tat} biber salçası, {acik} benmari usulüyle hazırlanan <strong>az tuzlu</strong> bir salçadır. Bu ürün yaklaşık 1,1 kg'lık cam kavanozda gönderilir.",
        ["Plastik kutuda olanı için " + L(link_h, link_t) + ". Diğer salçalar için " + SL + "."],
        pr, us, f"{tat} Biber Salçası, Cam Kavanoz 1,1 kg",
        f"{acik.capitalize()} benmari usulüyle hazırlanan az tuzlu {tat.lower()} biber salçası, yaklaşık 1,1 kg cam kavanozda. Açtıktan sonra buzdolabında saklayın.",
        "Cam kavanozda biber salçası", media, extra=SALCA_NOT, paket="Cam kavanoz, yaklaşık 1,1 kg",
        )

# ---------- Hurmalar ----------
pr, us = pu("Hurma Medine Mebrum Küçük",
  ["Mebrum, Medine bölgesinde yetişen, ince kabuklu bir hurma çeşididir. Bu ürün **Mebrum hurmasının küçük taneli** olanıdır. Hurmalar ayıklanıp tane büyüklüğüne göre ayrılır; şeker şurubu ya da koruyucu eklenmez."],
  ["### Atıştırmalık Olarak", "Tek başına, ceviz ya da bademle yenir.", "### İftar ve İkramda", "İftar sofralarında ve kahve yanında sunulur."],
  "**Küçük Mebrum hurması**, iri Mebrum ile aynı çeşidin küçük taneli olanıdır.")
add(10251323965740, "Hurma Medine Mebrum Küçük",
    "Medine Mebrum hurmasının <strong>küçük taneli</strong> olanıdır. Tadı ve dokusu iri Mebrum ile aynıdır.",
    ["İri taneli olanı için " + L("hurma-medine-mebrum-ozel", "Hurma Medine Mebrum Özel") + ". Diğer hurmalar için " + KM + "."],
    pr, us, "Hurma Medine Mebrum Küçük",
    "Medine Mebrum hurmasının küçük taneli olanı. Şeker şurubu ve koruyucu eklenmez. İftar ve kahve yanında sunulur. 1 kg ve 500 g.",
    "Küçük taneli Medine Mebrum hurması", [43519740674348, 43519740739884, 43519740772652, 43519740707116],
    nutk="hurma", paket=G2)
pr, us = pu("Hurma Medjul Özel",
  ["Medjul (Medjool), **iri, yumuşak ve etli** taneleriyle bilinen bir hurma çeşididir. Hurmalar ayıklanıp tane büyüklüğüne göre ayrılır; şeker şurubu ya da koruyucu eklenmez."],
  ["### Atıştırmalık Olarak", "Tek başına ya da çekirdeği çıkarılıp içine ceviz, badem konarak yenir.", "### Tatlı ve Kahvaltıda", "Ev yapımı tatlılarda, smoothie ve kahvaltı kaselerinde kullanılır."],
  "**Medjul hurma**, iri ve yumuşak taneli bir hurma çeşididir.")
add(10251324031276, "Hurma Medjul Özel",
    "Medjul hurma, <strong>iri ve yumuşak</strong> taneli, etli bir hurma çeşididir.",
    ["Diğer hurmalar: " + L("hurma-medine-mebrum-ozel", "Hurma Medine Mebrum Özel") + ", " + L("hurma-acve-ozel-xl-1", "Hurma Acve Özel XL") + "."],
    pr, us, "Hurma Medjul Özel",
    "İri, yumuşak ve etli taneli Medjul hurma. Şeker şurubu ve koruyucu eklenmez. Tek başına ya da cevizle yenir. 1 kg ve 500 g paketlerde.",
    "İri taneli Medjul hurma", [43519741624620, 43519741657388, 43519741690156],
    nutk="medjul", paket=G2, kol=KM)

# ---------- Ay çekirdekleri ----------
pr, us = pu("Ay Çekirdeği İçi Çiğ",
  ["Ay çekirdeği içi, çekirdeklerin **kabuğu ayrılarak** çıkarılan içleridir. **Kavrulmadan ve tuzlanmadan**, çiğ olarak paketlenir."],
  ["### Salata ve Kahvaltıda", "Salata, yoğurt ve yulafın üstüne serpilir.", "### Ekmek ve Tariflerde", "Ekmek, kraker ve granola tariflerinde kullanılır; istenirse evde kavrulabilir."],
  "**Çiğ ay çekirdeği içi**, kabuksuz ve tuzsuz olduğu için doğrudan tariflerde kullanılır.")
add(10251322818860, "Ay Çekirdeği İçi Çiğ",
    "Ay çekirdeği içi, kabuğu ayrılmış, <strong>çiğ ve tuzsuz</strong> ay çekirdeğidir.",
    ["Kabuklu olanı için " + L("ay-cekirdek-siyah-dakota-xl", "Ay Çekirdek Siyah Tuzsuz, Dakota XL") + ". Diğer kuruyemişler için " + KY + "."],
    pr, us, "Ay Çekirdeği İçi Çiğ, Tuzsuz",
    "Kabuğu ayrılmış, kavrulmamış ve tuzsuz ay çekirdeği içi. Salata, ekmek ve granola tariflerinde kullanılır. 1 kg, 500 g ve 250 g.",
    "Çiğ ve tuzsuz ay çekirdeği içi", [43519724552492, 43519724486956, 43519724618028, 43519724519724],
    nutk="aycig", paket=G3)
pr, us = pu("Ay Çekirdek Siyah Tuzlu, Dakota XL",
  ["Dakota, **iri taneli siyah** bir ay çekirdeği cinsidir. Çekirdekler ayıklanıp kalibre edilir, ardından **tuzlanarak kavrulur**."],
  ["### Çerez Olarak", "Çay, maç ve sohbet saatlerinde çitlenerek yenir.", "### İkramda", "Kuruyemiş tabaklarında sunulur."],
  "**Tuzlu Dakota XL**, iri taneli siyah ay çekirdeğinin tuzlu kavrulmuş hâlidir.")
add(10251324621100, "Ay Çekirdek Siyah Tuzlu, Dakota XL",
    "Dakota XL, <strong>iri taneli siyah</strong> ay çekirdeğidir. Bu ürün tuzlu kavrulmuştur.",
    ["Tuzsuz olanı için " + L("ay-cekirdek-siyah-dakota-xl", "Ay Çekirdek Siyah Tuzsuz, Dakota XL") + ". Diğer kuruyemişler için " + KY + "."],
    pr, us, "Ay Çekirdek Siyah Tuzlu, Dakota XL",
    "İri taneli siyah Dakota XL ay çekirdeği, tuzlu kavrulmuş. Çay ve sohbet saatlerinde çerez olarak yenir. 1 kg, 500 g ve 250 g paketlerde.",
    "Tuzlu kavrulmuş siyah Dakota XL ay çekirdeği", [43519750734124, 43519750766892, 43519750701356],
    nutk="aytuzlu", paket=G3)

# ---------- Badem ----------
pr, us = pu("Bademiçi Çiğ Kabuksuz",
  ["Bademler kırılıp içleri çıkarıldıktan sonra **kahverengi zarı soyulur**; böylece beyaz renkli badem içi elde edilir. Kavrulmadan ve tuzlanmadan, çiğ olarak paketlenir."],
  ["### Tatlı ve Hamur İşlerinde", "Badem ezmesi, kurabiye ve tatlılarda zar soyma işine gerek kalmadan kullanılır.", "### Pilav ve Yemeklerde", "İç pilav ve etli pilavlarda kavrularak eklenir."],
  "**Kabuksuz çiğ badem**, zarı soyulmuş olduğu için tatlı ve pilavda doğrudan kullanılır.")
add(10251324457260, "Bademiçi Çiğ Kabuksuz",
    "Bademiçi çiğ kabuksuz, <strong>zarı soyulmuş</strong>, beyaz renkli çiğ badem içidir.",
    ["Zarlı olanı için " + L("bademici-cig-yerli-xl-1", "Bademiçi Çiğ Yerli XL") + ". Diğer kuruyemişler için " + KY + "."],
    pr, us, "Bademiçi Çiğ Kabuksuz (Zarı Soyulmuş)",
    "Zarı soyulmuş, beyaz renkli çiğ badem içi. Badem ezmesi, kurabiye, tatlı ve iç pilavda doğrudan kullanılır. 1 kg, 500 g ve 250 g.",
    "Zarı soyulmuş beyaz çiğ badem içi", [43519747948844, 43519747916076, 43519747883308],
    nutk="badem", paket=G3,
    )

# ---------- Zeytin ----------
pr, us = pu("Yeşil Zeytin Çekirdekli",
  ["Yeşil zeytinler hasat edildikten sonra yıkanır ve **kendi acı suyunda** (salamurada) bekletilerek olgunlaştırılır. Çekirdekleri çıkarılmaz; bütün olarak 1 litrelik kaplarda gönderilir."],
  ["### Kahvaltıda", "Kahvaltı tabağında doğrudan sunulur.", "### Meze ve Salatada", "Zeytin piyazı, salata ve mezelerde kullanılır."],
  "**Çekirdekli yeşil zeytin**, acı suyunda gönderilen bütün yeşil zeytindir.")
add(10251326718252, "Yeşil Zeytin Çekirdekli (Acı Suyunda)",
    "Çekirdekli yeşil zeytin, <strong>kendi acı suyunda</strong> olgunlaştırılan bütün yeşil zeytindir. 1 litrelik kaplarda gönderilir.",
    ["Çekirdeksiz olanı için " + L("yesil-zeytin-cekirdeksiz", "Yeşil Zeytin Çekirdeksiz (Acı Suyunda)") + ". Diğer ürünler için " + K("peynir-zeytin-1", "Peynir ve Zeytin") + "."],
    pr, us, "Yeşil Zeytin Çekirdekli, Acı Suyunda",
    "Kendi acı suyunda olgunlaştırılan çekirdekli yeşil zeytin, 1 litrelik kapta. Kahvaltı, salata ve mezelerde sunulur.",
    "Acı suyunda çekirdekli yeşil zeytin", [43519791792428, 43519791759660, 43519791825196],
    nutk="zeytin", extra=ZEYTIN_NOT)

json.dump([{k: v for k, v in u.items() if not k.startswith("_")} for u in U],
          open(d / "mukerrer-metinler-2026-11-30.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
import re
md = ["# Mükerrer taslaklardan hazırlanan 9 ürün: metin taslağı (2026-11-30)", "",
      "Onay bekliyor. Hiçbiri aktif değil; fiyat 0, stok 0. Soru işaretli maddeler sende.", ""]
for u in U:
    txt = re.sub(r"<li>", "\n- ", u["html"]); txt = re.sub(r"</p>|</ul>|</div>", "\n\n", txt); txt = re.sub(r"<[^>]+>", "", txt)
    md += [f"## {u['title']}", "", f"**SEO başlık:** {u['seo_title']}  ", f"**Meta açıklama ({len(u['meta'])} kr):** {u['meta']}  ",
           f"**Görsel alt metni:** {u['alt']}", "", "**Açıklama:**", "", txt.strip(), "",
           "**Nasıl hazırlanır / Nerede kullanılır:**", ""] + [f"- {x.replace('### ', '').replace('## ', '')}" for x in u["_prod"] + u["_use"]]
    md += ["", f"**Besin değeri:** {'genel kaynak ortalaması eklenecek' if u['nutrition'] else 'yok (hazır yemek / salça)'}", ""]
    if u["sor"]: md += ["**Sorular:**"] + [f"- {s}" for s in u["sor"]] + [""]
(d / "mukerrer-metinler-taslak-2026-11-30.md").write_text("\n".join(md), encoding="utf-8")
print(len(U), "ürün yazıldı")
