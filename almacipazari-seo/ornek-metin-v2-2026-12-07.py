# 4 ürünlük örnek metin, sürüm 2 (2026-12-07). Shopify'a yazmaz.
# Çıktı: ornek-metin-v2-gonder-2026-12-07.json ve ekrana kontrol raporu.
# Kaynaklar: ornek-metin-v2-kaynaklar-2026-12-07.md
import json, re, sys
sys.stdout.reconfigure(encoding='utf-8')

def h(level, text): return {"type": "heading", "level": level, "children": [{"type": "text", "value": text, "bold": True}]}
def p(text): return {"type": "paragraph", "children": [{"type": "text", "value": text}]}
def rt(*nodes): return json.dumps({"type": "root", "children": list(nodes)}, ensure_ascii=False)

U = {}

U['corekotu'] = dict(
 title='Çörek Otu Fiyatı, 250 g ve 1 kg Çörekotu',
 meta="Kapsülleri kahverengiye dönünce hasat edilen, ayıklanıp katkısız paketlenen çörek otu tohumu. Poğaça, çörek ve peynir için 250 g paketle sipariş verin.",
 desc='<p>Çörek otu, çörek otu bitkisinin küçük siyah tohumudur. Tohum kapsülleri kahverengiye döndüğünde hasat edilir, tohumlar yabancı maddelerden ayıklanıp kurutulur ve katkısız paketlenir.</p>'
      '<p>Poğaça, çörek, kahke ve pidenin üstüne serpilir; kahvaltıda beyaz peynire eklenir. Kokusu belirgin olduğundan az miktar yeterlidir.</p>'
      '<p><strong>Paket:</strong> 1 kg, 500 g ve 250 g. Evde ara sıra hamur işi yapıyorsanız 250 g, fırın ve börekçi için 1 kg paketi seçin. Diğer baharatlar için <a href="/collections/baharatlar">Lezzetli Antep Baharatları</a>.</p>',
 prod=rt(h(2, 'Çörek Otu Nasıl Hazırlanır?'),
         h(3, 'Çörek otu ne zaman hasat edilir?'),
         p('Bitkinin tohum kapsülleri olgunlaşıp kahverengiye döndüğünde hasat yapılır. Tohumlar kapsüllerden zedelenmeden ayrılır ve bekletilmeden işlenir.'),
         h(3, 'Çörek otu nasıl temizlenir ve kurutulur?'),
         p('Tohumlar yabancı maddelerden ayıklanır ve nem dengesi gözetilerek kurutulur. Ürüne katkı maddesi eklenmez; tohumlar bütün olarak paketlenir.')),
 use=rt(h(2, 'Çörek Otu Nerede Kullanılır?'),
        h(3, 'Çörek otu hangi hamur işlerine konur?'),
        p('Poğaça, çörek, Ramazan kahkesi, pide, ekmek ve böreğin üstüne serpilir. Fırından çıkan hamur işine hem koku hem görüntü katar.'),
        h(3, 'Çörek otu peynire ve turşuya katılır mı?'),
        p('Kahvaltıda beyaz peynirin üzerine serpilir ya da balla karıştırılarak yenir. Peynir ve turşu yapımında aroma vermek için de kullanılır.'),
        h(3, 'Çörek otu öğütülerek kullanılır mı?'),
        p('Bütün olarak kullanılabildiği gibi öğütülüp yemeklere, salatalara ve ekmek hamuruna da katılabilir.')),
)

