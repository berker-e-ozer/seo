# Düzeltme sonrası geniş terimlerle kalan ifadeleri listeler (bilinen zararsız kalıplar hariç).
import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
from tara import hits
N=json.load(open('../yedek-metin-alanlari-2026-12-09.json',encoding='utf-8'))
R={r['handle']:r for r in json.load(open('sonuc.json',encoding='utf-8'))}
OK=re.compile(r'aflatoksin|^Analiz|yabancı maddelerden arındır|maddelerden titizlikle arındır|arındırıl|arındırma|koruyucu(,| veya| ya da| kullan| katk| içer| eklen|suz)|Yapay koruyucu|eklem(ek|eyerek|enir|eyin|ek)|kükürt|teşekkür|Kürek|işe yarar|boğazı kaşındırır|damarlı|damarsız|aromayı güçlendir|güçlendirmek için|güçlendirir|kalp(?!.*sağl)|kilo(gram|lu| )|\d+ ?kilo|kemiksiz|çekirdeklerinden arındır|damar(lar)?ından',re.I)
seen={}
for p in N:
    r=R.get(p['handle'],{})
    if 'descriptionHtml' in r: p['descriptionHtml']=r['descriptionHtml']
    if 'production' in r: p['p']={'value':r['production']}
    if 'usage' in r: p['u']={'value':r['usage']}
    if 'seo' in r: p['seo']={'description':r['seo']}
    am={a['id']:a['alt'] for a in r.get('alts',[])}
    p['media']={'nodes':[{'id':m['id'],'alt':am.get(m['id'],m.get('alt'))} for m in p['media']['nodes']]}
    for f,s in dict.fromkeys(hits(p)):
        if OK.search(s): continue
        seen.setdefault((f,s),[]).append(p['handle'])
for (f,s),hs in seen.items(): print(','.join(hs[:4])+('…%d'%len(hs) if len(hs)>4 else ''),'|',f,'|',s[:200])
print(len(seen))
