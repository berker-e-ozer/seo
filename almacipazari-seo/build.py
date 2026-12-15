# -*- coding: utf-8 -*-
"""
SSS sayfasi + FAQPage schema + Organization schema ureticisi.

Metinleri SADECE bu dosyanin ustundeki veriden duzenleyin, sonra:
    python build.py
Gorunen SSS HTML'i ve FAQPage JSON-LD ayni listeden uretildigi icin birbiriyle
birebir uyumlu kalir (Google, schema'daki metnin sayfada gorunmesini ister).
"""
import json, html, io, os

SITE = "https://www.almacipazari.com.tr"
GUNCELLEME = "24 Kasım 2026"

# ---- Iletisim bilgileri (site /pages/iletisim sayfasindan) ----
WHATSAPP = "+90 532 650 80 90"
TEL = "0 (342) 321 12 13"
EPOSTA = "destek@almacipazari.com.tr"
ADRES = "Değirmiçem Mahallesi, Ali Fuat Cebesoy Bulvarı, Çınar Apt. No:58, 27060 Şehitkamil, Gaziantep"
SAAT = "09:00 - 19:30"

# ---- SSS: (grup, [(soru, cevap_duz_metin, cevap_html)]) ----
# cevap_html, cevap_duz_metin ile ayni sozcukleri tasimali (sadece link ekleyebilir).
GRUPLAR = [
 ("Marka ve ürünler", [
  ("Almacı Pazarı ile Almacı 1929 aynı işletme mi?",
   "Evet. Almacı Pazarı, Almacı 1929 ve Almacı Gurme adlarının üçü de Almacılar Gıda Ltd. Şti.'ne ait aynı markayı anlatır. Marka, 1929'da Gaziantep'teki tarihi Almacı (Elmacı) Pazarı çarşısında küçük bir dükkânda başladı. Artık o dükkânda olmasak da üç nesildir sürdürdüğümüz mirası Gaziantep'te başka bir adresten aynı özenle devam ettiriyoruz. Tarihi çarşıyla karıştırılmasın: resmi online satış sitemiz almacipazari.com.tr'dir.",
   None),
  ("Ürünleriniz katkı maddesi içeriyor mu?",
   "Almacı Pazarı'nda satışa sunulan ürünler mümkün olduğunca katkısız ve geleneksel yöntemlerle üretilmiş ürünlerden oluşur. Ürün içerikleri ve üretim bilgileri ürün sayfalarında açık şekilde belirtilir.",
   None),
  ("Ürünler nerede üretiliyor?",
   "Almacı Pazarı'nda yer alan ürünlerin önemli bir kısmı Gaziantep ve çevresinde üretilmektedir. Bölgenin geleneksel lezzetlerini doğrudan üreticilerden temin ederek müşterilerimize ulaştırıyoruz.",
   None),
  ("Ürünleriniz analiz ediliyor mu?",
   "Evet. Ürünlerimiz kalite kontrol süreçlerinden geçer ve gerekli durumlarda laboratuvar analizi yapılır. Biber aflatoksin, fıstık, nar ekşisi pestisit ve nar ekşisi HMF analizleri gibi sonuçları Analizlerimiz sayfasında yayınlıyoruz.",
   'Evet. Ürünlerimiz kalite kontrol süreçlerinden geçer ve gerekli durumlarda laboratuvar analizi yapılır. Biber aflatoksin, fıstık, nar ekşisi pestisit ve nar ekşisi HMF analizleri gibi sonuçları <a href="/pages/analizlerimiz">Analizlerimiz</a> sayfasında yayınlıyoruz.'),
 ]),
 ("Sipariş ve teslimat", [
  ("Siparişim ne zaman kargoya verilir?",
   "Siparişler genellikle 1-2 iş günü içinde hazırlanarak kargoya verilir. Yoğun dönemlerde hazırlık süresi kısa süreli olarak değişebilir.",
   None),
  ("Teslimat süresi ne kadar?",
   "Teslimat süresi genellikle 3-5 iş günüdür; yoğunluğa bağlı olarak nadiren değişebilir. MTN Hızlı Kurye ile gönderilen siparişler kargoya verildikten sonraki gün teslim edilir; MTN İstanbul, Ankara, İzmir, Bursa ve Kocaeli'nde hizmet verir.",
   None),
  ("Hangi kargo firmalarıyla çalışıyorsunuz?",
   "MTN Hızlı Kurye ve Yurtiçi Kargo ile çalışıyoruz. Daha hızlı ve sağlıklı teslimat için MTN Hızlı Kurye önerilir; İstanbul, Ankara, İzmir, Bursa ve Kocaeli'nde hizmet verir. Bursa ve Kocaeli'nde yalnızca merkez bölgelere gönderim yapılır. İzmir'de Bayındır, Bergama, Beydağ, Dikili, Foça, Karaburun, Kınık, Kiraz, Ödemiş, Seferihisar, Selçuk, Tire, Aliağa, Özdere, Gümüldür ve Urla ile İstanbul'da Silivri MTN Hızlı Kurye kapsamı dışındadır.",
   None),
  ("Kargo ücreti nasıl belirleniyor?",
   "Kargo ücreti, kargo firmalarının fiyatlarına göre kâr eklenmeden müşteriye yansıtılır.",
   None),
  ("Kapıda ödeme var mı?",
   "Hayır, kapıda ödeme seçeneği bulunmuyor.",
   None),
  ("Hangi ödeme yöntemlerini kabul ediyorsunuz?",
   "Kredi kartı (3D Secure ile güvenli ödeme) ve havale/EFT ile ödeme yapabilirsiniz. Kapıda ödeme seçeneği bulunmuyor.",
   None),
  ("Hasarlı ürün gelirse ne yapmalıyım?",
   "Teslim almadan önce tutanak tutturun, fotoğraf çekin ve bizimle iletişime geçin. WhatsApp dahil " + WHATSAPP + " numarasından ulaşabilirsiniz.",
   None),
 ]),
 ("İade", [
  ("Ürün iadesi yapabilir miyim?",
   "Evet, ürünlerin çoğunda. Teslim aldığınız günden itibaren 14 gün içinde, paketi açılmamış ürünler için cayma hakkınızı kullanabilirsiniz. Talebinizi " + EPOSTA + " adresine ya da " + WHATSAPP + " numarasına WhatsApp ile iletin. Ürünü 14 gün içinde geri gönderin ya da Gaziantep'teki mağazamıza getirin. Ödemeniz, ürünü kargoya teslim ettiğiniz tarihten itibaren en geç 14 gün içinde iade edilir. Taze pişirilen yöresel yemekler, şerbetli tatlılar, taze peynirler ve taze Antep fıstığı çabuk bozulduğu için cayma hakkı kapsamı dışındadır. Hasarlı veya bozuk gelen her üründe değişim ya da para iadesi yaparız. Bunun için durumu teslimattan sonraki 5 iş günü içinde fotoğrafla bildirmenizi rica ederiz.",
   None),
 ]),
 ("İletişim", [
  ("Almacı Pazarı'na nasıl ulaşırım?",
   "WhatsApp hattı: " + WHATSAPP + ". Telefon: " + TEL + ". E-posta: " + EPOSTA + ". Çalışma saatleri: " + SAAT + ". Adres: " + ADRES + ".",
   None),
 ]),
]

