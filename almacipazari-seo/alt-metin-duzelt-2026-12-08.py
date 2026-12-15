# Görsel alt metni düzeltme önerisi (2026-12-08). Shopify'a yazmaz.
# Çıktı: alt-metin-gonder-2026-12-08.json (fileUpdate girdisi) ve ekrana kontrol.
# Kaynak: canlı /products/<handle>.js taraması + Admin GraphQL media sorgusu (2026-12-08).
# Kural: alt metin görseli anlatır; sağlık, şifa, kür, diyet iddiası yok.
import json, sys
sys.stdout.reconfigure(encoding='utf-8')

# handle -> [(eski alt başı, yeni alt)]. Eski alt başı, bir üründe farklı görseller varsa ayırmak için.
YENI = {
 "corekotu": [("", "Paketli çörek otu sunumu, küçük siyah çörek otu tohumları.")],
 "uzum-besni-sari": [("", "Metal fincanda Besni sarı kuru üzümü ve arkada Almacı Pazarı paketi, iri ve kehribar renkli çekirdekli taneler.")],
 "sinameki": [("", "Paketli sinameki sunumu, kurutulmuş sinameki yaprakları.")],
 "andiz-pekmezi-630-gr": [("", "Cam kavanozda Almacı andız pekmezi ve tadım kasesi, siyah renkli ve yoğun kıvamlı pekmez.")],
 "karanfil": [("", "Tane karanfil yakın çekim, dolgun tomurcuklu bütün karanfil.")],
 "ada-cayi": [("", "Fincanda demlenmiş ada çayı, bütün dallı kurutulmuş ada çayı.")],
 "bamya-tohumu": [("", "Paketli kurutulmuş bamya tohumu sunumu.")],
 "sarimsak-tursusu": [("", "Yakından görünüm bütün baş sarımsak turşusu, dişleri ayrılmamış kelle sarımsakla kurulmuş.")],
 "keciboynuzu-tane": [("", "Yakından görünüm bütün keçiboynuzu, koyu kahverengi ve parlak yüzeyli etli harnup.")],
 "zerdecal-tane": [("", "Kuru zerdeçal kökü yakın çekim, yoğun sarı renkli bütün zerdeçal.")],
 "zencefil-tane": [("", "Kurutulmuş bütün zencefil kökü parçaları yakın çekim.")],
 "keten-tohumu": [("", "Tahta kaşıkta keten tohumu yakın çekim, parlak kızıl kahverengi bütün taneler.")],
 "zahter-cayi": [("", "Fincanda demlenmiş dağ kekiği (zahter) çayı.")],
 "misir-puskulu": [("", "Fincanda demlenmiş kızıl renkli mısır püskülü çayı.")],
 "rezene": [("Paketli", "Paketli rezene tohumu sunumu."), ("Fincanda", "Fincanda demlenmiş rezene çayı.")],
 "kiraz-sapi": [("", "Fincanda demlenmiş kiraz sapı çayı.")],
 "deve-gozu": [("", "Fincanda demlenmiş açlık otu (deve gözü) çayı.")],
 "sirke-vitamin-500-cc": [("", "Almacı Pazarı vitamin sirkesi şişeleri, yanında taze ayva ve kuru kuşburnu.")],
 "sirke-form-500-cc": [("", "Almacı Pazarı form sirkesi şişeleri, yanında kuru kayısı ve elma dilimleri.")],
 "hurma-acve-ozel-xl-1": [("", "Elde tutulan Acve hurması ve arka planda Türk kahvesi, siyah renkli ve yuvarlak Medine hurması.")],
 # uzum-antep-karasi ve uzum-cekirdeksiz-ozbek aynı görseli (43398927843628) paylaşıyor; tek alt metin ikisinde de görünür.
 "uzum-antep-karasi": [("", "Metal kasede saplı siyah kuru üzüm ve arkada Almacı Pazarı paketi.")],
 "uzum-cekirdeksiz-ozbek": [("", "Metal kasede saplı siyah kuru üzüm ve arkada Almacı Pazarı paketi.")],
 "uzum-sucuk-fistikli": [("", "Kesilmiş Antep fıstıklı üzüm sucuğu yakın çekim, boz iç fıstık dolgulu ve üzüm pekmezli.")],
 "keciboynuzu-pekmezi": [("", "Cam kavanozda Almacı keçiboynuzu pekmezi ve arka planda harnup meyveleri, koyu kıvamlı pekmez.")],
 "dut-pekmezi": [("", "Cam kavanozda Almacı dut pekmezi ve yanında kuru dut taneleri.")],
 # Hafif olanlar (diyet / sağlıklı / bebek maması); düzeltilmesi önerilir, karar kullanıcıda.
 "keciboynuzu-toz": [("", "Paketli keçiboynuzu tozu (harnup unu) sunumu, tatlılarda kakao yerine kullanılır.")],
 "kaju-cig": [("", "Kasede çiğ kaju yakın çekim, kavrulmamış ve tuzsuz fildişi rengi iri taneler.")],
 "bademici-cig-yerli-xl-1": [("", "Metal kasede çiğ badem içi ve arkada Almacı Pazarı paketi, tuzsuz ve kavrulmamış.")],
}

# Admin GraphQL'den 2026-12-08'de okunan media id ve eski alt metinleri.
MEDIA = json.load(open(__file__.replace('alt-metin-duzelt-2026-12-08.py', 'alt-metin-eski-2026-12-08.json'), encoding='utf-8'))

YASAK = ['bağışıklık','şifa','kür','diyet','sağlık','antibiyotik','öksürük','boğaz','kabız','bağırsak','sindirim',
         'metabolizma','ödem','şişkinlik','kan yapıcı','kansız','enerji','ağrı','süt art','gaz sanc','mama','doğal']
gonder, seen = [], set()
for h, kurallar in YENI.items():
    for m in MEDIA[h]:
        if m['id'] in seen:
            continue
        eski = m['alt'].strip()
        yeni = next(y for bas, y in kurallar if eski.startswith(bas))
        seen.add(m['id'])
        gonder.append({"id": m['id'], "alt": yeni, "_handle": h, "_eski": eski})
for g in gonder:
    kalan = [w for w in YASAK if w in g['alt'].lower()]
    assert not kalan, (g['_handle'], kalan)
json.dump(gonder, open(__file__.replace('.py', '').replace('duzelt', 'gonder') + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ürün:', len(YENI), '| görsel:', len(gonder))
for h in YENI:
    for a in sorted({g['alt'] for g in gonder if g['_handle'] == h}):
        print(f'{h}: {a} ({len(a)})')
