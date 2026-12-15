# Ürün meta alanları (Nasıl üretilir / Nerede kullanılır / Besin değeri) - 2026-11-27
# Kurallar: sağlık beyanı yok, organik yok, laboratuvar/izlenebilirlik iddiası yok (yalnızca pul biberde aflatoksin analizi var).
# Biçim: diğer ürünlerdeki rich_text yapısı (h2 başlık, kalın vurgular, h3 alt başlıklar).
import json, pathlib, re

def inline(s):
    # **kalın** işaretini rich_text düğümlerine çevirir
    out = []
    for i, part in enumerate(re.split(r"\*\*", s)):
        if part:
            out.append({"type": "text", "value": part, **({"bold": True} if i % 2 else {})})
    return out

def rt(lines):
    ch = []
    for ln in lines:
        if ln.startswith("## "):
            ch.append({"type": "heading", "level": 2, "children": [{"type": "text", "value": ln[3:], "bold": True}]})
        elif ln.startswith("### "):
            ch.append({"type": "heading", "level": 3, "children": [{"type": "text", "value": ln[4:], "bold": True}]})
        else:
            ch.append({"type": "paragraph", "children": inline(ln)})
    return json.dumps({"type": "root", "children": ch}, ensure_ascii=False)

NOT = "** Değerler genel kaynaklara dayanan ortalama değerlerdir. Günlük Değer (GD) 2000 kalorilik bir diyete göre hesaplanmıştır."

def besin(rows):
    kids = []
    for i, (k, v) in enumerate(rows):
        kids.append({"type": "text", "value": k, "bold": True})
        kids.append({"type": "text", "value": f", {v}" + ("\n\n" if i < len(rows) - 1 else "")})
    return json.dumps({"type": "root", "children": [
        {"type": "paragraph", "children": kids},
        {"type": "paragraph", "children": [{"type": "text", "value": NOT, "italic": True}]}]}, ensure_ascii=False)

P = lambda n: f"gid://shopify/Product/{n}"
M = lambda n: f"gid://shopify/Metaobject/{n}"
DIYET_TEMEL = [M(115249447212), M(106939416876), M(106939351340)]  # koruyucu yok, yapay aroma yok, yapay renklendirici yok
VEGAN = [M(106939285804), M(106939253036)]  # vegan, vejetaryen
DOGAL_IMG = "gid://shopify/MediaImage/41878537503020"

