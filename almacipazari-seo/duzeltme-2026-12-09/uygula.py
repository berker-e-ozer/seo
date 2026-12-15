# Düzeltmeleri yedek veriye uygular, sonucu dosyaya yazar. Shopify'a yazmaz.
# Girdi: ../yedek-metin-alanlari-2026-12-09.json, degisiklik.py, ../alt-metin-gonder-2026-12-08.json
# Çıktı: sonuc.json (yüklenecek alanlar), rapor.md (önce/sonra), eslesmeyen.txt
import json, re, sys, html, copy
sys.stdout.reconfigure(encoding='utf-8')
from rt import delete_units
from degisiklik import E, ALT_YENI, SEO
from tara import T as CLAIM, hits

N = json.load(open('../yedek-metin-alanlari-2026-12-09.json', encoding='utf-8'))
ALT8 = {x['id']: x['alt'] for x in json.load(open('../alt-metin-gonder-2026-12-08.json', encoding='utf-8'))}
EXEMPT = re.compile(r'^(antep-fistik|pul-biber|ipek-pul|psikopat-pul|toz-biber|isot|aci-pul-biber-seti|pul-biberle-tanisma)')
LAB = lambda u: 'aboratuvar' in u or (u.lstrip().startswith('•') and re.search(r'test|etken madde', u, re.I))

def flex(s):
    words = s.split()
    return r'(?:\s|&nbsp;|<[^>]+>)*'.join(re.escape(w) for w in words)

def rt_sub(node, old, new):
    """Paragraf/başlık düğümünde eski metni bulur, yenisiyle değiştirir. Bulursa True."""
    kids = node.get('children', [])
    if not kids or any('value' not in c for c in kids):
        return False
    text = ''.join(c['value'] for c in kids)
    m = re.search(r'\s+'.join(re.escape(w) for w in old.split()), text)
    if not m:
        return False
    a, b = m.start(), m.end()
    if not new:
        while b < len(text) and text[b] == ' ':
            b += 1
    owner = []
    for i, c in enumerate(kids):
        owner += [i] * len(c['value'])
    vals = [''] * len(kids)
    for k, ch in enumerate(text):
        if k == a:
            vals[owner[a]] += new
        if a <= k < b:
            continue
        vals[owner[k]] += ch
    if a == len(text):
        vals[-1] += new
    nk = []
    for c, v in zip(kids, vals):
        if v:
            c = dict(c); c['value'] = v; nk.append(c)
    if nk:
        nk[-1]['value'] = nk[-1]['value'].rstrip() if not nk[-1]['value'].strip() == '' else nk[-1]['value']
    node['children'] = [c for c in nk if c['value'].strip() or len(nk) == 1]
    return True

def empty(node):
    return node['type'] in ('paragraph',) and not ''.join(c.get('value', '') for c in node.get('children', [])).strip()

def heading_op(root, old, new):
    ch = root['children']
    for i, n in enumerate(ch):
        if n['type'] == 'heading' and ''.join(c.get('value', '') for c in n['children']).strip() == old:
            if new is not None:
                n['children'] = [dict(n['children'][0], value=new)]
            else:
                j = i + 1
                while j < len(ch) and ch[j]['type'] != 'heading':
                    j += 1
                del ch[i:j]
            return True
    return False

def tidy(root):
    ch = [n for n in root['children'] if not empty(n)]
    # içeriği kalmayan "...:" giriş paragrafını sil
    out = []
    for i, n in enumerate(ch):
        t = ''.join(c.get('value', '') for c in n.get('children', [])).strip()
        nxt = ch[i + 1] if i + 1 < len(ch) else None
        nt = ''.join(c.get('value', '') for c in (nxt or {}).get('children', [])).strip() if nxt else ''
        if n['type'] == 'paragraph' and t.endswith(':') and not nt.startswith('•'):
            continue
        out.append(n)
    root['children'] = out

