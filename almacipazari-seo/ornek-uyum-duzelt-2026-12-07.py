# Sağlık iddiası ve "laboratuvar" şablonu düzeltmesi: 4 ürünlük örnek.
# Girdi: denetim-aktif-{1,2,3}-2026-12-06.json (2026-12-07'de canlı ile karşılaştırıldı).
# Çıktı: ornek-uyum-gonder-2026-12-07.json (yükleme için hazır değerler). Shopify'a yazmaz.
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
N = []
for i in (1, 2, 3):
    N += json.load(open(f'denetim-aktif-{i}-2026-12-06.json', encoding='utf-8'))['data']['products']['nodes']
P = {p['handle']: p for p in N}

D = {
 'corekotu': '<p>Çörek otu, çörek otu bitkisinin küçük siyah tohumudur. Tohum kapsülleri olgunlaşıp kahverengiye döndüğünde hasat edilir, tohumlar yabancı maddelerden ayıklanır, nem dengesi gözetilerek kurutulur ve katkısız paketlenir.</p><p>Kokusu belirgindir; az miktar yeterlidir. Çörek, poğaça, kahke ve börek üstüne serpilir, kahvaltıda peynirin üzerine eklenir.</p>',
 'uzum-besni-sari': '<p>Besni sarı üzümü, Adıyaman\'ın Besni ilçesine özgü, iri ve çekirdekli bir kuru üzümdür; Peygamber üzümü olarak da bilinir. Üzümler şeker oranının en yüksek olduğu olgunlukta toplanır, zeytinyağlı bir karışıma batırılır ve güneş altında sergilerde kurutulur. Kehribar rengi ve yumuşak dokusu bu yöntemden gelir.</p><p>Ürünümüzde koruyucu, kimyasal veya katkı maddesi kullanmıyoruz.</p>',
 'sinameki': '<p>Sinameki, baklagiller familyasından bir bitkinin kurutulmuş yaprak ve meyveleridir. Hasattan sonra yaprak ve meyveler ayrılır, yabancı maddelerden ayıklanır, gölgede ya da kontrollü sıcaklıkta yavaş kurutulur ve katkısız paketlenir.</p><p>Sıcak suyla demlenerek bitki çayı olarak hazırlanır; rezene, anason veya papatya ile karışım halinde de demlenebilir.</p>',
}
S = {
 'corekotu': 'Çörek otu: kapsülleri kahverengiye dönünce hasat edilen, yabancı maddelerden ayıklanıp katkısız paketlenen siyah tohum. Çörek ve poğaça için sipariş verin.',
 'uzum-besni-sari': "Besni sarı üzümü: Adıyaman Besni'den, zeytinyağlı karışıma batırılıp güneşte kurutulan iri, çekirdekli kuru üzüm. Çerez ve aşure için hemen sipariş verin.",
 'sinameki': 'Sinameki: baklagiller familyasından bir bitkinin gölgede yavaş kurutulmuş yaprak ve meyveleri. Katkısız paketlenir, demlenerek içilir. Hemen sipariş verin.',
}
# (alan, eski, yeni); p=custom.production, u=custom.usage. Değerler JSON metni içinde aranır.
R = {
 'corekotu': [
  ('p', ' Paketleme öncesinde uygulanan laboratuvar analizleri ve kalite kontrol testleri ile ürünün saflığı doğrulanır.', ''),
  ('u', 'Salatalarda kıtırlık verir, yoğurt kaselerinde besleyici bir dokunuş sağlar. Sağlıklı atıştırmalık karışımlarda da tercih edilir.',
        'Salatalara ve yoğurt kaselerine serpilir. Kuruyemiş karışımlarında da kullanılır.'),
 ],
 'uzum-besni-sari': [
  ('p', '• Laboratuvar analizlerinden geçirilir\\n\\n• ', '• '),
  ('p', 'doğal aroması ve besin değerini koruyacak şekilde', 'aromasını koruyacak şekilde'),
  ('u', 'Tek başına tüketilebileceği gibi sağlıklı karışımlar ve kahvaltı tabaklarında yer alabilir.',
        'Tek başına yenebileceği gibi kuruyemiş karışımlarında ve kahvaltı tabaklarında yer alabilir.'),
  ('u', ', hem atıştırmalık hem de birçok tarifte kullanılabilen besleyici bir kuru meyvedir.',
        ', hem atıştırmalık hem de aşure ve pilav gibi tariflerde kullanılan bir kuru meyvedir.'),
 ],
 'sinameki': [
  ('p', '\"},{\"type\":\"text\",\"value\":\"Laboratuvar analizleri uygulanır\",\"bold\":true},{\"type\":\"text\",\"value\":\"\\n\\n• \"},', '\"},'),
  ('p', 'doğal rengini ve etken maddelerini', 'doğal rengini ve aromasını'),
 ],
 'bulgur-cig': [
  ('p', ' Paketleme öncesinde gerçekleştirilen \"},{\"type\":\"text\",\"value\":\"laboratuvar analizleri ve kalite kontrol testleri\",\"bold\":true},{\"type\":\"text\",\"value\":\", ürünün saflığını ve gıda güvenliğini doğrular. Bulgur',
        ' Bulgur'),
 ],
}
YASAK = ['organik', 'laboratuvar', 'şifa', 'mucize', 'bağışıklık', 'tedavi', 'antioksidan', 'sağlıklı', 'besleyici', 'etken madde', 'enflamasyon', '—', '–']
out = {}
for h in R:
    p = P[h]
    v = {'d': p['descriptionHtml'], 's': p['seo']['description'], 'p': p['p']['value'], 'u': p['u']['value']}
    if h in D: v['d'] = D[h]
    if h in S: v['s'] = S[h]
    for a, e, y in R[h]:
        assert v[a].count(e) == 1, (h, a, e[:50], v[a].count(e))
        v[a] = v[a].replace(e, y)
    json.loads(v['p']); json.loads(v['u'])
    kalan = [w for k in 'dspu' for w in YASAK if w in v[k].lower()]
    print(h, '| meta', len(v['s']), '| kalan riskli:', kalan or 'yok')
    out[h] = {'id': p['id'], 'descriptionHtml': v['d'], 'seo_description': v['s'], 'production': v['p'], 'usage': v['u'],
              'degisen': sorted({a for a, _, _ in R[h]} | ({'d'} if h in D else set()) | ({'s'} if h in S else set()))}
json.dump(out, open('ornek-uyum-gonder-2026-12-07.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
