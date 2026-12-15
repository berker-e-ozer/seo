# Peynir Tebliği 2026/24 md.17(1)(e) uyumu: canlıya gidecek değerleri üretir (2026-12-01).
# Girdi: yedek-peynir-teblig-oncesi-2026-12-01.json (+ -metafield- yedeği). Çıktı: peynir-teblig-uygula-2026-12-01.json
# Onaylı taslak: peynir-teblig-uyum-taslak-2026-12-01.md (kullanıcı "siteye ekle" dedi, 2026-12-01).
import json, re, pathlib
D = pathlib.Path(__file__).parent
P = {p["handle"]: p for p in json.load(open(D / "yedek-peynir-teblig-oncesi-2026-12-01.json", encoding="utf-8"))["data"]["products"]["nodes"]}
M = {p["handle"]: p for p in json.load(open(D / "yedek-peynir-teblig-oncesi-metafield-2026-12-01.json", encoding="utf-8"))["data"]["products"]["nodes"]}

IDS = {"kars-gobek-kasar-peynir": 9321744892204, "antep-peynir-salamura-tuzlu": 9321745187116, "peynirli-borek-sekerli": 9321745547564,
 "beyaz-peynir-klasik-sirdan-mayali": 9327282815276, "kars-eski-kasar-peynir": 9327283241260, "tulum-peynir-erzincan": 9327283274028,
 "antep-peyniri-taze-tuzsuz-inek": 9327283405100, "peynirli-borek-sebzeli": 9327290614060, "zeytinli-borek": 9339276656940,
 "kars-taze-kasar-peynir": 10111118573868, "keci-antep-peyniri-taze-cok-az-tuzlu-vakumlu": 10245123899692}

def B(s): return {"type": "text", "value": s, "bold": True}
def T(s): return {"type": "text", "value": s}
def kids(*xs): return [x if isinstance(x, dict) else T(x) for x in xs]

class RT:
    def __init__(self, raw): self.j = json.loads(raw); self.c = self.j["children"]; self.drop = set()
    def para(self, i, *xs):
        assert self.c[i]["type"] == "paragraph"; self.c[i]["children"] = kids(*xs)
    def head(self, i, text):
        assert self.c[i]["type"] == "heading"
        bold = any(k.get("bold") for k in self.c[i]["children"])
        self.c[i]["children"] = [B(text) if bold else T(text)]
    def sub(self, i, old, new):
        n = 0
        for k in self.c[i]["children"]:
            if old in k.get("value", ""): k["value"] = k["value"].replace(old, new); n += 1
        assert n == 1, (i, old)
    def rm(self, *idx): self.drop.update(idx)
    def paket(self, h, intro, lst, close, ozne="Peynir", vakum=False):
        self.head(h, "Paketleme")
        if vakum: self.para(intro, f"{ozne} tazeliğini korumak için ", B("vakumlu paketlerde ambalajlanır"), ".")
        else: self.para(intro, f"{ozne} tazeliğini koruyacak şekilde ", B("özenle ambalajlanır"), ".")
        self.rm(lst, close)
    def out(self):
        self.j["children"] = [n for i, n in enumerate(self.c) if i not in self.drop]
        return json.dumps(self.j, ensure_ascii=False, separators=(",", ":"))

R = {}
def new(h): return RT(P[h]["prod"]["value"]), RT(P[h]["use"]["value"])
CAYMA = re.compile(r'<div class="cayma-notu">.*?</div>', re.S)
def cayma(h):
    m = CAYMA.search(P[h]["descriptionHtml"]); return m.group(0) if m else ""
def dsub(h, old, new_):
    d = P[h]["descriptionHtml"]; assert d.count(old) == 1, (h, old); return d.replace(old, new_)

# 1 Kars göbek kaşar
h = "kars-gobek-kasar-peynir"; pr, us = new(h)
pr.para(1, "Kars göbek kaşar peyniri, ", B("Kars’ın yüksek rakımlı yaylalarında beslenen hayvanların sütünden"), " elde edilir. Peki, ", B("Kars göbek kaşar peynir nasıl üretilir?"), " Süt süzülür ve ", B("şırdan mayasıyla"), " pıhtılaştırılır.")
pr.head(6, "Göbek Kaşarın Dokusu"); pr.sub(8, "Tamamen katkısız içerik", "Katkısız içerik")
pr.paket(10, 11, 12, 13)
R[h] = dict(prod=pr.out(), use=us.out(),
    desc="<p>Kars göbek kaşarı, kaşar kalıplanırken boğum yerinden koparılan ilk ve en yumuşak kısımdır. Telemesi haşlanıp yoğrularak yapılır; dokusu yumuşak ve elastiktir.</p>",
    seo="Kars göbek kaşarı: kaşar kalıplanırken boğum yerinden koparılan ilk ve en yumuşak kısım. Şırdan mayalı, elastik dokulu kahvaltılık kaşar.",
    label="Şırdan Mayalı")