res, rapor, miss = [], [], []
for p in N:
    h = p['handle']
    new = {'id': p['id'], 'handle': h}
    log = []
    rp = json.loads(p['p']['value']) if p.get('p') else None
    ru = json.loads(p['u']['value']) if p.get('u') else None
    desc = p['descriptionHtml'] or ''
    # 1. laboratuvar
    if rp and not EXEMPT.search(h):
        for par in rp['children']:
            if par['type'] == 'paragraph':
                for g in delete_units(par, LAB):
                    log.append(('p', g, ''))
    # 2. tablo
    for row in E.get(h, []):
        if row[0] == 'DESC=':
            log.append(('desc', re.sub(r'<[^>]+>', ' ', desc).strip()[:300] + ' …', row[1])); desc = row[1]; continue
        if row[0] == 'H':
            ok = (ru and heading_op(ru, row[1], row[2])) or (rp and heading_op(rp, row[1], row[2]))
            (log.append(('başlık', row[1], row[2] or '(bölüm silindi)')) if ok else miss.append((h,) + row))
            continue
        f, old, nw = row
        ok = False
        if f == 'desc':
            d2, k = re.subn(flex(old) + (r'\s*' if not nw else ''), nw, desc, count=1)
            if k: desc = d2; ok = True
        else:
            root = rp if f == 'p' else ru
            for n in (root or {}).get('children', []):
                if rt_sub(n, old, nw):
                    ok = True; break
        (log.append((f, old, nw)) if ok else miss.append((h, f, old)))
    for r in (rp, ru):
        if r: tidy(r)
    if desc != (p['descriptionHtml'] or ''): new['descriptionHtml'] = desc
    if rp is not None and json.dumps(rp, ensure_ascii=False) != json.dumps(json.loads(p['p']['value']), ensure_ascii=False):
        new['production'] = json.dumps(rp, ensure_ascii=False)
    if ru is not None and json.dumps(ru, ensure_ascii=False) != json.dumps(json.loads(p['u']['value']), ensure_ascii=False):
        new['usage'] = json.dumps(ru, ensure_ascii=False)
    # 3. meta
    if h in SEO:
        old = (p.get('seo') or {}).get('description') or ''
        new['seo'] = SEO[h]; log.append(('meta', old, SEO[h]))
    # 4. alt
    alts = []
    for m in p['media']['nodes']:
        a = m.get('alt') or ''
        na = ALT8.get(m['id'])
        if na is None and h in ALT_YENI and CLAIM.search(a):
            na = ALT_YENI[h]
        if na and na != a:
            alts.append({'id': m['id'], 'alt': na})
    if alts:
        new['alts'] = alts
        for a0 in sorted({m.get('alt') for m in p['media']['nodes'] if m['id'] in {x['id'] for x in alts}}):
            log.append(('alt', a0, alts[0]['alt'] if len({x['alt'] for x in alts}) == 1 else ' / '.join(sorted({x['alt'] for x in alts}))))
    if len(new) > 2:
        res.append(new)
        rapor.append((h, log))

json.dump(res, open('sonuc.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
with open('eslesmeyen.txt', 'w', encoding='utf-8') as f:
    for m in miss: f.write(' | '.join(str(x) for x in m) + '\n')
with open('rapor.md', 'w', encoding='utf-8') as f:
    for h, log in rapor:
        f.write(f'### {h}\n\n')
        for fld, o, n in log:
            f.write(f'- {fld}: "{o}" → ' + (f'"{n}"' if n else '(silindi)') + '\n')
        f.write('\n')

# Özet ve kalan iddia taraması
print('degisen urun', len(res))
for k in ['descriptionHtml', 'production', 'usage', 'seo', 'alts']:
    print(k, sum(1 for r in res if k in r))
print('eslesmeyen', len(miss))
for m in miss: print('  ', m)
seo_len = [(h, len(s)) for h, s in SEO.items() if not 150 <= len(s) <= 160]
print('meta uzunluk disi', seo_len)
# yeniden tara
byh = {r['handle']: r for r in res}
kalan = []
for p in N:
    q = copy.deepcopy(p); r = byh.get(p['handle'], {})
    if 'descriptionHtml' in r: q['descriptionHtml'] = r['descriptionHtml']
    if 'production' in r: q['p'] = {'value': r['production']}
    if 'usage' in r: q['u'] = {'value': r['usage']}
    if 'seo' in r: q['seo'] = {'description': r['seo']}
    am = {a['id']: a['alt'] for a in r.get('alts', [])}
    q['media'] = {'nodes': [{'id': m['id'], 'alt': am.get(m['id'], m.get('alt'))} for m in p['media']['nodes']]}
    for f, s in dict.fromkeys(hits(q)):
        if EXEMPT.search(p['handle']) and re.search(r'aflatoksin|analiz|laboratuvar', s, re.I):
            continue
        kalan.append((p['handle'], f, s))
with open('kalan.txt', 'w', encoding='utf-8') as f:
    for k in kalan: f.write(' | '.join(k) + '\n')
print('kalan', len(kalan))
