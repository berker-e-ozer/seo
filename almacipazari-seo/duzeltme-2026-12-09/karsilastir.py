import json,re,sys,difflib
T=sys.argv[1]; files=sys.argv[2:]
live={}
for f in files:
    for p in json.load(open(T+'/'+f,encoding='utf-8'))['data']['products']['nodes']: live[p['id']]=p
s=json.load(open('sonuc.json',encoding='utf-8'))
b={p['id']:p for p in json.load(open('../yedek-metin-alanlari-2026-12-09.json',encoding='utf-8'))}
alt={a['id']:a['alt'] for a in json.load(open('parti/alt.json',encoding='utf-8'))}
print('canli',len(live),'sonuc',len(s),'yedek',len(b),'yedek alanlari',list(next(iter(b.values()))),'eksik',set(b)-set(live),'yeni',set(live)-set(b))
def nj(v): return json.loads(v) if v else None
def diff(a,c):
    o=[]
    for t,i,j,k,l in difflib.SequenceMatcher(None,a,c,autojunk=False).get_opcodes():
        if t!='equal': o.append((a[max(0,i-25):j+15],c[max(0,k-25):l+15]))
    return o[:5]
n=bad=0
S={x['id']:x for x in s}
def val(p,k):
    m=p.get(k); return m.get('value') if isinstance(m,dict) else m
keys=set().union(*[set(x) for x in s]); print(keys)
for i,p in live.items():
    x=S.get(i,{}); o=b.get(i,{})
    for k in ('production','usage'):
        src='HEDEF' if x.get(k) else 'YEDEK'
        e=x.get(k) or val(o,k[0]); n+=1
        if nj(e)!=nj(val(p,k)):
            bad+=1; print('FARK',src,p['handle'],k,diff(json.dumps(nj(e),ensure_ascii=False),json.dumps(nj(val(p,k)),ensure_ascii=False)))
    e=x.get('descriptionHtml') or o.get('descriptionHtml'); n+=1
    if e!=p['descriptionHtml']: bad+=1; print('FARK desc',p['handle'],diff(e or '',p['descriptionHtml']))
    sd=x.get('seoDescription') or x.get('seo') 
    if isinstance(sd,dict): sd=sd.get('description')
    e=sd or (o.get('seo') or {}).get('description'); n+=1
    if e!=p['seo']['description']: bad+=1; print('FARK seo',p['handle'],diff(e or '',p['seo']['description'] or ''))
L={m['id']:m['alt'] for p in live.values() for m in p['media']['nodes'] if m}
for i,a in alt.items():
    n+=1
    if L.get(i)!=a: bad+=1; print('FARK alt',i,a,'|',L.get(i))
print('karsilastirilan',n,'fark',bad)
print('--- iddia taramasi')
rx=re.compile(r'laboratuv|organik|şifa|bağışıklı|sağlıklı|sağlığ|antioksidan|tedavi|iyi gel|enerji (ver|kayna|dolu|at)|hastalı|kolesterol|sindirim|metaboliz|zayıfla|besleyici|rahatlat|sakinleş|uyku|detoks|ödem|kalp|kanser|iltihap|öksürü|boğaz',re.I)
for p in live.values():
    for k,t in (('p',' '.join(re.findall(r'"value": "(.*?)"',json.dumps(nj(val(p,'production')),ensure_ascii=False)))),('u',' '.join(re.findall(r'"value": "(.*?)"',json.dumps(nj(val(p,'usage')),ensure_ascii=False)))),('d',re.sub('<[^>]+>',' ',p['descriptionHtml'])),('seo',p['seo']['description'] or ''),('alt',' '.join({m.get('alt') or '' for m in p['media']['nodes']}))):
        for m in rx.finditer(t): print(p['handle'],k,'|',t[max(0,m.start()-50):m.end()+40].replace('\n',' '))
