import json
p=json.load(open('plan-aktif-2026-12-06.json',encoding='utf-8'))
c=json.load(open('canli-varyant-2026-12-06.json',encoding='utf-8'))
hedef={h:{r['v']:(r['fiyat'],r['stok']) for r in x['satir']} for h,x in p.items() if x['aktif']}
hedef['kayisi-kabuk-zerdali']={'1 Kg':(1100,100),'500 Gr':(550,100),'250 Gr':(275,100)}
assert set(hedef)==set(c),(set(hedef)^set(c))
fiyat={};qty=[];hata=[]
for h,(pid,vs) in c.items():
    titles={v[0] for v in vs}
    if titles!=set(hedef[h]): hata.append((h,titles,set(hedef[h])))
    up=[]
    for t,vid,inv,q in vs:
        f,s=hedef[h][t]
        up.append({"id":"gid://shopify/ProductVariant/"+vid,"price":str(f)})
        if q!=s: qty.append({"inventoryItemId":"gid://shopify/InventoryItem/"+inv,"locationId":"gid://shopify/Location/97996603692","quantity":s,"changeFromQuantity":q})
    fiyat[h]=(pid,up)
print("hata",hata)
keys=list(fiyat)
sig=",".join(f"$p{i}:ID!,$v{i}:[ProductVariantsBulkInput!]!" for i in range(len(keys)))
body="".join(f"a{i}:productVariantsBulkUpdate(productId:$p{i},variants:$v{i}){{userErrors{{field message}}}} " for i in range(len(keys)))
var={}
for i,h in enumerate(keys): var[f"p{i}"]=fiyat[h][0]; var[f"v{i}"]=fiyat[h][1]
json.dump({"query":f"mutation({sig}){{{body}}}","variables":var},open('aktif-adim3-fiyat.json','w'),ensure_ascii=True)
json.dump({"input":{"name":"available","reason":"correction","quantities":qty}},open('aktif-adim3-stok.json','w'),ensure_ascii=True)
print(len(keys),"urun",sum(len(v[1]) for v in fiyat.values()),"varyant fiyat",len(qty),"stok")