# ---------------------------------------------------------------------
def e(s): return html.escape(s, quote=False)

def jsonld(obj):
    s = json.dumps(obj, ensure_ascii=False, indent=2)
    return s.replace("</", "<\\/")

# ---- FAQPage JSON-LD ----
entities = []
for _, items in GRUPLAR:
    for q, plain, _h in items:
        entities.append({"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": plain}})
faq = {"@context": "https://schema.org", "@type": "FAQPage",
       "@id": SITE + "/pages/sikca-sorulan-sorular#faq",
       "url": SITE + "/pages/sikca-sorulan-sorular",
       "inLanguage": "tr",
       "mainEntity": entities}

# ---- Gorunen SSS HTML (Ozel Liquid blogu icin) ----
parts = ['<div class="sss">',
         '<h1>Sıkça Sorulan Sorular</h1>',
         '<p>Almacı Pazarı (Almacı 1929) hakkında ürünler, sipariş, teslimat ve iade konusunda en çok sorulan sorular. Son güncelleme: %s.</p>' % e(GUNCELLEME)]
for grup, items in GRUPLAR:
    parts.append('<h2>%s</h2>' % e(grup))
    for q, plain, h in items:
        parts.append('<h3>%s</h3>' % e(q))
        parts.append('<p>%s</p>' % (h if h else e(plain)))
parts.append('</div>')
body = "\n".join(parts)
sss_file = body + '\n\n<script type="application/ld+json">\n' + jsonld(faq) + '\n</script>\n'

