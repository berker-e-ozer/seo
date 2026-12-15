# Sağlık iddiası taraması (ürün metin alanları). Kullanım: python tara.py <json>
import json, re, sys, html
sys.stdout.reconfigure(encoding='utf-8')
T = re.compile(r'bağışık|şifa|mucize|kabız|bağırsak|sindiri|iyi gel|kan yapıcı|kansız|antibiyotik|öksürük|boğaz|metabolizma|ödem(?!e)|şişkinli|süt art|gaz sanc|antioksidan|antiseptik|yağ yak|tokluk|akciğer|böbrek|probiyotik|sağlığ|sağlıklı|stres|uykusuz|rahat uyu|sakinleştir|rahatlatıcı|rahatlatan|aktif bileşen|etken madde|prostat|enerji deposu|enerji kaynağı|diyet|bebek|emziren|vücud|vücut|fayda|yarar|bitkisel kür|kürlerde|kür ve|arındırıcı|soğuk algınlığı|analiz|aflatoksin|laboratuvar|besleyici|cilt|cilde|detoks|zayıfla|huzur|mineral içeriği|şifalı|sağlık|fonksiyonel|açısından zengin|deposu|yatıştır|güçlendir|koruyucu etki|iyileştir|tedavi|kilo|kolesterol|tansiyon|şeker hastal|diyabet|kalp|damar|kemik|eklem|hormon|toksin|arındır', re.I)
EX = re.compile(r'hızlı ödeme')
def sents(t):
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+|\n+|•', t) if s.strip()]
def rt_text(v):
    r = json.loads(v); out = []
    def w(n):
        if n.get('type') in ('paragraph', 'heading'):
            out.append(''.join(c.get('value', '') for c in n.get('children', [])))
        for c in n.get('children', []):
            if c.get('type') not in ('text',): w(c)
    w(r); return '\n'.join(out)
def hits(p):
    res = []
    d = re.sub(r'<[^>]+>', ' ', html.unescape(p.get('descriptionHtml') or ''))
    for f, t in [('desc', d), ('p', rt_text(p['p']['value']) if p.get('p') else ''),
                 ('u', rt_text(p['u']['value']) if p.get('u') else ''),
                 ('seo', (p.get('seo') or {}).get('description') or '')]:
        for s in sents(t):
            if T.search(s) and not EX.search(s):
                res.append((f, s))
    for m in (p.get('media') or {}).get('nodes', []):
        a = m.get('alt') or ''
        if T.search(a): res.append(('alt', a))
    return res
if __name__ == '__main__':
    N = json.load(open(sys.argv[1], encoding='utf-8'))
    tot = 0; prods = 0
    for p in N:
        h = hits(p)
        seen = []
        for x in h:
            if x not in seen: seen.append(x)
        if seen:
            prods += 1; tot += len(seen)
            if len(sys.argv) > 2:
                print('##', p['handle'])
                for f, s in seen: print(' ', f, '|', s)
    print('urun', prods, 'cumle', tot)