# 2 Antep peynir salamura
h = "antep-peynir-salamura-tuzlu"; pr, us = new(h)
pr.para(1, "Antep peyniri, ", B("Antep meralarında otlayan küçükbaş hayvanların sütüyle"), " hazırlanır. Peki, ", B("Antep peynir salamura tuzlu nasıl üretilir?"), " Süt süzülüp şırdan mayasıyla mayalanır; oluşan teleme preslenir, dilimlenir ve peynir altı suyunda haşlanır.")
pr.head(2, "Teleme ve Haşlama Süreci"); pr.sub(4, "süzülmesi ve mayalanması", "süzülmesi ve şırdan mayasıyla mayalanması")
pr.para(8, "• ", B("Kaya tuzu içeren salamura suyuna alınır"), "\n\n• Salamurada tuzunu alarak ", B("olgunlaşır"))
pr.paket(9, 10, 11, 12)
us.para(1, "Salamurada bekletilen ", B("Antep peynir salamura tuzlu"), ", kendine has aroması ve dayanıklı dokusuyla birçok tarifte kullanılabilir.")
us.para(10, B("Antep salamura peyniri"), " en çok kahvaltıda ve hamur işlerinde kullanılır.")
R[h] = dict(prod=pr.out(), use=us.out(),
    desc=dsub(h, "Köylerde hazırladığımız doğal yaylım hayvanlarımızdan elde ettiğimiz süt ile peynirimizi dedemizden gördüğümüz usulle hazırlıyoruz.", "Antep peynirimizi Gaziantep'te, yaylımda otlayan hayvanların sütüyle ve şırdan mayasıyla hazırlıyoruz."),
    seo="Yaylım sütünden salamura Antep peyniri. Katkı maddesi ve koruyucu eklenmez. Gece soğuk suda bekletin, yemeden önce sıcak suyla yumuşatın.",
    label="Şırdan Mayalı",
    alt="Sıcak su dolu kaseden çatalla alınan Antep peyniri, tuzu alınıp sıcak suyla yumuşatılmış (heldere yöntemi) kahvaltılık sıkma peynir.")

# 3 Şekerli börek
h = "peynirli-borek-sekerli"; pr, us = new(h)
pr.sub(4, "Antep peyniri ve doğal şeker dengeli şekilde harmanlanır", "Antep peyniri ve şeker karıştırılır")
pr.head(6, "Malzemeler"); pr.para(8, "• ", B("Katkı maddesi içermez"), "\n\n• ", B("Yapay koruyucu kullanılmaz"))
pr.paket(9, 10, 11, 12, ozne="Börekler")
us.para(7, "Pazar kahvaltılarında ve kalabalık sofralarda ", B("dilimlenip paylaşılır"), ".")
R[h] = dict(prod=pr.out(), use=us.out(), desc=None,
    seo="Antep usulü şekerli peynirli börek: el açması hamur, Antep peyniri ve şekerle hazırlanan iç harç. Taze pişirilip soğuyunca gönderilir.")

# 4 Beyaz peynir
h = "beyaz-peynir-klasik-sirdan-mayali"; pr, us = new(h)
pr.para(1, "Beyaz peynir, ", B("merada otlayan hayvanların sütüyle"), " yapılır. Peki, ", B("beyaz peynir klasik şırdan mayalı nasıl üretilir?"), " Toplanan sütler önce süzülür ve hijyenik koşullarda pastörize edilerek üretime hazırlanır.")
pr.sub(4, "Doğal şırdan mayası ile pıhtılaştırılması", "Şırdan mayası ile pıhtılaştırılması")
pr.paket(9, 10, 11, 12, ozne="Peynirler")
us.para(1, B("Şırdan mayasıyla mayalanan beyaz peynir"), ", yoğun aroması ve dengeli yapısıyla birçok tarifte kullanılabilir.")
us.para(10, B("Şırdan mayalı beyaz peynir"), " kahvaltıda da hamur işlerinde de kullanılır.")
d = P[h]["descriptionHtml"]; i = d.index("<p>Peynirimiz yaklaşık")
R[h] = dict(prod=pr.out(), use=us.out(),
    desc="<p>Klasik beyaz peynirimiz pastörize sütten yapılır. Süt şırdan mayasıyla pıhtılaştırılır, peynir kalıplanır ve tuzlu salamurada dinlendirilir.</p>\n" + d[i:],
    seo="Şırdan mayasıyla pıhtılaştırılıp salamurada dinlendirilen klasik beyaz peynir. Bir peynir yaklaşık 700-800 gramdır.",
    label="Şırdan Mayalı")