# ---- Organization + WebSite JSON-LD (tema genelinde, mevcut Organization blogunun yerine) ----
org = {
 "@context": "https://schema.org",
 "@type": "Organization",
 "@id": SITE + "/#organization",
 "name": "Almacı Pazarı",
 "alternateName": ["Almacı 1929", "Almacı Gurme"],
 "legalName": "Almacılar Gıda Ltd. Şti.",
 "url": SITE,
 "logo": SITE + "/cdn/shop/files/logo_deneme_bordo.png?width=500",
 "description": "1929'dan beri Gaziantep'ten katkısız ve yöresel gıda: Antep fıstığı, baharat, pul biber, salça, pekmez ve kuruyemiş. Aile işletmesi, üç nesildir aynı özenle.",
 "foundingDate": "1929",
 "address": {"@type": "PostalAddress",
             "streetAddress": "Değirmiçem Mahallesi, Ali Fuat Cebesoy Bulvarı, Çınar Apt. No:58",
             "addressLocality": "Şehitkamil", "addressRegion": "Gaziantep",
             "postalCode": "27060", "addressCountry": "TR"},
 "contactPoint": [
   {"@type": "ContactPoint", "contactType": "customer service",
    "telephone": "+90-532-650-8090", "email": EPOSTA,
    "availableLanguage": "tr", "areaServed": "TR"},
   {"@type": "ContactPoint", "contactType": "customer service",
    "telephone": "+90-342-321-1213", "availableLanguage": "tr", "areaServed": "TR"}],
 "sameAs": ["https://www.instagram.com/almacipazari/",
            "https://www.facebook.com/almacipazari",
            "https://yandex.com.tr/maps/org/almaci_1929/169253752421/"]
}
site = {"@context": "https://schema.org", "@type": "WebSite",
        "@id": SITE + "/#website", "url": SITE, "name": "Almacı Pazarı",
        "alternateName": "Almacı 1929", "inLanguage": "tr",
        "publisher": {"@id": SITE + "/#organization"}}
org_file = ('<script type="application/ld+json">\n' + jsonld(org) + '\n</script>\n'
            '<script type="application/ld+json">\n' + jsonld(site) + '\n</script>\n')