URUNLER = {
 "koy-leblebisi": dict(id=P(10251324916012), vendor=True, category="gid://shopify/TaxonomyCategory/fb-2-13",
  production=rt([
   "## Köy Leblebisi Nasıl Üretilir?",
   "Köy leblebisi, nohudun **kızgın kumda kavrulmasıyla** yapılan geleneksel bir leblebidir. Üretim, iri ve sağlam nohutların ayıklanmasıyla başlar.",
   "## Dinlendirme ve Kumda Kavurma",
   "Ayıklanan nohutlar önce ısıtılıp dinlendirilir; bu aşamada nohudun içindeki nem dengelenir. Ardından ocakta ısıtılan **ince kumun içinde kavrulur**. Kum ısıyı nohudun her yerine eşit verir, nohut yanmadan kızarır ve kendine özgü kavrulmuş tadını alır. Kavurma sırasında **yağ kullanılmaz**.",
   "## Eleme ve Paketleme",
   "Kavrulan leblebiler kumdan elenip soğutulur, kırık ve yanık taneler ayrılır. Leblebi **250 g, 500 g ve 1 kg** paketlerde gönderilir."]),
  usage=rt([
   "## Köy Leblebisi Nerede Kullanılır?",
   "Kumda kavrulmuş **köy leblebisi**, çıtır dokusu ve hafif kavrulmuş tadıyla en çok çerez olarak tüketilir.",
   "### Çay ve Kahve Yanında",
   "Akşam çaylarında ve misafir ikramlarında tek başına sunulabilir.",
   "### Kuruyemiş Karışımlarında",
   "Kuru üzüm, fındık ve ay çekirdeğiyle karıştırılarak ev yapımı çerez tabağı hazırlanabilir.",
   "### Tatlı ve Helvalarda",
   "Öğütülerek leblebi tozu hâline getirilir; kurabiye, helva ve tatlı tariflerinde kullanılabilir.",
   "**Köy leblebisi**, günlük atıştırmalık ve ikramlık olarak pratik bir çerezdir."]),
  nutrition=besin([("Enerji","370 kcal"),("Toplam Yağ","5.5 g — %7"),("Doymuş Yağ","0.6 g — %3"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","20 mg — %1"),("Toplam Karbonhidrat","57 g — %21"),("Lif","15 g — %54"),("Toplam Şeker","3 g"),("Protein","21 g"),("Kalsiyum","90 mg — %7"),("Demir","5 mg — %28"),("Potasyum","900 mg — %19"),("Magnezyum","130 mg — %31")]),
  nutriscore="1", dietary=DIYET_TEMEL + VEGAN,
  extra={"shopify.nut-processing-method": [M(127265243436)]},
  related=[P(9327275540780), P(9327275671852), P(9327275311404)]),

 "nar-sirkesi": dict(id=P(10251325702444), vendor=False, category=None,
  production=rt([
   "## Nar Sirkesi Nasıl Üretilir?",
   "Nar sirkesi, **nar suyunun doğal yolla mayalanmasıyla** elde edilir. Üretimde **sentetik asit, renklendirici ya da şeker eklenmez**.",
   "## İki Aşamalı Doğal Mayalanma",
   "Olgun narların taneleri ayıklanır ve suyu çıkarılır. Nar suyundaki doğal şeker önce **mayalanarak alkole**, ardından sirke bakterileriyle **asetik aside** dönüşür. Bu yavaş dönüşüm, sirkenin ekşi tadını ve nar aromasını oluşturur.",
   "## Süzme ve Şişeleme",
   "Mayalanması tamamlanan sirke süzülür ve **500 ml cam şişelere** doldurulur."]),
  usage=rt([
   "## Nar Sirkesi Nerede Kullanılır?",
   "Meyvemsi ekşiliğiyle **nar sirkesi**, limon ve üzüm sirkesine farklı bir alternatiftir.",
   "### Salata Soslarında",
   "Zeytinyağıyla karıştırılarak çoban salatası, gavurdağı salatası ve yeşil salatalara sos olarak kullanılır.",
   "### Marinasyonda",
   "Et ve tavuk marinasyonuna ekşilik katar; zeytinyağı, sarımsak ve baharatlarla birlikte kullanılabilir.",
   "### Mezelerde ve Sebze Yemeklerinde",
   "Közlenmiş sebzelere, patlıcan salatasına ve zeytinyağlılara birkaç damla eklenebilir.",
   "**Nar sirkesi**, nar ekşisinden farklı olarak akışkan ve sirke kadar ekşidir; tatlılık katmaz."]),
  nutrition=besin([("Enerji","20 kcal"),("Toplam Yağ","0 g — %0"),("Doymuş Yağ","0 g — %0"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","5 mg — %0"),("Toplam Karbonhidrat","1 g — %0"),("Lif","0 g — %0"),("Toplam Şeker","0.5 g"),("Protein","0 g"),("Potasyum","70 mg — %1"),("Asitlik","%4–6 asetik asit")]),
  nutriscore="1", dietary=DIYET_TEMEL + VEGAN, extra={},
  related=[P(9321744597292), P(9321742663980), P(10251325800748)]),

 "salata-baharati": dict(id=P(10251325800748), vendor=True, category="gid://shopify/TaxonomyCategory/fb-2-16",
  production=rt([
   "## Salata Baharatı Nasıl Hazırlanır?",
   "Salata baharatı; **nane, sumak, biberiye, kekik çeşitleri, tuz ve biberin** karıştırılmasıyla hazırlanan bir baharat karışımıdır.",
   "## Kurutma ve Karıştırma",
   "Karışımdaki otlar kurutulduktan sonra ufalanır, sumak ve biber öğütülür. Ardından tüm malzemeler tuzla birlikte karıştırılır. Böylece salataya baharatları tek tek eklemek yerine **tek kaşıkla dengeli bir tat** verilir.",
   "## Doğal İçerik",
   "Karışımda **koruyucu ve yapay aroma bulunmaz**; tadı ve kokusu kurutulmuş otlardan ve sumaktan gelir."]),
  usage=rt([
   "## Salata Baharatı Nerede Kullanılır?",
   "Nane ve kekik kokusu, sumak ekşiliğiyle **salata baharatı** salatalara hazır bir tat verir.",
   "### Salatalarda",
   "Çoban salatası, gavurdağı salatası ve mevsim salatalarına doğrudan serpilir.",
   "### Sos Olarak",
   "Zeytinyağı ve nar ekşisiyle karıştırılarak pratik bir salata sosu hazırlanabilir.",
   "### Kahvaltıda ve Mezelerde",
   "Domates-salatalık tabağına, haşlanmış patatese, labneye ve yumurtaya serpilebilir.",
   "**Salata baharatı**, günlük salatalara tek kaşıkla tat vermek isteyenler için hazır bir karışımdır."]),
  nutrition=None, nutriscore="1", dietary=DIYET_TEMEL + VEGAN, extra={},
  related=[P(9327287533868), P(9321744597292), P(10251325702444)]),

 "tahin": dict(id=P(10251326193964), vendor=False, category=None,
  production=rt([
   "## Tek Kavrulmuş Tahin Nasıl Üretilir?",
   "Tahin, **susamın kavrulup öğütülmesiyle** elde edilir. Tek kavrulmuş tahinde susam **bir kez** kavrulur.",
   "## Susamın Hazırlanması",
   "Susam önce elenip temizlenir, suda bekletilir ve **kabuğu ayrılır**. Kabuğu ayrılan susam kurutulur.",
   "## Kavurma ve Öğütme",
   "Susam kavrulur, ardından öğütülerek akışkan bir kıvama getirilir. Tek kavrulduğu için **rengi tam kıvamında, lezzeti yumuşaktır**. Çifte kavrulmuş tahin ise daha koyu renkli ve keskin tatlıdır.",
   "## Kavanozda Yağ Ayrışması",
   "Tahin bekledikçe susam yağı üste çıkabilir. Bu **doğal bir durumdur**; kullanmadan önce karıştırmanız yeterlidir."]),
  usage=rt([
   "## Tahin Nerede Kullanılır?",
   "Yumuşak tadıyla **tek kavrulmuş tahin**, kahvaltıdan tatlıya pek çok tarifte kullanılır.",
   "### Kahvaltıda Tahin-Pekmez",
   "Üzüm, dut ya da keçiboynuzu pekmeziyle karıştırılarak ekmekle yenir.",
   "### Humus ve Mezelerde",
   "Humus, tarator ve patlıcanlı mezelerin temel malzemesidir.",
   "### Tatlı ve Hamur İşlerinde",
   "Tahinli çörek, tahinli kurabiye ve helva tariflerinde kullanılır.",
   "### Soslarda",
   "Limon ve sarımsakla inceltilerek salata, falafel ve ızgara sebzeler için sos yapılır.",
   "**Tahin**, açıldıktan sonra karıştırılarak kullanılmalıdır."]),
  nutrition=besin([("Enerji","595 kcal"),("Toplam Yağ","54 g — %69"),("Doymuş Yağ","7.5 g — %38"),("Trans Yağ","0 g"),("Kolesterol","0 mg — %0"),("Sodyum","35 mg — %2"),("Toplam Karbonhidrat","21 g — %8"),("Lif","9 g — %33"),("Toplam Şeker","0.5 g"),("Protein","17 g"),("Kalsiyum","420 mg — %32"),("Demir","9 mg — %50"),("Potasyum","410 mg — %9"),("Magnezyum","95 mg — %23")]),
  nutriscore="3", dietary=DIYET_TEMEL + VEGAN,
  extra={"shopify.allergen-information": [M(141652787500)]},
  allergen_icon=("Susam", "gid://shopify/MediaImage/41892606148908"),
  related=[P(9321744695596), P(9321744466220), P(9321744498988)]),
}

# "Nerede kullanılır" alanında üretim metni duran 4 ürün ve yanlış ürünün metnini taşıyan Ceviziçi
DUZELTME = {
 "sirke-elma-500-cc": ("usage", P(9321742565676), rt([
   "## Elma Sirkesi Nerede Kullanılır?",
   "Hafif meyvemsi ekşiliğiyle **elma sirkesi**, mutfakta en çok kullanılan sirkelerden biridir.",
   "### Salata Soslarında",
   "Zeytinyağıyla karıştırılarak yeşil salata, çoban salatası ve lahana salatasına sos yapılır.",
   "### Turşu ve Konservede",
   "Ev yapımı turşuların kurulmasında ve sebze konservelerinde kullanılır.",
   "### Marinasyonda",
   "Et, tavuk ve balık marinasyonlarına ekşilik katar.",
   "**Elma sirkesi**, salatadan turşuya günlük mutfakta çok yönlü kullanılan bir sirkedir."])),
 "dolmalik-biber-tatli-kirmizi": ("usage", P(9321741746476), rt([
   "## Kuru Tatlı Kırmızı Dolmalık Biber Nerede Kullanılır?",
   "Güneşte kurutulmuş **tatlı kırmızı dolmalık biber**, kış aylarında yapılan kuru dolmaların temel malzemesidir.",
   "### Kuru Dolmada",
   "Sıcak suda birkaç dakika bekletilerek yumuşatılır; pirinçli, bulgurlu ya da kıymalı içle doldurulup pişirilir.",
   "### Karışık Kuru Dolmada",
   "Kuru patlıcan ve kuru kabakla aynı tencerede, Antep usulü karışık dolma olarak hazırlanır.",
   "**Tatlı kırmızı dolmalık biber**, acısız olduğu için ailece yenen dolmalar için uygundur."])),
 "leblebi-tuzsuz-dagli": ("usage", P(9327275770156), rt([
   "## Tuzsuz Dağlı Leblebi Nerede Kullanılır?",
   "İri taneli ve tuzsuz **dağlı leblebi**, tuz tüketimine dikkat edenlerin de tercih ettiği bir çerezdir.",
   "### Çerez Olarak",
   "Çay ve kahve yanında tek başına ya da kuru üzümle birlikte sunulur.",
   "### Kuruyemiş Karışımlarında",
   "Fındık, badem ve kuru meyvelerle karıştırılarak tuzsuz bir çerez tabağı hazırlanabilir.",
   "### Tatlı Tariflerinde",
   "Öğütülerek kurabiye ve helva tariflerinde kullanılabilir.",
   "**Tuzsuz dağlı leblebi**, günlük atıştırmalık olarak pratik bir seçenektir."])),
 # Hurma'da ters hata var: "Nasıl üretilir" alanında kullanım metni duruyor; kullanım alanı doğru.
 "hurma-medine-mebrum-ozel": ("production", P(9327276917036), rt([
   "## Medine Mebrum Hurması Nasıl Hazırlanır?",
   "Mebrum, Medine bölgesinde yetişen, **ince kabuklu ve diri dokulu** bir hurma çeşididir. Hurmalar, ağaç üzerinde **tam olgunluğa ulaşıp doğal olarak kuruduğunda** hasat edilir.",
   "## Ayıklama ve Sınıflandırma",
   "Toplanan hurmalar temizlenir; ezik ve kusurlu taneler ayrılır. Kalan hurmalar **iriliğine göre** sınıflandırılır.",
   "## Doğal İçerik",
   "Hurmaya **şeker şurubu ya da koruyucu eklenmez**; tatlılığı meyvenin kendisinden gelir."])),
 "cevizici-ozel-maras": ("production", P(15442408767788), rt([
   "## Maraş Ceviziçi Nasıl Hazırlanır?",
   "Ceviz, **yeşil dış kabuğu çatlamaya başladığında** hasat edilir. Hasattan sonra yeşil kabuk ayrılır ve cevizler kurumaya bırakılır.",
   "## Kırma ve Ayıklama",
   "Kuruyan cevizler kırılır ve içleri kabuklarından ayrılır. Ceviz içleri **renk ve iriliğe göre** ayıklanır; kırık ve koyu taneler ayrılır.",
   "## Doğal İçerik",
   "Ceviziçi **kavrulmadan ve tuzlanmadan**, olduğu gibi paketlenir; koruyucu eklenmez."])),
}

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent / "meta-alan-metinleri-2026-11-27.json"
    json.dump({"urunler": URUNLER, "duzeltme": DUZELTME}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok", len(URUNLER), len(DUZELTME))
