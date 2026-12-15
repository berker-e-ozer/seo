# Pul biber açıklama taslakları (2026-11-26). Tek kaynak: bu dosya.
# Çıktı: pul-biber-metinleri-taslak-2026-11-26.md (onay için) ve .json (uygulama için).
import json, pathlib

P = "/products/"
L = lambda h, t: f'<a href="{P}{h}">{t}</a>'
KOL = '<a href="/collections/pul-biberler">Pul Biberler</a>'

URETIM = ("<p>Biberi Gaziantep yöresinden alıyor, pul biberi kendimiz yapıyoruz. "
          "Erken hasat zeytinyağı ve çok az tuzla hazırlıyor, aflatoksin analizi yaptırıyoruz.</p>")
URETIM_CAM = ("<p>Paketli ürünle aynı biberden, aynı tarifle hazırlanır: Gaziantep yöresinin biberi, "
              "erken hasat zeytinyağı ve çok az tuz. Aflatoksin analizi yaptırıyoruz.</p>")
ICINDE = "<p><strong>İçindekiler:</strong> kırmızı biber, erken hasat zeytinyağı, tuz.</p>"
PAKET = "<p><strong>Paket:</strong> 250 g, 500 g ve 1 kg."

urunler = [
 # ---------- Paketli ürünler ----------
 dict(id="gid://shopify/Product/9327272132908", handle="pul-biber-aci-ev-tipi", title="Pul Biber Acı Ev Tipi",
  html="<p>Acı Ev Tipi, ince çekilmiş acı pul biberimiz. Taneleri küçük olduğu için yemeğe ve yağa kolay karışır. "
       "Lahmacun, mercimek çorbası ve çiğ köfte için uygundur.</p>" + URETIM + ICINDE +
       PAKET + " Denemek isterseniz " + L("pul-biber-aci-ev-tipi-cam-baharatlik-100gr", "100 g cam baharatlık") + " da var.</p>"
       "<p>Daha iri taneli acı pul biber için " + L("ipek-pul-biber-aci", "İpek Pul Biber Acı") +
       ", daha acısı için " + L("psikopat-pul-biber-cok-aci", "Psikopat Pul Biber") + ".</p>",
  meta="İnce çekilmiş acı pul biber. Gaziantep yöresinin biberinden, erken hasat zeytinyağı ve az tuzla yapıyoruz. Aflatoksin analizli. 250 g, 500 g, 1 kg."),

 dict(id="gid://shopify/Product/9327272395052", handle="pul-biber-tatli-ev-tipi", title="Pul Biber Tatlı Ev Tipi",
  html="<p>Tatlı Ev Tipi, acısız ve ince çekilmiş pul biberimiz. Yemeğe acı katmadan kırmızı renk ve biber tadı verir. "
       "Salatada, köfte harcında ve yumurtada kullanabilirsiniz; acı yemeyenlerin de olduğu sofralar için uygundur.</p>" + URETIM + ICINDE +
       PAKET + " Denemek isterseniz " + L("pul-biber-tatli-ev-tipi-cam-baharatlik-100gr", "100 g cam baharatlık") + " da var.</p>"
       "<p>Acılı hâli " + L("pul-biber-aci-ev-tipi", "Pul Biber Acı Ev Tipi") + ", toz hâli " + L("toz-biber-tatli", "Toz Biber Tatlı") + ".</p>",
  meta="Acısız, ince çekilmiş tatlı pul biber. Gaziantep yöresinin biberinden, erken hasat zeytinyağı ve az tuzla yapıyoruz. Aflatoksin analizli."),

 dict(id="gid://shopify/Product/9327272231212", handle="ipek-pul-biber-aci", title="İpek Pul Biber Acı",
  html="<p>İpek Pul Biber, iri çekilmiş acı pul biberimiz. Taneleri ev tipinden büyüktür ve yemeğin üstüne serpildiğinde görünür kalır. "
       "Bu yüzden daha çok süsleme için kullanılır; salatanın, dürümün ve yemeklerin üstüne serpebilirsiniz.</p>" + URETIM + ICINDE +
       PAKET + " Denemek isterseniz " + L("pul-biber-ipek-aci-cam-baharatlik-100gr", "100 g cam baharatlık") + " da var.</p>"
       "<p>Aynı acılıkta ama ince çekilmiş pul biber için " + L("pul-biber-aci-ev-tipi", "Pul Biber Acı Ev Tipi") + ".</p>",
  meta="İri çekilmiş acı pul biber. Yemeğin üstünde görünür kalır. Gaziantep yöresinin biberinden, erken hasat zeytinyağı ve az tuzla. Aflatoksin analizli."),

 dict(id="gid://shopify/Product/9327272329516", handle="psikopat-pul-biber-cok-aci", title="Psikopat Pul Biber (Çok Acı)",
  html="<p>Psikopat, çok acı ve ince çekilmiş pul biberimiz. Acılığı tamamen kullandığımız biberin cinsinden gelir; "
       "içinde biber, zeytinyağı ve tuzdan başka bir şey yok. Acı Ev Tipi'nden belirgin şekilde daha acıdır, az miktarla başlamanızı öneririz.</p>"
       + URETIM + ICINDE +
       PAKET + " Denemek isterseniz " + L("pul-biber-psikopat-aci-cam-baharatlik-100gr", "100 g cam baharatlık") + " da var.</p>"
       "<p>Daha yumuşak bir acı için " + L("pul-biber-aci-ev-tipi", "Pul Biber Acı Ev Tipi") + ".</p>",
  meta="Çok acı, ince çekilmiş pul biber. Acılığı biberin cinsinden gelir. Erken hasat zeytinyağı ve az tuzla yapıyoruz. Aflatoksin analizli."),

 dict(id="gid://shopify/Product/9327272493356", handle="toz-biber-aci", title="Toz Biber Acı",
  html="<p>Toz Biber Acı, acı kırmızı biberin toz hâlinde çekilmiş şekli. Pul biber gibi tane bırakmaz; sosa, çorbaya ve köfte harcına tamamen karışır.</p>"
       + URETIM + ICINDE +
       PAKET + " Denemek isterseniz " + L("toz-biber-aci-cam-baharatlik-100gr", "100 g cam baharatlık") + " da var.</p>"
       "<p>Acısız hâli " + L("toz-biber-tatli", "Toz Biber Tatlı") + ", pul hâli " + L("pul-biber-aci-ev-tipi", "Pul Biber Acı Ev Tipi") + ".</p>",
  meta="Acı kırmızı toz biber. Sosa, çorbaya ve köfte harcına tamamen karışır. Gaziantep yöresinin biberinden, zeytinyağı ve az tuzla. Aflatoksin analizli."),

 dict(id="gid://shopify/Product/9327272689964", handle="toz-biber-tatli", title="Toz Biber Tatlı",
  html="<p>Toz Biber Tatlı, acısız kırmızı biberin toz hâli. Yemeğe acı katmadan kırmızı renk ve biber tadı verir. "
       "Mantı ve köfte sosu, köfte harcı ve salçalı yemekler için uygundur.</p>" + URETIM + ICINDE +
       PAKET + " Denemek isterseniz " + L("toz-biber-tatli-cam-baharatlik-100gr", "100 g cam baharatlık") + " da var.</p>"
       "<p>Acılı hâli " + L("toz-biber-aci", "Toz Biber Acı") + ", pul hâli " + L("pul-biber-tatli-ev-tipi", "Pul Biber Tatlı Ev Tipi") + ".</p>",
  meta="Acısız tatlı toz biber. Yemeğe acı katmadan renk ve biber tadı verir. Gaziantep yöresinin biberinden, zeytinyağı ve az tuzla. Aflatoksin analizli."),

 dict(id="gid://shopify/Product/9327272591660", handle="isot-biber-orta-aci", title="İsot Biber Orta Acı",
  html="<p>İsotu kendimiz yapıyoruz. Urfa isotu kadar koyulaştırmıyoruz; rengi mor kalır, acısı ortadır. "
       "Çiğ köfte, kebap, acılı ezme ve yoğurtlu mezeler için uygundur.</p>" + URETIM + ICINDE +
       PAKET + "</p><p>Daha acı bir pul biber için " + L("pul-biber-aci-ev-tipi", "Pul Biber Acı Ev Tipi") + ".</p>",
  meta="Kendi yaptığımız orta acı isot biber. Urfa isotu kadar koyulaştırmadan, mor renkte tutuyoruz. Erken hasat zeytinyağı ve az tuzla. 250 g, 500 g, 1 kg."),

 # ---------- Cam baharatlık 100 g ----------
 dict(id="gid://shopify/Product/10309549687084", handle="pul-biber-aci-ev-tipi-cam-baharatlik-100gr", title="Pul Biber Acı Ev Tipi (Cam Baharatlık 100gr)",
  html="<p>İnce çekilmiş acı pul biberimizin 100 g cam baharatlıktaki hâli. Tezgâhta ve sofrada kullanmak ya da çeşidi tanımak için uygun boy.</p>"
       + URETIM_CAM + ICINDE +
       "<p>Beğendiyseniz " + L("pul-biber-aci-ev-tipi", "250 g, 500 g ve 1 kg paketleri") + " de var.</p>",
  meta="İnce çekilmiş acı pul biber, 100 g cam baharatlıkta. Erken hasat zeytinyağı ve az tuzla, Gaziantep yöresinin biberinden. Aflatoksin analizli."),

 dict(id="gid://shopify/Product/10309564006700", handle="pul-biber-tatli-ev-tipi-cam-baharatlik-100gr", title="Pul Biber Tatlı Ev Tipi (Cam Baharatlık 100gr)",
  html="<p>Acısız, ince çekilmiş tatlı pul biberimizin 100 g cam baharatlıktaki hâli. Yemeğe acı katmadan renk ve biber tadı verir.</p>"
       + URETIM_CAM + ICINDE +
       "<p>Beğendiyseniz " + L("pul-biber-tatli-ev-tipi", "250 g, 500 g ve 1 kg paketleri") + " de var.</p>",
  meta="Acısız tatlı pul biber, 100 g cam baharatlıkta. Erken hasat zeytinyağı ve az tuzla, Gaziantep yöresinin biberinden. Aflatoksin analizli."),

 dict(id="gid://shopify/Product/10309564530988", handle="pul-biber-ipek-aci-cam-baharatlik-100gr", title="Pul Biber İpek Acı (Cam Baharatlık 100gr)",
  html="<p>İri çekilmiş acı pul biberimizin 100 g cam baharatlıktaki hâli. Taneleri ev tipinden büyüktür; salatayı, dürümü ve yemekleri süslemek için üstlerine serpebilirsiniz.</p>"
       + URETIM_CAM + ICINDE +
       "<p>Beğendiyseniz " + L("ipek-pul-biber-aci", "250 g, 500 g ve 1 kg paketleri") + " de var.</p>",
  meta="İri çekilmiş İpek acı pul biber, 100 g cam baharatlıkta. Erken hasat zeytinyağı ve az tuzla, Gaziantep yöresinin biberinden. Aflatoksin analizli."),

 dict(id="gid://shopify/Product/10309564236076", handle="pul-biber-psikopat-aci-cam-baharatlik-100gr", title="Pul Biber Psikopat Acı (Cam Baharatlık 100gr)",
  html="<p>Çok acı Psikopat pul biberimizin 100 g cam baharatlıktaki hâli. İnce çekimdir; acılığı tamamen biberin cinsinden gelir. Az miktarla başlamanızı öneririz.</p>"
       + URETIM_CAM + ICINDE +
       "<p>Beğendiyseniz " + L("psikopat-pul-biber-cok-aci", "250 g, 500 g ve 1 kg paketleri") + " de var.</p>",
  meta="Çok acı Psikopat pul biber, 100 g cam baharatlıkta. Acılığı biberin cinsinden gelir. Erken hasat zeytinyağı ve az tuzla. Aflatoksin analizli."),

 dict(id="gid://shopify/Product/10310102843692", handle="toz-biber-aci-cam-baharatlik-100gr", title="Toz Biber Acı (Cam Baharatlık 100gr)",
  html="<p>Acı toz biberimizin 100 g cam baharatlıktaki hâli. Tane bırakmadan sosa, çorbaya ve harca karışır.</p>"
       + URETIM_CAM + ICINDE +
       "<p>Beğendiyseniz " + L("toz-biber-aci", "250 g, 500 g ve 1 kg paketleri") + " de var.</p>",
  meta="Acı kırmızı toz biber, 100 g cam baharatlıkta. Erken hasat zeytinyağı ve az tuzla, Gaziantep yöresinin biberinden. Aflatoksin analizli."),

 dict(id="gid://shopify/Product/10310102876460", handle="toz-biber-tatli-cam-baharatlik-100gr", title="Toz Biber Tatlı (Cam Baharatlık 100gr)",
  html="<p>Acısız tatlı toz biberimizin 100 g cam baharatlıktaki hâli. Yemeğe acı katmadan kırmızı renk verir.</p>"
       + URETIM_CAM + ICINDE +
       "<p>Beğendiyseniz " + L("toz-biber-tatli", "250 g, 500 g ve 1 kg paketleri") + " de var.</p>",
  meta="Acısız tatlı toz biber, 100 g cam baharatlıkta. Erken hasat zeytinyağı ve az tuzla, Gaziantep yöresinin biberinden. Aflatoksin analizli."),

 # ---------- Setler ----------
 dict(id="gid://shopify/Product/10296651120940", handle="pul-biberle-tanisma-seti-7li", title="Pul Biberle Tanışma Seti (7li Set)",
  html="<p>Yedi çeşit biberimizi 100 g'lık cam baharatlıklarda bir arada sunan set. Hangisini seveceğinizi bilmiyorsanız buradan başlayabilirsiniz.</p>"
       "<table><thead><tr><th>Çeşit</th><th>Çekim</th><th>Acılık</th></tr></thead><tbody>"
       "<tr><td>Pul Biber Tatlı Ev Tipi</td><td>İnce pul</td><td>Acısız</td></tr>"
       "<tr><td>Toz Biber Tatlı</td><td>Toz</td><td>Acısız</td></tr>"
       "<tr><td>İsot</td><td>Pul</td><td>Orta</td></tr>"
       "<tr><td>Pul Biber Acı Ev Tipi</td><td>İnce pul</td><td>Acı</td></tr>"
       "<tr><td>İpek Pul Biber Acı</td><td>İri pul</td><td>Acı</td></tr>"
       "<tr><td>Toz Biber Acı</td><td>Toz</td><td>Acı</td></tr>"
       "<tr><td>Psikopat Pul Biber</td><td>İnce pul</td><td>Çok acı</td></tr>"
       "</tbody></table>"
       "<p>Hepsini Gaziantep yöresinden aldığımız biberle, erken hasat zeytinyağı ve çok az tuzla kendimiz hazırlıyoruz. Aflatoksin analizi yaptırıyoruz.</p>"
       "<p>Beğendiğiniz çeşidin 250 g, 500 g ve 1 kg paketlerini " + KOL + " sayfasında bulabilirsiniz.</p>",
  meta="7 çeşit pul ve toz biber, her biri 100 g cam baharatlıkta: tatlı, isot, acı, ipek ve psikopat. Gaziantep yöresinin biberinden, aflatoksin analizli."),

 dict(id="gid://shopify/Product/10296650137900", handle="aci-pul-biber-seti", title="Acı Pul Biber Seti  (Ev Tipi Acı, İpek Acı, Psikopat Acı)",
  html="<p>Üç acı pul biberimizi 100 g'lık cam baharatlıklarda bir arada sunan set.</p>"
       "<ul>"
       "<li>" + L("pul-biber-aci-ev-tipi", "Pul Biber Acı Ev Tipi") + ": ince çekim, acı. Lahmacun, çorba ve çiğ köfte için.</li>"
       "<li>" + L("ipek-pul-biber-aci", "İpek Pul Biber Acı") + ": iri çekim, acı. Salata ve dürüm gibi yemekleri süslemek için.</li>"
       "<li>" + L("psikopat-pul-biber-cok-aci", "Psikopat Pul Biber") + ": ince çekim, çok acı. Acılığı biberin cinsinden gelir.</li>"
       "</ul>"
       "<p>Hepsini Gaziantep yöresinden aldığımız biberle, erken hasat zeytinyağı ve çok az tuzla kendimiz hazırlıyoruz. Aflatoksin analizi yaptırıyoruz.</p>",
  meta="Üç acı pul biber, her biri 100 g cam baharatlıkta: ince Ev Tipi, iri İpek ve çok acı Psikopat. Gaziantep yöresinin biberinden, aflatoksin analizli."),
]

