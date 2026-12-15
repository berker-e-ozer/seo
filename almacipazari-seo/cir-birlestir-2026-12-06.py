# Çir kayısı taslağını aktif Kayısı Kabuk Zerdali ürününe taşır.
import json,sys
sys.stdout.reconfigure(encoding='utf-8')
b=json.load(open('yedek-aktif-etme-oncesi-2026-12-06.json',encoding='utf-8'))['data']['products']
b=b.get('nodes',b) if isinstance(b,dict) else b
P={p['handle']:p for p in b}
c=P['cir-kayisi']; z=P['kayisi-kabuk-zerdali']
d=c['descriptionHtml']
e1='ikiye bölünerek güneşte kurutulmuş</strong> kayısıdır.</p>'
assert d.count(e1)==1
d=d.replace(e1,e1[:-4]+' Koruyucu, kimyasal ya da katkı maddesi kullanmıyoruz.</p>')
e2='<strong>Paket:</strong> 1 kg ve 500 g.'; assert d.count(e2)==1
d=d.replace(e2,'<strong>Paket:</strong> 1 kg, 500 g ve 250 g.')
s=c['seo']['description']; e3='1 kg ve 500 g paketle sipariş verin.'; assert s.count(e3)==1
s=s.replace(e3,'1 kg, 500 g, 250 g paketle sipariş verin.').replace('atıştırmalık olarak tüketilir.','atıştırmalık olarak yenir.')
t=c['seo']['title']
print(len(t),len(s)); print(d); print(s)
for w in ['organik','laboratuvar','şifa','doğal','köy','—','–']:
    assert w not in (d+s+t).lower(), w
media=[{"originalSource":m['image']['url'].split('?')[0],"alt":m['image']['altText'],"mediaContentType":"IMAGE"} for m in c['media']['nodes']]
v={"draft":{"id":c['id'],"handle":"cir-kayisi-eski","status":"ARCHIVED"},
   "z":{"id":z['id'],"title":"Çir Kayısı","handle":"cir-kayisi","redirectNewHandle":True,"descriptionHtml":d,"seo":{"title":t,"description":s}},
   "media":media,
   "m":[{"ownerId":z['id'],"namespace":"custom","key":"production","type":"rich_text_field","value":c['production']['value']},
        {"ownerId":z['id'],"namespace":"custom","key":"usage","type":"rich_text_field","value":c['usage']['value']}]}
json.dump(v,open('cir-birlestir-gonder-2026-12-06.json','w',encoding='utf-8'),ensure_ascii=False)
print(json.dumps(v,ensure_ascii=True))