# 5 Kars eski kaşar
h = "kars-eski-kasar-peynir"; pr, us = new(h)
pr.para(1, "Kars eski kaşar peyniri, ", B("Kars’ın yüksek rakımlı yaylalarında otlayan hayvanların sütünden"), " elde edilir. Peki, ", B("Kars eski kaşar peynir nasıl üretilir?"), " Süt süzülür ve ", B("şırdan mayasıyla"), " pıhtılaştırılır.")
pr.paket(9, 10, 11, 12)
us.para(10, B("Kars eski kaşarın"), " aroması yoğundur; kahvaltıda da sıcak yemeklerde de kullanılır.")
R[h] = dict(prod=pr.out(), use=us.out(),
    desc=dsub(h, "Almacı Pazarı olarak bu ürünü en doğal, en taze ve koruyucu bulundurmayan haliyle sizlere satışa sunuyoruz.", "Kars eski kaşarımız serin mahzenlerde en az 6 ay olgunlaştırılır. Peynirin yalnızca kabuğu küflüdür. Koruyucu eklenmez."),
    seo="Kars eski kaşar: serin mahzenlerde en az 6 ay olgunlaştırılan, sert dokulu ve yoğun aromalı kaşar peyniri. Kahvaltıda ve sıcak yemeklerde kullanılır.",
    label="En Az 6 Ay Olgunlaştırılmış")

# 6 Tulum
h = "tulum-peynir-erzincan"; pr, us = new(h)
pr.para(1, "Erzincan tulum peynirimiz ", B("Erzincan’dan geliyor ve koyun sütünden"), " üretilir. Peki, ", B("Erzincan tulum peyniri nasıl üretilir?"), " Süt süzülür ve ", B("şırdan mayasıyla"), " pıhtılaştırılır.")
pr.paket(9, 10, 11, 12)
us.para(1, B("Erzincan tulum peyniri"), " yoğun aromalıdır; kahvaltıda da börek içinde de kullanılır."); us.rm(10)
nut = [m for m in M[h]["metafields"]["nodes"] if m["namespace"] == "custom" and m["key"] == "nutritional_info"][0]["value"]
assert nut.count("(doğal süt yağı kaynaklı)") == 1
R[h] = dict(prod=pr.out(), use=us.out(),
    desc="<p>Tulum peynirimiz Erzincan'dan geliyor. Koruyucu eklenmez; kendine has bir aroması ve yoğun bir tadı vardır. Peynir ufalanıp Kemah tuzuyla harmanlanır, tulumlara basılır ve 4-6 ay soğuk depoda olgunlaştırılır.</p>",
    seo="Erzincan tulum peyniri: Kemah tuzuyla harmanlanıp tulumlara basılan, 4-6 ay olgunlaştırılan yoğun aromalı peynir.",
    label="4-6 Ay Olgunlaştırılmış",
    nut=nut.replace("(doğal süt yağı kaynaklı)", "(süt yağından gelir)"),
    alt="Yakından kırık bir tulum peyniri parçası; gözenekli, granüllü ve yoğun aromalı Erzincan tulum peyniri.")

