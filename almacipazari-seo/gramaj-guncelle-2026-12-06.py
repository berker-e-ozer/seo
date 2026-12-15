# Gramaj değişen ürünlerin açıklama, SEO ve Nasıl Hazırlanır metinlerini günceller.
# Kaynak: yedek-aktif-etme-oncesi-2026-12-06.json (canlı ile aynı olduğu doğrulandı).
import json, re
b = json.load(open('yedek-aktif-etme-oncesi-2026-12-06.json', encoding='utf-8'))
L = b['data']['products']
L = L.get('nodes', L) if isinstance(L, dict) else L
P = {p['handle']: p for p in L}

# (alan, eski, yeni); alan: d=descriptionHtml, t=seo title, s=seo description, p=production, u=usage
R = {
 'suzme-cicek-bali': [
  ('d', '1 kavanoz (630 g)', '1 kavanoz (1 kg)'),
  ('t', 'Süzme Çiçek Balı 630 g Cam Kavanoz Fiyatı', 'Süzme Çiçek Balı 1 kg Cam Kavanoz Fiyatı'),
  ('s', 'yerli çiçek balı, 630 g.', 'yerli çiçek balı, 1 kg.'),
  ('p', "630 g'lık kavanozda", "1 kg'lık kavanozda"),
 ],
 'corek-otu-bali': [
  ('d', '1 kavanoz (630 g)', '1 kavanoz (900 g)'),
  ('t', 'Çörek Otu Balı 630 g Cam Kavanoz Fiyatı', 'Çörek Otu Balı 900 g Cam Kavanoz Fiyatı'),
  ('s', '630 g cam kavanozda', '900 g cam kavanozda'),
  ('p', "630 g'lık kavanozda", "900 g'lık kavanozda"),
 ],
 'kirmizi-cin-biber-kurusu': [
  ('d', '<strong>Paket:</strong> 1 kg, 500 g, 250 g ve 100 g.', '<strong>Paket:</strong> 1 ip.'),
  ('s', '100 g ile 1 kg arası paket.', 'İpe dizili 1 ip olarak gelir.'),
  ('p', 'Bütün olarak gönderilir;', 'İpe dizili ve bütün olarak gönderilir;'),
 ],
 'kinoa': [
  ('d', '<strong>Paket:</strong> 1 kg.', '<strong>Paket:</strong> 1 kg, 500 g ve 250 g.'),
  ('t', 'Kinoa 1 kg Fiyatı, Pilavlık ve Salatalık', 'Kinoa Fiyatı, Pilavlık ve Salatalık Kinoa'),
  ('s', '1 kg paket. Hemen sipariş verin.', '250 g, 500 g, 1 kg paket. Sipariş verin.'),
 ],
 'bakla': [
  ('d', '<strong>Paket:</strong> 1 kg.', '<strong>Paket:</strong> 1 kg, 500 g ve 250 g.'),
  ('t', 'Kuru Bakla 1 kg Fiyatı, Favalık Bakla', 'Kuru Bakla Fiyatı, Favalık Bakla Paketleri'),
  ('s', '1 kg paket. Bu hafta fava yapmak için sipariş verin.', '250 g, 500 g ve 1 kg paket. Fava için sipariş verin.'),
 ],
 'leblebi-sekeri': [
  ('d', '<strong>Paket:</strong> 1 kg ve 500 g.', '<strong>Paket:</strong> 1 kg, 500 g ve 250 g.'),
  ('t', 'Leblebi Şekeri Fiyatı, 500 g ve 1 kg Paket', 'Leblebi Şekeri Fiyatı, 250 g, 500 g, 1 kg'),
  ('s', '1 kg ve 500 g paket. Bayram öncesi sipariş verin.', '1 kg, 500 g, 250 g paket. Bayram için sipariş verin.'),
 ],
 'luks-karisik-cerez': [
  ('d', '<strong>Paket:</strong> 1 kg ve 500 g.', '<strong>Paket:</strong> 1 kg, 500 g ve 250 g.'),
  ('s', '1 kg ve 500 g paket. Hemen sipariş verin.', '1 kg, 500 g, 250 g paket. Sipariş verin.'),
  ('p', "Paket 1 kg ve 500 g'dır.", "Paket 1 kg, 500 g ve 250 g'dır."),
 ],
 'mahlep-tane': [
  ('d', '<strong>Paket:</strong> 1 kg, 500 g ve 250 g.', '<strong>Paket:</strong> 1 kg, 500 g, 250 g ve 100 g.'),
  ('t', 'Mahlep Tane Fiyatı, Çörek Baharatı 250 g', 'Mahlep Tane Fiyatı, Çörek Baharatı 100 g'),
  ('s', '1 kg, 500 g ve 250 g.', '100 g ile 1 kg arası.'),
 ],
 'lor-boregi': [
  ('d', '20 adetlik paketlerde gönderilir.</p>', '20 adetlik paketlerde, acılı ya da acısız gönderilir.</p>'),
  ('d', '<strong>Paket:</strong> Paket (20 adet).', '<strong>Paket:</strong> 20 adet, acılı ya da acısız.'),
  ('s', '20 adetlik paket. Taze pişirilip soğuk gönderilir, ısıtılarak sunulur. Hemen sipariş verin.', '20 adet, acılı ya da acısız. Taze pişirilip soğuk gönderilir, ısıtılarak sunulur. Sipariş verin.'),
  ('p', '20 adetlik paketlerde gönderilir.', 'Acılı ve acısız seçeneği vardır; 20 adetlik paketlerde gönderilir.'),
 ],
 'kirmizi-karabiber': [
  ('d', '<strong>Paket:</strong> 1 kg, 500 g ve 250 g.', '<strong>Paket:</strong> 1 kg, 500 g, 250 g ve 100 g.'),
  ('s', '1 kg, 500 g ve 250 g paket.', '100 g ile 1 kg arası paket.'),
 ],
}
YASAK = ['organik', 'laboratuvar', 'şifa', 'doğal', 'köy', 'geleneksel', 'çiftlik', '—', '–']
out = {}; rapor = []
for h, rs in R.items():
    p = P[h]
    v = {'d': p['descriptionHtml'], 't': p['seo']['title'], 's': p['seo']['description'],
         'p': p['production']['value'], 'u': p['usage']['value']}
    for a, e, y in rs:
        assert v[a].count(e) == 1, (h, a, e, v[a].count(e))
        v[a] = v[a].replace(e, y)
    tl, sl = len(v['t']), len(v['s'])
    sorun = []
    if not 33 <= tl <= 43: sorun.append(f'title {tl}')
    if not 150 <= sl <= 160: sorun.append(f'desc {sl}')
    for k in 'dtsp':
        for w in YASAK:
            if w in v[k].lower(): sorun.append(f'{k}:{w}')
    # eski gramaj kaldı mı
    for k in 'dtsp':
        if h in ('suzme-cicek-bali', 'corek-otu-bali') and '630' in v[k]: sorun.append(f'{k}:630')
    json.loads(v['p'])
    rapor.append((h, tl, sl, sorun, v['t'], v['s']))
    out[h] = {'id': p['id'], 'descriptionHtml': v['d'], 'seo': {'title': v['t'], 'description': v['s']},
              'production': v['p'], 'usage_degisti': v['u'] != p['usage']['value']}
for r in rapor: print(r)
json.dump(out, open('gramaj-guncelle-gonder-2026-12-06.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
