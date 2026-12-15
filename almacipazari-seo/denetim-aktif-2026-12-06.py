# Aktif ürünlerin SEO / AI-SEO denetimi. Girdi: denetim-aktif-{1,2,3}-2026-12-06.json
import json, re, html, collections, sys
sys.stdout.reconfigure(encoding='utf-8')
N = []
for i in (1, 2, 3):
    N += json.load(open(f'denetim-aktif-{i}-2026-12-06.json', encoding='utf-8'))['data']['products']['nodes']

def text(h):
    h = re.sub(r'<div class="cayma-notu">.*?</div>', ' ', h or '', flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', ' ', h))
def rt(v):
    """rich_text_field JSON -> (düz metin, başlıklar[(seviye,metin)])"""
    if not v: return '', []
    try: j = json.loads(v)
    except Exception: return '', []
    out, hs = [], []
    def walk(n):
        if n.get('type') == 'heading':
            t = ''.join(c.get('value', '') for c in n.get('children', []))
            hs.append((n.get('level'), t)); out.append(t); return
        if 'value' in n: out.append(n['value'])
        for c in n.get('children', []): walk(c)
    walk(j); return ' '.join(out), hs
def wc(s): return len(re.findall(r'\w+', s))

YASAK = ['organik', 'şifa', 'şifalı', 'mucize', 'bağışıklık', 'tedavi', 'iyi gelir', 'kanser', 'zayıflat', 'detoks', 'antioksidan', 'antibiyotik']
PEYNIR_YASAK = ['köy', 'doğal', 'geleneksel', 'çiftlik']
CTA = ['sipariş', 'satın al', 'hemen', 'sepete']
SUFFIX = ' – Almacı Pazarı'

rows = []; seo_t = collections.Counter(); seo_d = collections.Counter(); titles = collections.Counter()
for p in N:
    seo_t[(p['seo']['title'] or '').strip().lower()] += 1
    seo_d[(p['seo']['description'] or '').strip().lower()] += 1
    titles[p['title'].strip().lower()] += 1

for p in N:
    h, t = p['handle'], p['title']
    st, sd = p['seo']['title'], p['seo']['description']
    d = p['descriptionHtml'] or ''
    dt = text(d); pt, ph = rt((p['p'] or {}).get('value')); ut, uh = rt((p['u'] or {}).get('value'))
    allt = ' '.join([dt, pt, ut, st or '', sd or '']).lower()
    iss = []  # (kategori, öncelik, mesaj)
    # SEO başlık
    if not st: iss.append(('SEO başlık', 'Y', 'SEO başlığı boş; ürün adı kullanılıyor'))
    else:
        L = len(st)
        if L < 30 or L > 45: iss.append(('SEO başlık', 'O', f'SEO başlık {L} karakter (tema eki ile {L+len(SUFFIX)})'))
        if seo_t[st.strip().lower()] > 1: iss.append(('SEO başlık', 'Y', 'SEO başlığı başka üründe de aynı'))
    # meta açıklama
    if not sd: iss.append(('Meta açıklama', 'Y', 'Meta açıklama boş'))
    else:
        L = len(sd)
        if L < 140 or L > 165: iss.append(('Meta açıklama', 'O', f'Meta açıklama {L} karakter'))
        if not any(c in sd.lower() for c in CTA): iss.append(('Meta açıklama', 'D', 'Meta açıklamada harekete geçiren cümle yok'))
        if seo_d[sd.strip().lower()] > 1: iss.append(('Meta açıklama', 'Y', 'Meta açıklama başka üründe de aynı'))
    if titles[t.strip().lower()] > 1: iss.append(('Ürün adı', 'Y', 'Ürün adı başka aktif üründe de aynı'))
    # içerik
    w_d, w_all = wc(dt), wc(dt) + wc(pt) + wc(ut)
    if wc(dt) < 25: iss.append(('İçerik', 'Y', f'Açıklama çok kısa ({w_d} kelime)'))
    if not pt: iss.append(('İçerik', 'Y', '"Nasıl Hazırlanır" (custom.production) boş'))
    if not ut: iss.append(('İçerik', 'O', '"Nerede Kullanılır" (custom.usage) boş'))
    if w_all < 150: iss.append(('İçerik', 'O', f'Toplam metin ince ({w_all} kelime)'))
    if re.search(r'<h1', d, re.I): iss.append(('Başlık yapısı', 'Y', 'Açıklamada H1 var (sayfada ikinci H1)'))
    h3 = [x for lv, x in ph + uh if lv == 3]
    if (pt or ut) and not h3: iss.append(('AI-SEO', 'O', 'Soru biçiminde alt başlık (H3) yok'))
    elif h3 and sum(x.strip().endswith('?') for x in h3) < len(h3) / 2: iss.append(('AI-SEO', 'D', 'H3 başlıkların çoğu soru biçiminde değil'))
    first = re.search(r'<p[^>]*>(.*?)</p>', d, re.S)
    fp = text(first.group(1)) if first else ''
    if not fp.strip() or d.lstrip().startswith('<ul'): iss.append(('AI-SEO', 'O', 'Açıklama tanım cümlesiyle başlamıyor'))
    # yasak
    for w in YASAK:
        if re.search(r'\b' + w, allt): iss.append(('Uyum', 'Y', f'Yasak/riskli ifade: "{w}"'))
    if 'laboratuvar' in allt and not any(k in h for k in ('pul-biber', 'antep-fistik', 'fistik')): iss.append(('Uyum', 'Y', 'Yasak ifade: "laboratuvar"'))
    if 'peynir' in h:
        for w in PEYNIR_YASAK:
            if re.search(r'\b' + w, allt): iss.append(('Uyum', 'Y', f'Peynirde yasak nitelik: "{w}"'))
    if '—' in allt or '–' in allt: iss.append(('Yazım', 'D', 'Metinde uzun tire (— –) var'))
    # görsel
    imgs = [m for m in p['media']['nodes'] if m['mediaContentType'] == 'IMAGE']
    if not imgs: iss.append(('Görsel', 'Y', 'Görsel yok'))
    else:
        e = sum(1 for m in imgs if not (m['alt'] or '').strip())
        if e: iss.append(('Görsel', 'O', f'{e}/{len(imgs)} görselde alt metin boş'))
    # yapı
    if not p['collections']['nodes']: iss.append(('Site yapısı', 'Y', 'Hiçbir koleksiyonda değil'))
    links = len(re.findall(r'<a\s[^>]*href="/(products|collections)/', d))
    if links == 0: iss.append(('İç bağlantı', 'D', 'Açıklamada iç bağlantı yok'))
    if not p['category']: iss.append(('Merchant', 'O', 'Shopify ürün kategorisi boş (Google Shopping)'))
    if not (p['productType'] or '').strip(): iss.append(('Merchant', 'D', 'Ürün tipi boş'))
    if (p['totalInventory'] or 0) <= 0: iss.append(('Stok', 'O', 'Stok 0, sayfa "tükendi" görünüyor'))
    rows.append({'handle': h, 'title': t, 'kelime': w_all, 'issues': iss})

json.dump(rows, open('denetim-sonuc-2026-12-06.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Ürün:', len(rows))
c = collections.Counter(); ex = collections.defaultdict(list)
for r in rows:
    for k, o, m in r['issues']:
        key = (o, k, re.sub(r'\d+', 'N', m)); c[key] += 1
        if len(ex[key]) < 6: ex[key].append(r['handle'])
for (o, k, m), n in sorted(c.items(), key=lambda x: ('YOD'.index(x[0][0]), -x[1])):
    print(f'[{o}] {k}: {m} -> {n} ürün | {", ".join(ex[(o,k,m)])}')
print('Sorunsuz ürün:', sum(1 for r in rows if not r['issues']))