# 7 İnek Antep
h = "antep-peyniri-taze-tuzsuz-inek"; pr, us = new(h)
pr.para(1, "İnek Antep peyniri, ", B("inek sütü mayalanıp telemesi haşlanarak şekillendirilen"), " bir Antep peyniridir. Peki, ", B("İnek Antep Peyniri Taze (Çok Az Tuzlu, Vakumlu Paket) nasıl üretilir?"), " Üretim süreci süt hazırlığından paketlemeye kadar dikkatle yürütülür.")
pr.para(4, "• ", B("Taze inek sütü toplanır"), "\n\n• Sütler ", B("pastörize edilerek güvenli hale getirilir"), "\n\n• Süt ", B("mayalanır"))
pr.rm(5)
pr.para(12, "• ", B("Çok az tuz eklenerek"), " dengeli hale getirilir\n\n• ", B("Kısa süre dinlendirilir"))
pr.paket(14, 15, 16, 17, vakum=True)
us.head(8, "Peynirli Tatlılarda")
us.para(9, "Az tuzlu olduğu için ", B("peynirli irmik helvasında"), " tadı dengeler.")
us.para(10, B("Taze Antep peyniri"), " kahvaltıda da peynirli tatlılarda ve hamur işlerinde de kullanılır.")
d = dsub(h, "Hiçbir koruyucu veya katkı maddesi içermeyen, tamamen doğal üretim süreciyle hazırlanan peynir, taze ve lezzetli tadıyla sofranızın baştacı olacaktır.", "Peynire koruyucu ya da katkı maddesi eklenmez.")
assert d.count("Çok az tuzlu formülasyonu sayesinde sağlıklı beslenme tercihlerinize uygun, vakumlu paketlemesiyle uzun ömürlü kalitesini koruyan bu peyniri denemenizi öneriyoruz.") == 1
d = d.replace("Çok az tuzlu formülasyonu sayesinde sağlıklı beslenme tercihlerinize uygun, vakumlu paketlemesiyle uzun ömürlü kalitesini koruyan bu peyniri denemenizi öneriyoruz.", "Çok az tuzla hazırlanır ve vakumlu pakette gönderilir.")
R[h] = dict(prod=pr.out(), use=us.out(), desc=d,
    seo="İnek sütünden, çok az tuzla hazırlanan taze Antep peyniri. Telemesi haşlanarak şekillendirilir, vakumlu pakette gönderilir.",
    label="İnek Sütlü")

# 8 Sebzeli börek
h = "peynirli-borek-sebzeli"; pr, us = new(h)
pr.para(1, "Bu börek ", B("Antep peyniri"), " ve ", B("mevsiminde toplanan sebzelerle"), " yapılır. Peki, ", B("Antep usulü peynirli börek sebzeli nasıl üretilir?"), " Üretim süreci, hammaddenin seçilmesinden pişirme aşamasına kadar titizlikle yürütülür.")
pr.para(4, "• Mevsiminde toplanan sebzeler ", B("ayıklanır ve yıkanır"), "\n\n• İç harç ", B("Antep peyniri, maydanoz, tarhun ve yeşil soğanla"), " hazırlanır\n\n• Börek hamuru ", B("elde incecik açılır"), "\n\n• Hazırlanan iç harç, hamurla buluşturularak ", B("börek formu verilir"))
pr.head(6, "Malzemeler"); pr.para(8, "• ", B("Katkı maddesi içermez"), "\n\n• ", B("Yapay koruyucu kullanılmaz"))
pr.paket(9, 10, 11, 12, ozne="Börekler")
us.para(10, B("Sebzeli Antep peynirli börek"), " kahvaltıda da çay saatinde de yenir.")
R[h] = dict(prod=pr.out(), use=us.out(), desc=None, seo=None)

# 9 Zeytinli börek (tebliğ dışı, tutarlılık)
h = "zeytinli-borek"; pr, us = new(h)
pr.para(4, "• Yeşil zeytinler ", B("çekirdeklerinden arındırılır ve acılığı giderilir"), "\n\n• Kıyma, ", B("soğan ve bol ceviz içi"), " ile harmanlanır\n\n• Harca ", B("nar ekşisi"), " eklenir\n\n• İnce açılan hamurlar ", B("hazırlanan harçla doldurulur"))
pr.head(6, "Malzemeler"); pr.para(8, "• ", B("Katkı maddesi içermez"), "\n\n• ", B("Yapay koruyucu kullanılmaz"))
pr.paket(9, 10, 11, 12, ozne="Börekler"); pr.rm(13)
R[h] = dict(prod=pr.out(), use=us.out(), desc=None, seo=None)

# 10 Kars taze kaşar
h = "kars-taze-kasar-peynir"; pr, us = new(h)
pr.sub(4, "Doğal şırdan mayası ile pıhtılaştırılması", "Şırdan mayası ile pıhtılaştırılması")
pr.head(6, "Dinlendirme")
pr.paket(9, 10, 11, 12)
R[h] = dict(prod=pr.out(), use=us.out(),
    desc="<p>Kars taze kaşarı pastörize sütten yapılır. Süt şırdan mayasıyla pıhtılaştırılır, teleme haşlama kazanında yoğrulup kalıplanır ve kısa süre dinlendirilir. Dokusu yumuşak ve elastiktir.</p>\n" + cayma(h),
    seo="Kars taze kaşar: pastörize sütten, şırdan mayasıyla yapılan, kısa süre dinlendirilen yumuşak ve elastik kaşar peyniri.",
    label="Şırdan Mayalı")

