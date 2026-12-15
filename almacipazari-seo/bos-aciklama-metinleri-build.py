# Açıklaması boş 4 ürün için taslak (2026-11-26). Kaynak: kullanıcının 26.11 cevapları.
# Fıstıklı Kurabiye kullanıcı kararıyla sonraya bırakıldı.
import json, pathlib

L = lambda h, t: f'<a href="/products/{h}">{t}</a>'

urunler = [
 dict(id="gid://shopify/Product/10251324916012", handle="koy-leblebisi", title="Köy Leblebisi",
  seo_title="Köy Leblebisi, Kumda Kavrulmuş",
  meta="Köy usulü, kumda kavrulmuş leblebi. 250 g, 500 g ve 1 kg paketler. Gaziantep'ten Almacı Pazarı ile kapınıza gelir.",
  alt="Kumda kavrulmuş köy leblebisi, metal kasede",  # 27.11: 250 g / 500 g / 1 kg varyantları eklendi
  html="<p>Köy Leblebisi, nohudun köy usulü kumda kavrulmasıyla yapılan leblebidir. Çerez olarak tek başına ya da kuruyemiş karışımlarında yenir.</p>"
       "<p><strong>Paket:</strong> 250 g, 500 g ve 1 kg.</p>"
       "<p>Farklı leblebi çeşitlerimiz: " + L("leblebi-citir", "Leblebi Çıtır") + ", " + L("leblebi-sari-tuzlu", "Leblebi Sarı Tuzlu") +
       " ve " + L("leblebi-tuzsuz-dagli", "Leblebi Tuzsuz Dağlı XL") + ".</p>"),

 dict(id="gid://shopify/Product/10251325702444", handle="nar-sirkesi", title="Nar Sirkesi",
  seo_title="Nar Sirkesi, Doğal Mayalanmış 500 ml",
  meta="Nar suyunun doğal yolla mayalanmasıyla yapılan nar sirkesi. 500 ml cam şişe. Salata sosu ve marinasyon için.",
  alt="500 ml cam şişede Almacı nar sirkesi ve bardakta nar sirkesi",
  html="<p>Nar Sirkesi, nar suyunun doğal yolla mayalanmasıyla yapılır. İçinde nardan başka doğal olmayan bir şey yok. 500 ml cam şişede gönderiyoruz.</p>"
       "<p>Salata sosunda, zeytinyağıyla birlikte ve et marinasyonunda kullanabilirsiniz.</p>"
       "<h3>Nar sirkesi ile nar ekşisi aynı şey mi?</h3>"
       "<p>Hayır. Nar sirkesi nar suyunun mayalanmasıyla oluşur; akışkandır ve sirke gibi ekşidir. "
       + L("nar-eksisi", "Nar ekşisi") + " ise nar suyunun kaynatılıp koyulaştırılmasıyla yapılır; koyu kıvamlı, hem ekşi hem hafif tatlıdır.</p>"
       "<p>Diğer sirkelerimiz: " + L("sirke-uzum-500-cc", "Üzüm Sirkesi") + ", " + L("sirke-elma-500-cc", "Elma Sirkesi") + " ve " + L("sirke-alic-500-cc", "Alıç Sirkesi") + ".</p>"),

 dict(id="gid://shopify/Product/10251325800748", handle="salata-baharati", title="Salata Baharatı",
  seo_title="Salata Baharatı: Nane, Sumak, Kekik Karışımı",
  meta="Nane, sumak, biberiye, kekik, tuz ve biberden hazırlanan salata baharatı. 150 g, 250 g, 500 g ve 1 kg paketler.",
  alt="Kaşıkta nane, sumak ve kekikli salata baharatı karışımı",
  html="<p>Salata Baharatı, salataya tek seferde eklenen hazır bir karışım. Nane ve kekik koku verir, sumak ekşilik katar, tuz ve biber tadı tamamlar.</p>"
       "<p><strong>İçindekiler:</strong> nane, sumak, biberiye, kekik çeşitleri, tuz, biber.</p>"
       "<p>Çoban salatası, gavurdağı salatası, mevsim salatası ve haşlanmış patatese serpebilirsiniz. Zeytinyağı ve "
       + L("nar-eksisi", "nar ekşisi") + " ile karıştırıp sos olarak da kullanılır.</p>"
       "<p><strong>Paket:</strong> 150 g, 250 g, 500 g ve 1 kg.</p>"
       "<p>Karışımdaki baharatları tek tek almak isterseniz: " + L("sumak-toz", "Sumak") + ", " + L("kuru-nane", "Kuru Nane") + " ve " + L("kekik", "Kekik") + ".</p>"),

 dict(id="gid://shopify/Product/10251326193964", handle="tahin", title="Tahin Cam Kavanoz",
  seo_title="Tek Kavrulmuş Tahin, 600 g Cam Kavanoz",
  meta="Tek kavrulmuş tahin, 600 g cam kavanozda. Almacı için yaptırıyoruz. Pekmezle kahvaltıda, humusta ve tatlılarda kullanılır.",
  alt="Almacı tahin cam kavanozu ve kaşıktan akan tahin",
  html="<p>Tek kavrulmuş tahin, 600 g cam kavanozda. Tahinimizi Almacı için yaptırıyoruz. Susamı tek kavruluyor; rengi tam kıvamında, lezzeti yumuşaktır.</p>"
       "<p>Kahvaltıda pekmezle karıştırıp yiyebilir, humusta, tahinli çörekte ve tatlılarda kullanabilirsiniz.</p>"
       "<p>Tahin-pekmez için: " + L("uzum-pekmezi-kati", "Üzüm Pekmezi Katı") + ", " + L("dut-pekmezi", "Dut Pekmezi") + " ve " + L("keciboynuzu-pekmezi", "Keçiboynuzu Pekmezi") + ".</p>"),
]

if __name__ == "__main__":
    d = pathlib.Path(__file__).parent
    for u in urunler:
        assert len(u["meta"]) <= 160 and len(u["seo_title"]) <= 45, u["handle"]
    json.dump(urunler, open(d / "bos-aciklama-metinleri-2026-11-26.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md = ["# Açıklaması boş ürünler için taslak (2026-11-26)\n\nOnay için. Henüz hiçbir ürün değişmedi. Fıstıklı Kurabiye sonraya bırakıldı.\n"]
    for u in urunler:
        md.append(f"\n## {u['title']}\n\n`/products/{u['handle']}`\n\n**SEO başlığı:** {u['seo_title']} – Almacı Pazarı\n\n**Meta açıklama ({len(u['meta'])} karakter):** {u['meta']}\n\n**İlk görsel alt metni:** {u['alt']}\n\n```html\n{u['html']}\n```\n")
    (d / "bos-aciklama-metinleri-taslak-2026-11-26.md").write_text("".join(md), encoding="utf-8")
    print("ok")