U['uzum-besni-sari'] = dict(
 title='Sarı Besni Üzümü Fiyatı, Peygamber Üzümü',
 meta="Adıyaman'da zeytinyağlı karışıma batırılıp güneşte kurutulan iri, çekirdekli Besni sarı üzümü. Aşure, çerez tabağı ve Ramazan sofrası için sipariş verin.",
 desc="<p>Besni sarı üzümü, Adıyaman'ın Besni ve Gölbaşı ilçelerine özgü, iri ve çekirdekli bir kuru üzümdür; Peygamber üzümü olarak da bilinir. Üzümler olgunlukta toplanır, zeytinyağlı bir karışıma batırılır ve güneşte sergilerde kurutulur. Kehribar rengi ve yumuşak dokusu bu yöntemden gelir.</p>"
      '<p>Tatlı taneleri çay saatinde cevizle birlikte ikram edilir, aşureye ve pilava katılır.</p>'
      '<p><strong>Paket:</strong> 1 kg, 500 g ve 250 g. İlk kez deneyecekseniz 250 g, aşure ve Ramazan sofrası için 1 kg paketi seçin. Diğer kuru meyveler için <a href="/collections/kuru-meyveler">Antep Kuru Meyve Çeşitleri</a>.</p>',
 prod=rt(h(2, 'Besni Sarı Üzüm Nasıl Hazırlanır?'),
         h(3, 'Peygamber üzümü nasıl kurutulur?'),
         p('Üzümler şeker oranının en yüksek olduğu olgunlukta toplanır. Zeytinyağlı bir karışıma batırılıp sergilere serilir ve güneş altında kurutulur. Yöredeki yöntemde kuruma 4 ila 5 gün sürer.'),
         h(3, 'Besni üzümünün rengi neden kehribar sarısıdır?'),
         p('Rengi ve yumuşak dokusu, üzümün kurutmadan önce zeytinyağlı karışıma batırılıp güneşte kurutulmasından gelir.'),
         h(3, 'Üzümler paketlenmeden önce nasıl ayıklanır?'),
         p('Kuruyan üzümler sap ve yabancı maddelerden ayıklanır, dolgun taneler seçilir ve paketlenir.')),
 use=rt(h(2, 'Besni Sarı Üzüm Nerede Kullanılır?'),
        h(3, 'Besni üzümü neyle yenir?'),
        p('Çay saatinde ve misafir ikramında ceviz, badem ve fındıkla birlikte sunulur. Tek başına atıştırmalık olarak da yenir.'),
        h(3, 'Aşureye Besni üzümü konur mu?'),
        p('Evet. Aşurede, bazı pilav çeşitlerinde ve yöresel yemeklerde tatlılık vermek için kullanılır.'),
        h(3, 'Kek ve kurabiyede kullanılır mı?'),
        p('Granola, kek ve kurabiyelere eklenir.')),
)

U['bulgur-cig'] = dict(
 title='Çiğ Köftelik Bulgur Fiyatı, Simit Bulgur',
 meta="Gaziantep'te simit denen, haşlanıp çok ince kırılan çiğ köftelik bulgur. Çiğ köfte, içli köfte, kısır ve ekşili köfte için 1 kg paketle hemen sipariş verin.",
 desc="<p>Çiğ köftelik bulgur, sert durum buğdayının haşlanıp kurutulduktan sonra çok ince kırılmasıyla elde edilir; Gaziantep'te simit bulgur olarak bilinir. İnce taneleri yoğrulurken çabuk yumuşar ve çiğ köfteye pürüzsüz bir doku verir.</p>"
      '<p>Aynı bulgur içli köftenin dış hamurunda, kısırda, ekşili ufak köftede ve analı kızlıda kullanılır. Hazır almak isterseniz <a href="/products/icli-kofte">Antep usulü içli köfte</a> ve <a href="/products/eksili-ufak-kofte">ekşili ufak köfte</a> de satıyoruz.</p>'
      '<p><strong>Paket:</strong> 1 kg. Diğer ürünler için <a href="/collections/bakliyatlar">Antep Bakliyat Çeşitleri</a>.</p>',
 prod=rt(h(2, 'Çiğ Köftelik Bulgur Nasıl Hazırlanır?'),
         h(3, 'Çiğ köftelik bulgur nasıl üretilir?'),
         p('Sert durum buğdayı olgunlukta hasat edilir, temizlenir ve büyük kazanlarda haşlanır. Haşlanan buğday kurutulur, kabuğundan ayrılır ve çok ince kırılır.'),
         h(3, 'Simit bulgurun pilavlık bulgurdan farkı nedir?'),
         p('Fark tane boyundadır. Pilavlık bulgur iridir, köftelik bulgur incedir; simit en ince olanıdır ve çiğ köfte ile içli köfte hamurunda kullanılır.'),
         h(3, 'Bulgur paketlenmeden önce neden elenir?'),
         p('Kırılan bulgur elenerek tane boyu eşitlenir ve katkısız paketlenir.')),
 use=rt(h(2, 'Çiğ Köftelik Bulgur Nerede Kullanılır?'),
        h(3, 'Çiğ köfte için hangi bulgur alınır?'),
        p('Çiğ köftede simit denen ince bulgur kullanılır. İnce taneler yoğrulurken kısa sürede yumuşar.'),
        h(3, 'İçli köfte hamuru bu bulgurla yapılır mı?'),
        p('Evet. İçli köftenin dış katmanı bu bulgurla yoğrulur; ince yapısı hamura pürüzsüz bir doku verir.'),
        h(3, 'Kısır yapılır mı?'),
        p('Kısırda ve yoğurtlu soğuk çorbalarda kullanılır. Kısa sürede yumuşadığı için hazırlaması pratiktir.'),
        h(3, 'Hangi Antep yemeklerinde kullanılır?'),
        p('Ekşili ufak köfte, analı kızlı ve fellah köftesinde kullanılır.')),
)

