# Mükerrer taslaklardan ayrı ürüne dönüşen 4 ürünün metinleri (2026-11-30, 2. parti).
# Kaynak: kullanıcı cevapları (30.11): keşkeklik buğday çorba/pilav/keşkek; kaşar 2 yıl bekletilmiş, gramaj eski kaşarla aynı;
# lüks karışık çerez: kaju, badem, fındık, Antep fıstığı; yer fıstığı içi kabuksuz, kavrulmuş, az tuzlu.
# Besin: yalnızca buğdayda (USDA). Çerez karışım oranı, kaşar türü ve fıstığın tuz oranı bilinmediği için yazılmadı.
import json, pathlib, importlib.util, re
d = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("m", d / "meta-alan-metinleri-build.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rt, besin = m.rt, m.besin
L = lambda h, t: f'<a href="/products/{h}">{t}</a>'
K = lambda h, t: f'<a href="/collections/{h}">{t}</a>'
p = lambda s: f"<p>{s}</p>"

def nut(kcal, fat, sat, na, carb, fib, sug, prot, chol=0):
    g = lambda v, base: f"%{round(v / base * 100)}"
    return [("Enerji", f"{kcal} kcal"), ("Toplam Yağ", f"{fat} g — {g(fat, 70)}"), ("Doymuş Yağ", f"{sat} g — {g(sat, 20)}"),
            ("Trans Yağ", "0 g"), ("Kolesterol", f"{chol} mg — {g(chol, 300)}"), ("Sodyum", f"{na} mg — {g(na, 2300)}"),
            ("Toplam Karbonhidrat", f"{carb} g — {g(carb, 275)}"), ("Lif", f"{fib} g — {g(fib, 28)}"),
            ("Toplam Şeker", f"{sug} g"), ("Protein", f"{prot} g")]
N = dict(bugday=nut(327, 1.5, 0.3, 2, 71.2, 12.2, 0.4, 12.6),
         kasar=nut(403, 33.1, 21.1, 620, 1.3, 0.0, 0.5, 24.9, chol=105),  # USDA, olgun inek sütü peyniri
         yerfistik=nut(585, 49.7, 6.9, 590, 21.5, 8.0, 4.2, 23.7))  # USDA kavrulmuş; sodyum 100 g'da ~1,5 g tuz

U = []
def add(pid, title, intro, body, prod, use, seo, meta, alt, media, nutk=None, paket=None):
    assert len(seo) <= 45, (title, len(seo))
    assert 100 <= len(meta) <= 160, (title, len(meta))
    for bad in ("hemen", "eşsiz", "kaçırma", "!", "şifa", "bağışıklık", "sağlığına", "faydalı", "organik"):
        assert bad not in (intro + " ".join(body) + meta).lower(), (title, bad)
    html = p(intro) + "".join(p(x) for x in body) + (p(f"<strong>Paket:</strong> {paket}.") if paket else "")
    U.append(dict(id=f"gid://shopify/Product/{pid}", title=title, html=html, production=rt(prod), usage=rt(use),
                  seo_title=seo, meta=meta, alt=alt, media=[f"gid://shopify/MediaImage/{x}" for x in media],
                  nutrition=besin(N[nutk]) if nutk else None, _prod=prod, _use=use))

def pu(ad, hazir, kullanim, ozet):
    return ([f"## {ad} Nasıl Hazırlanır?"] + hazir, [f"## {ad} Nerede Kullanılır?"] + kullanim + [ozet])

KY = K("kuruyemisler", "Kuruyemişler")

pr, us = pu("Buğday",
  ["Bu ürün **kabuğu ayrılmış bütün buğday** tanesidir. Ayıklanıp temizlendikten sonra paketlenir."],
  ["### Keşkekte", "Bir gece suda bekletilir, etle birlikte uzun süre pişirilip dövülerek keşkek yapılır.",
   "### Çorba ve Pilavda", "Yoğurtlu çorbalara ve buğday pilavına eklenir."],
  "**Buğday**, keşkek, çorba ve pilavda kullanılan bütün buğday tanesidir.")
add(10251323113772, "Buğday",
    "Buğday, kabuğu ayrılmış bütün buğday tanesidir. <strong>Keşkek, çorba ve pilavda</strong> kullanılır.",
    ["Aşure için " + L("bugday-asurelik-dogme", "Buğday Aşurelik Döğme") + ". Diğer bakliyatlar için " + K("bakliyatlar", "Bakliyat") + "."],
    pr, us, "Buğday, Keşkeklik, Çorbalık ve Pilavlık",
    "Kabuğu ayrılmış bütün buğday tanesi. Keşkek, yoğurtlu çorba ve buğday pilavında kullanılır. 1 kg paketlerde gönderilir.",
    "Kabuğu ayrılmış bütün buğday taneleri", [43519728550188, 43519728681260], nutk="bugday", paket="1 kg")

pr, us = pu("Eski Kaşar Peyniri (2 Yıllık)",
  ["Bu kaşar **inek sütünden** yapılır ve **2 yıl bekletilerek** olgunlaştırılır. Diğer eski kaşarımızdan daha uzun beklediği için tadı daha yoğundur."],
  ["### Kahvaltıda", "İnce dilimlenerek kahvaltı tabağında sunulur.", "### Meze ve Pişirmede",
   "Peynir tabaklarında ve rendelenerek fırın yemeklerinde kullanılır."],
  "**2 yıllık eski kaşar**, uzun bekletilmiş, tadı yoğun bir kaşar peyniridir.")
add(10251323605292, "Eski Kaşar Peyniri (2 Yıllık)",
    "<strong>İnek sütünden</strong> yapılan bu eski kaşar <strong>2 yıl bekletilmiştir</strong>. Diğer eski kaşarımızdan daha uzun olgunlaştığı için tadı daha yoğundur.",
    ["Daha kısa bekletilmiş olanı için " + L("kars-eski-kasar-peynir", "Kars Eski Küflü Kaşar Peyniri") + ". Diğer peynirler için " + K("peynir-zeytin-1", "Peynir ve Zeytin") + "."],
    pr, us, "Eski Kaşar Peyniri, 2 Yıllık",
    "İnek sütünden yapılan, 2 yıl bekletilerek olgunlaştırılan eski kaşar peyniri. Tadı diğer eski kaşarımızdan daha yoğun. 1 kg ve 500 g.",
    "2 yıllık eski kaşar peyniri", [43519734415660, 43519734448428, 43519734546732, 43519734677804, 43519734513964, 43519734579500],
    nutk="kasar", paket="1 kg ve 500 g")

pr, us = pu("Lüks Karışık Çerez",
  ["Lüks karışık çerez, **kaju, badem, fındık ve Antep fıstığının** bir araya getirilmesiyle hazırlanır."],
  ["### Çerez Olarak", "Çay, kahve ve sohbet saatlerinde yenir.", "### İkramda", "Misafir ve bayram ikramlarında kuruyemiş tabağında sunulur."],
  "**Lüks karışık çerez**, dört kuruyemişi bir arada sunan bir karışımdır.")
add(10251324555564, "Lüks Karışık Çerez",
    "Lüks karışık çerezde <strong>kaju, badem, fındık ve Antep fıstığı</strong> bir arada bulunur.",
    ["Menengiç, kendir ve leblebili karışım için " + L("karisik-antep-cerezi", "Karışık Antep Çerezi") + ". Diğer kuruyemişler için " + KY + "."],
    pr, us, "Lüks Karışık Çerez",
    "Kaju, badem, fındık ve Antep fıstığından oluşan lüks karışık çerez. Çay saatinde ve misafir ikramında sunulur. 1 kg ve 500 g.",
    "Kaju, badem, fındık ve Antep fıstığı karışımı", [43519749882156, 43519749980460, 43519749914924, 43519749947692],
    paket="1 kg ve 500 g")

pr, us = pu("Yer Fıstığı İçi Kavrulmuş, Az Tuzlu",
  ["Yer fıstıklarının **kabuğu ayrılır**, içler **kavrulur ve az tuzlanır**. 100 gramında yaklaşık 1-2 g tuz bulunur."],
  ["### Çerez Olarak", "Kabuk soymaya gerek kalmadan doğrudan yenir.", "### Tariflerde", "Salata, sos ve tatlıların üstüne eklenir."],
  "**Kavrulmuş yer fıstığı içi**, kabuksuz ve az tuzlu bir çerezdir.")
add(10251326619948, "Yer Fıstığı İçi Kavrulmuş, Az Tuzlu",
    "Yer fıstığı içi, kabuğu ayrılmış, <strong>kavrulmuş ve az tuzlu</strong> yer fıstığıdır. 100 gramında yaklaşık 1-2 g tuz bulunur.",
    ["Kabuklu olanı için " + L("yer-fistigi-kavrulmus-tuzsuz-xl", "Yer Fıstığı Kavrulmuş XL") + ". Pilav için " + L("pilavlik-yer-fistigi", "Pilavlık Yer Fıstığı") + "."],
    pr, us, "Yer Fıstığı İçi Kavrulmuş, Az Tuzlu",
    "Kabuğu ayrılmış, kavrulmuş ve az tuzlu yer fıstığı içi. Çerez olarak ya da salata ve tatlılarda kullanılır. 1 kg, 500 g ve 250 g.",
    "Kavrulmuş az tuzlu yer fıstığı içi", [43519790514476, 43519790481708, 43519790547244],
    nutk="yerfistik", paket="1 kg, 500 g ve 250 g")

json.dump([{k: v for k, v in u.items() if not k.startswith("_")} for u in U],
          open(d / "mukerrer2-metinler-2026-11-30.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
md = ["# Mükerrer taslaklar 2. parti: 4 ürün metin taslağı (2026-11-30)", "", "Onay bekliyor. Hepsi taslak; fiyat 0, stok 0.", ""]
for u in U:
    txt = re.sub(r"</p>", "\n\n", u["html"]); txt = re.sub(r"<[^>]+>", "", txt)
    md += [f"## {u['title']}", "", f"**SEO başlık:** {u['seo_title']}  ", f"**Meta açıklama ({len(u['meta'])} kr):** {u['meta']}  ",
           f"**Görsel alt metni:** {u['alt']}", "", "**Açıklama:**", "", txt.strip(), "", "**Nasıl hazırlanır / Nerede kullanılır:**", ""]
    md += [f"- {x.replace('### ', '').replace('## ', '')}" for x in u["_prod"] + u["_use"]]
    md += ["", f"**Besin değeri:** {'genel kaynak ortalaması' if u['nutrition'] else 'yok'}", ""]
(d / "mukerrer2-metinler-taslak-2026-11-30.md").write_text("\n".join(md), encoding="utf-8")
print(len(U), "ürün")
