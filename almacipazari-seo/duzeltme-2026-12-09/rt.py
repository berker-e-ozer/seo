# Rich text yardımcıları: paragraf içinde cümle/madde birimi silme ve ifade değiştirme.
# Bold/italic düğüm sınırlarını korur. Shopify'a yazmaz.
import json, re

def units(text):
    """Metni silinebilir birimlere böler: madde (•) ya da cümle. (başlangıç, bitiş) listesi."""
    out = []
    if '•' in text:
        idx = [m.start() for m in re.finditer('•', text)]
        if idx[0] > 0:
            out += sentence_units(text, 0, idx[0])
        for a, b in zip(idx, idx[1:] + [len(text)]):
            out.append((a, b))
    else:
        out = sentence_units(text, 0, len(text))
    return out

def sentence_units(text, s, e):
    res = []
    for m in re.finditer(r'.*?(?:[.!?](?=\s|$)|$)\s*', text[s:e], re.S):
        if m.end() > m.start():
            res.append((s + m.start(), s + m.end()))
    return res

def delete_units(par, pred):
    """par: rich text paragraph. pred(unit_text)->bool. Silinen birim metinlerini döndürür."""
    kids = par.get('children', [])
    if any('value' not in c for c in kids):
        return []
    text = ''.join(c['value'] for c in kids)
    owner = []
    for i, c in enumerate(kids):
        owner += [i] * len(c['value'])
    kill = [False] * len(text)
    gone = []
    for a, b in units(text):
        u = text[a:b]
        if pred(u):
            gone.append(u.strip())
            for k in range(a, b):
                kill[k] = True
    if not gone:
        return []
    vals = [''] * len(kids)
    for k, ch in enumerate(text):
        if not kill[k]:
            vals[owner[k]] += ch
    new = []
    for c, v in zip(kids, vals):
        if v:
            c = dict(c); c['value'] = v; new.append(c)
    # boşluk düzeni
    if new:
        full = ''.join(c['value'] for c in new)
        fixed = re.sub(r'\n{3,}', '\n\n', full).strip()
        if fixed != full:
            # yalnız ilk/son düğüm baş-son boşluğu ve fazla satır
            for c in new:
                c['value'] = re.sub(r'\n{3,}', '\n\n', c['value'])
            new[0]['value'] = new[0]['value'].lstrip()
            new[-1]['value'] = new[-1]['value'].rstrip()
            new = [c for c in new if c['value']]
    par['children'] = new
    return gone

def plain(par):
    return ''.join(c.get('value', '') for c in par.get('children', []))