U['sinameki'] = dict(
 title='Sinameki Çayı Fiyatı, Kurutulmuş Yaprak',
 meta='Sinameki, Senna bitkisinin gölgede yavaş kurutulmuş yaprak ve meyveleri, ayıklanıp katkısız paketlenir. 250 g, 500 g ve 1 kg paketle hemen sipariş verin.',
 desc='<p>Sinameki, baklagiller familyasından Senna türü bir bitkinin kurutulmuş yaprak ve meyveleridir. Yaprak ve meyveler ayrılır, yabancı maddelerden ayıklanır, gölgede ya da kontrollü sıcaklıkta yavaş kurutulur ve katkısız paketlenir.</p>'
      '<p>Sıcak suyla demlenir; rezene, anason veya papatya ile karışım halinde de hazırlanır.</p>'
      '<p><strong>Paket:</strong> 1 kg, 500 g ve 250 g. Diğer bitki çayları için <a href="/collections/bitki-caylari">Bitki Çayları</a>.</p>',
 prod=rt(h(2, 'Sinameki Nasıl Hazırlanır?'),
         h(3, 'Sinameki nasıl kurutulur?'),
         p('Bitki en verimli döneminde hasat edilir, yaprak ve meyve kısımları ayrılır. Doğrudan güneş almayan gölgede ya da kontrollü sıcaklıkta yavaş kurutulur; bu yöntem rengini ve aromasını korur.'),
         h(3, 'Sinameki paketlenmeden önce nasıl ayıklanır?'),
         p('Kuruyan yaprak ve meyveler yabancı maddelerden ayıklanır. Ürüne katkı maddesi eklenmez.')),
 use=rt(h(2, 'Sinameki Nerede Kullanılır?'),
        h(3, 'Sinameki nasıl hazırlanır?'),
        p('Sıcak suyla demlenerek bitki çayı olarak hazırlanır.'),
        h(3, 'Sinameki neyle karıştırılır?'),
        p('Rezene, anason veya papatya gibi bitkilerle karışım halinde demlenebilir.')),
)

YASAK = ['organik', 'laboratuvar', 'şifa', 'mucize', 'bağışıklık', 'tedavi', 'antioksidan', 'sağlıklı', 'sağlık', 'besleyici',
         'etken madde', 'sindirim', 'vücud', 'enflamasyon', 'kabızlık', 'müshil', 'zayıfla', 'detoks', '—', '–']
def words(s): return re.findall(r'\w+', s)
def rt_text(v):
    out = []
    def w(n):
        if 'value' in n: out.append(n['value'])
        for c in n.get('children', []): w(c)
    w(json.loads(v)); return ' '.join(out)

N = []
for i in (1, 2, 3):
    N += json.load(open(f'denetim-aktif-{i}-2026-12-06.json', encoding='utf-8'))['data']['products']['nodes']
ID = {x['handle']: x['id'] for x in N}
out = {}
for hd, u in U.items():
    d = re.sub(r'<[^>]+>', ' ', u['desc'])
    pt, ut = rt_text(u['prod']), rt_text(u['use'])
    allt = ' '.join([u['title'], u['meta'], d, pt, ut]).lower()
    bad = [w for w in YASAK if w in allt]
    print(f"{hd}: başlık {len(u['title'])} | meta {len(u['meta'])} | açıklama {len(words(d))} | hazırlanır {len(words(pt))} | kullanılır {len(words(ut))} | toplam {len(words(d))+len(words(pt))+len(words(ut))} | riskli: {bad or 'yok'}")
    out[hd] = {'id': ID[hd], 'seo': {'title': u['title'], 'description': u['meta']}, 'descriptionHtml': u['desc'],
               'production': u['prod'], 'usage': u['use']}
json.dump(out, open('ornek-metin-v2-gonder-2026-12-07.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