# 11 Keçi Koyun Antep
h = "keci-antep-peyniri-taze-cok-az-tuzlu-vakumlu"; pr, us = new(h)
AD = "Keçi Koyun Antep Peyniri Taze (Çok Az Tuzlu, Vakumlu Paket)"
pr.head(0, AD + " Nasıl Üretilir?")
pr.para(1, "Bu Antep peyniri ", B("keçi ve koyun sütünden"), " yapılır; keçi sütü daha fazladır. Süt mayalanır, telemesi haşlanarak şekillendirilir. Peki, ", B(AD + " nasıl üretilir?"), " Üretim süreci süt hazırlığından paketlemeye kadar titizlikle yürütülür.")
pr.para(4, "• ", B("Taze keçi ve koyun sütü toplanır"), "\n\n• Sütler ", B("pastörize edilerek güvenli hale getirilir"), "\n\n• Süt ", B("mayalanır"))
pr.rm(5)
pr.paket(14, 15, 16, 17, vakum=True)
us.head(0, "Keçi Koyun Antep Peyniri Taze Nerede Kullanılır?")
us.sub(1, "taze keçi Antep peyniri", "taze keçi koyun Antep peyniri")
us.head(6, "Peynirli Tatlılarda")
us.para(7, B("Peynirli irmik helvasında"), " keçi sütünün aroması belirgin olur.")
us.para(10, B("Keçi ve koyun sütlü taze Antep peyniri"), " kahvaltıda da peynirli tatlılarda ve hamur işlerinde de kullanılır.")
d = P[h]["descriptionHtml"]
for o, n in [("Keçi sütünden yapılan bu Antep Peyniri, Türk mutfağının en sevilen lezzetlerinden biridir.", "Bu Antep peyniri keçi ve koyun sütü karışımından yapılır; keçi sütü daha fazladır."),
             ("Hiçbir koruyucu veya katkı maddesi içermeyen doğal formülü ile sağlıklı beslenmenin yanında, taze ve lezzetli bir seçenek sunar.", "Peynire koruyucu ya da katkı maddesi eklenmez."),
             ("Kahvaltı sofrasından mezeler arasına kadar her yerde kullanabileceğiniz bu peynir, kaliteli ve saf malzemelerin tercih edildiği bir üründür.", "Kahvaltıda da mezelerde de kullanılır.")]:
    assert d.count(o) == 1, o; d = d.replace(o, n)
c = cayma(h); body = d.replace(c, "").strip()
d = "<p>" + body + "</p>\n" + c
R[h] = dict(prod=pr.out(), use=us.out(), desc=d, title=AD,
    seo="Keçi ve koyun sütünden, çok az tuzla hazırlanan taze Antep peyniri. Telemesi haşlanarak şekillendirilir, vakumlu pakette gönderilir.",
    label="Keçi ve Koyun Sütlü")

# Kontroller
YASAK = re.compile(r"doğal|geleneksel|köy|çiftlik|laboratuvar|analiz|testleri|yöresel peynir|saf malzeme|sağlıklı", re.I)
out = []
for h, r in R.items():
    for k in ("desc", "seo", "prod", "use", "label", "nut", "alt"):
        v = r.get(k)
        if not v: continue
        txt = " ".join(re.findall(r'"value":"([^"]*)"', v)) if k in ("prod", "use", "nut") else re.sub(r"<[^>]+>", " ", v)
        hits = YASAK.findall(txt)
        if hits: print("UYARI", h, k, hits)
        if k not in ("nut",): assert "—" not in txt and "–" not in txt.replace("4–6", ""), (h, k)
    if r.get("seo"): assert len(r["seo"]) <= 160, (h, len(r["seo"]))
    mf = [{"namespace": "custom", "key": "production", "type": "rich_text_field", "value": r["prod"]},
          {"namespace": "custom", "key": "usage", "type": "rich_text_field", "value": r["use"]}]
    if r.get("label"): mf.append({"namespace": "custom", "key": "healthy_label", "type": "single_line_text_field", "value": r["label"]})
    if r.get("nut"): mf.append({"namespace": "custom", "key": "nutritional_info", "type": "rich_text_field", "value": r["nut"]})
    inp = {"id": f"gid://shopify/Product/{IDS[h]}", "metafields": mf}
    if r.get("desc"): inp["descriptionHtml"] = r["desc"]
    if r.get("seo"): inp["seo"] = {"description": r["seo"]}
    if r.get("title"): inp["title"] = r["title"]
    out.append({"handle": h, "product": inp, "alt": r.get("alt")})
json.dump(out, open(D / "peynir-teblig-uygula-2026-12-01.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ürün:", len(out))