# SEO başlığı (tema sonuna " – Almacı Pazarı" ekliyor, bu yüzden 45 karakter sınırı) ve görsel alt metni.
EK = {
 "pul-biber-aci-ev-tipi": ("Antep Acı Pul Biber, İnce Çekim Ev Tipi", "Paketli acı pul biber, ince çekim ev tipi, zeytinyağlı"),
 "pul-biber-tatli-ev-tipi": ("Antep Tatlı Pul Biber, İnce Çekim Ev Tipi", "Paketli tatlı pul biber, ince çekim ev tipi, acısız"),
 "ipek-pul-biber-aci": ("Antep İpek Pul Biber, İri Çekim Acı", "Paketli İpek acı pul biber, iri çekim taneler"),
 "psikopat-pul-biber-cok-aci": ("Psikopat Pul Biber, Çok Acı İnce Çekim", "Paketli Psikopat pul biber, çok acı, ince çekim"),
 "toz-biber-aci": ("Antep Acı Toz Biber, Kırmızı Biber Tozu", "Paketli acı toz biber, ince öğütülmüş kırmızı biber"),
 "toz-biber-tatli": ("Antep Tatlı Toz Biber, Kırmızı Biber Tozu", "Paketli tatlı toz biber, acısız öğütülmüş kırmızı biber"),
 "isot-biber-orta-aci": ("İsot Biber Orta Acı, Mor Renkli İsot", "Paketli isot biber, orta acı, mor renkli"),
 "pul-biber-aci-ev-tipi-cam-baharatlik-100gr": ("Acı Pul Biber Ev Tipi, 100 g Cam Baharatlık", "100 g cam baharatlıkta acı pul biber, ince çekim ev tipi"),
 "pul-biber-tatli-ev-tipi-cam-baharatlik-100gr": ("Tatlı Pul Biber Ev Tipi, 100 g Cam Kavanoz", "100 g cam baharatlıkta tatlı pul biber, ince çekim ev tipi"),
 "pul-biber-ipek-aci-cam-baharatlik-100gr": ("İpek Pul Biber Acı, 100 g Cam Baharatlık", "100 g cam baharatlıkta İpek acı pul biber, iri çekim"),
 "pul-biber-psikopat-aci-cam-baharatlik-100gr": ("Psikopat Pul Biber, 100 g Cam Baharatlık", "100 g cam baharatlıkta Psikopat pul biber, çok acı"),
 "toz-biber-aci-cam-baharatlik-100gr": ("Acı Toz Biber, 100 g Cam Baharatlık", "100 g cam baharatlıkta acı toz biber"),
 "toz-biber-tatli-cam-baharatlik-100gr": ("Tatlı Toz Biber, 100 g Cam Baharatlık", "100 g cam baharatlıkta tatlı toz biber"),
 "pul-biberle-tanisma-seti-7li": ("Pul Biber Tanışma Seti, 7 Çeşit Cam Kavanoz", "7 çeşit pul ve toz biberden oluşan cam baharatlık seti"),
 "aci-pul-biber-seti": ("Acı Pul Biber Seti: Ev Tipi, İpek, Psikopat", "Ev Tipi, İpek ve Psikopat acı pul biberden oluşan cam baharatlık seti"),
}
for u in urunler:
    u["seo_title"], u["alt"] = EK[u["handle"]]
    assert len(u["seo_title"]) <= 45, (u["handle"], len(u["seo_title"]))

if __name__ == "__main__":
    d = pathlib.Path(__file__).parent
    json.dump(urunler, open(d / "pul-biber-metinleri-2026-11-26.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md = ["# Pul biber ürün metinleri taslağı (2026-11-26)\n",
          "Onay için hazırlandı. Henüz hiçbir ürün değişmedi. Kaynak: kullanıcının 26.11 cevapları (yerli biber, kendi üretim, erken hasat zeytinyağı + az tuz, çekim farkları, aflatoksin analizi).\n"]
    for u in urunler:
        md.append(f"\n## {u['title']}\n\n`/products/{u['handle']}`\n\n**SEO başlığı:** {u['seo_title']} – Almacı Pazarı\n\n**Görsel alt metni:** {u['alt']}\n\n**Meta açıklama ({len(u['meta'])} karakter):** {u['meta']}\n\n```html\n{u['html']}\n```\n")
        assert len(u["meta"]) <= 160, (u["handle"], len(u["meta"]))
    (d / "pul-biber-metinleri-taslak-2026-11-26.md").write_text("".join(md), encoding="utf-8")
    print(len(urunler), "ürün yazıldı")