here = os.path.dirname(os.path.abspath(__file__))
for name, content in [("sss-ozel-liquid.html", sss_file), ("organization-schema.html", org_file)]:
    with io.open(os.path.join(here, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
print("Yazildi: sss-ozel-liquid.html (%d soru), organization-schema.html" % len(entities))


# =====================================================================
# Horizon temasi icin dosyalar (Shopify'a yazilacak son hali)
# =====================================================================
SCHEME = "scheme-7cf0091d-72a7-450e-a0e0-76e9c72750b1"
HEADER_COMMENT = """/*
 * ------------------------------------------------------------
 * IMPORTANT: The contents of this file are auto-generated.
 *
 * This file may be updated by the Shopify admin theme editor
 * or related systems. Please exercise caution as any changes
 * made to this file may be overwritten.
 * ------------------------------------------------------------
 */
"""

def text_settings(text, preset, size, alignment, maxw):
    return {"text": text, "width": "100%", "max_width": maxw, "alignment": alignment,
            "type_preset": preset, "font": "var(--font-body--family)", "font_size": size,
            "line_height": "normal", "letter_spacing": "normal", "case": "none",
            "wrap": "pretty", "color": "var(--color-foreground)", "background": False,
            "background_color": "#00000026", "corner_radius": 0,
            "padding-block-start": 0, "padding-block-end": 0,
            "padding-inline-start": 0, "padding-inline-end": 0}

blocks, order = {}, []
blocks["text_JNkYyQ"] = {"type": "text", "name": "t:names.heading",
    "settings": text_settings("<h1>Sıkça Sorulan Sorular</h1>", "h3", "1rem", "center", "narrow"),
    "blocks": {}}
order.append("text_JNkYyQ")
n = 0
for gi, (grup, items) in enumerate(GRUPLAR, 1):
    hid = "group_title_%d" % gi
    blocks[hid] = {"type": "text", "name": "t:names.heading",
        "settings": text_settings("<h2>%s</h2>" % e(grup), "h4", "1rem", "left", "normal"),
        "blocks": {}}
    order.append(hid)
    rows, row_order = {}, []
    for q, plain, h in items:
        n += 1
        rid, tid = "row_%d" % n, "row_text_%d" % n
        rows[rid] = {"type": "_accordion-row", "name": "t:names.accordion_row",
            "settings": {"heading": q, "open_by_default": False, "icon": "none", "width": 20},
            "blocks": {tid: {"type": "text", "name": "t:names.text",
                "settings": text_settings("<p>%s</p>" % (h if h else e(plain)), "rte", "1rem", "left", "normal"),
                "blocks": {}}},
            "block_order": [tid]}
        row_order.append(rid)
    aid = "accordion_group_%d" % gi
    blocks[aid] = {"type": "accordion", "name": "t:names.accordion",
        "settings": {"icon": "caret", "dividers": True, "type_preset": "h5",
                     "inherit_color_scheme": True, "color_scheme": "", "border": "none",
                     "border_width": 1, "border_opacity": 100, "border_radius": 0,
                     "padding-block-start": 0, "padding-block-end": 0,
                     "padding-inline-start": 0, "padding-inline-end": 0},
        "blocks": rows, "block_order": row_order}
    order.append(aid)

# Mevcut sablondaki "main" (devre disi) bolumu ve bolum ayarlari birebir korunur
main_section = {"type": "main-page",
  "blocks": {"heading": {"type": "text", "name": "Title",
      "settings": {"text": "<h1>{{ closest.page.title }}</h1>", "width": "100%", "max_width": "normal",
                   "alignment": "center", "type_preset": "h2", "font": "var(--font-primary--family)",
                   "font_size": "", "line_height": "normal", "letter_spacing": "normal", "case": "none",
                   "wrap": "pretty", "color": "", "background": False, "background_color": "#00000026",
                   "corner_radius": 0, "padding-block-start": 0, "padding-block-end": 0,
                   "padding-inline-start": 0, "padding-inline-end": 0}, "blocks": {}},
    "page-content": {"type": "page-content", "settings": {}, "blocks": {}}},
  "block_order": ["heading", "page-content"], "disabled": True,
  "settings": {"content_direction": "column", "gap": 32, "color_scheme": SCHEME,
               "padding-block-start": 40, "padding-block-end": 80}}

faq_section = {"type": "section", "blocks": blocks, "block_order": order,
  "name": "t:names.faq_section",
  "settings": {"content_direction": "column", "vertical_on_mobile": True,
    "horizontal_alignment": "flex-start", "vertical_alignment": "center", "align_baseline": False,
    "horizontal_alignment_flex_direction_column": "flex-start",
    "vertical_alignment_flex_direction_column": "center", "gap": 32,
    "section_width": "page-width", "section_height": "", "section_height_custom": 50,
    "color_scheme": SCHEME, "background_media": "none", "video_position": "cover",
    "background_image_position": "cover", "border": "none", "border_width": 1, "border_opacity": 100,
    "border_radius": 0, "toggle_overlay": False, "overlay_color": "#00000026",
    "overlay_style": "solid", "gradient_direction": "to top",
    "padding-block-start": 48, "padding-block-end": 48}}

schema_section = {"type": "custom-liquid",
  "settings": {"custom_liquid": '<script type="application/ld+json">\n' + jsonld(faq) + '\n</script>',
               "color_scheme": SCHEME, "section_width": "page-width",
               "padding-block-start": 0, "padding-block-end": 0}}

template = {"sections": {"main": main_section, "section_aJFNML": faq_section, "faq_schema": schema_section},
            "order": ["main", "section_aJFNML", "faq_schema"]}
tpl_text = HEADER_COMMENT + json.dumps(template, ensure_ascii=False, indent=2) + "\n"

# Header'daki Organization/WebSite blogu (logo tema ayarindan gelir)
org_theme = {k: v for k, v in org.items() if k != "logo"}
org_json = jsonld(org_theme)
org_json = org_json.replace('  "url": "%s",' % SITE,
    '  "url": "%s",\n  {%% if settings.logo %%}"logo": {{ settings.logo | image_url: width: 500 | prepend: "https:" | json }},{%% endif %%}' % SITE, 1)
header_block = ('<script type="application/ld+json">\n' + org_json + '\n</script>\n'
                '<script type="application/ld+json">\n' + jsonld(site) + '\n</script>\n')

for name, content in [("theme-page.sikca-sorulan-sorular.json", tpl_text),
                      ("theme-header-schema.liquid", header_block)]:
    with io.open(os.path.join(here, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
print("Tema dosyalari yazildi:", len(tpl_text), "bayt sablon,", len(header_block), "bayt header blogu")
