# İade metinleri taslağı (2026-11-24)

Bu dosyada aynı kuralı anlatan üç metin var. Üçü birlikte yayına girmeli:
1. Shopify → Ayarlar → Politikalar → **Para iade politikası** (kullanıcı panelden yapıştıracak)
2. **İptal ve İade** sayfası (`/pages/iptal-ve-iade`)
3. **SSS** → "Ürün iadesi yapabilir miyim?" cevabı (`build.py` satır 63-64)

Dayanak: `mevzuat-cayma-gida-2026-11-24.md`, `iade-urun-siniflandirma-2026-11-24.md`.
Kullanıcı kararları (24.11.2026): ürünler siparişe göre tartılıp mağazada paketleniyor; etiketlerde ürüne göre değişen SKT var; "5 iş günü" yalnızca hasar bildirimi için rica olarak kalacak.

**Yayından önce:** Metni bir avukata gösterin. Aşağıdaki "Doğrulanmayanlar" listesindeki maddeleri kontrol ettirin.

---

## 1. Para iade politikası (Shopify politikası)

### İptal, cayma ve iade politikası

Almacılar Gıda Ltd. Şti. (Almacı Pazarı / Almacı 1929) olarak siparişlerinizde 6502 sayılı Tüketicinin Korunması Hakkında Kanun ve Mesafeli Sözleşmeler Yönetmeliği'ne uyarız.

**Sipariş iptali**
Siparişiniz kargoya verilmeden önce iptal edebilirsiniz. Bunun için destek@almacipazari.com.tr adresine e-posta gönderin ya da +90 532 650 80 90 numarasından WhatsApp veya telefonla bize ulaşın. Ödemeniz, ödemeyi yaptığınız yönteme 14 gün içinde iade edilir.

**14 günlük cayma hakkı**
Aşağıda sayılan ürünler dışındaki siparişlerden, ürünü teslim aldığınız günden itibaren 14 gün içinde gerekçe göstermeden cayabilirsiniz. Ürünü teslim almadan önce de cayabilirsiniz.
- Cayma kararınızı yukarıdaki e-posta adresine ya da WhatsApp numarasına yazılı olarak iletin. Talebinizin bize ulaştığını size hemen bildiririz.
- Ürünü, bildiriminizden sonraki 14 gün içinde bize geri gönderin. Bizim belirttiğimiz kargo firmasıyla gönderirseniz kargo ücretini biz karşılarız.
- Ödemeniz, ürünü bu kargo firmasına teslim ettiğiniz tarihten itibaren en geç 14 gün içinde, ödemeyi yaptığınız yönteme tek seferde iade edilir. Gönderdiğiniz kargo ücreti de buna dahildir. Ürünü başka bir kargo firmasıyla gönderirseniz bu süre, ürünün bize ulaştığı tarihte başlar. Ürünü teslim almadan caydıysanız ödemeniz, bildiriminiz bize ulaştıktan sonra 14 gün içinde iade edilir.
- Ürünleri siparişinize göre tartıp kapalı ve etiketli paketlerde gönderiyoruz. Paketi açılmış gıda ürünleri sağlık ve hijyen nedeniyle iade alınmaz (Yönetmelik md. 15/1-ç).

**Cayma hakkı olmayan ürünler**
Çabuk bozulan ürünlerde cayma hakkı yoktur (Yönetmelik md. 15/1-c):
- Taze pişirilip gönderilen yöresel yemekler (lahmacun, börekler, sarma, dolma, içli köfte, yuvalama)
- Şerbetli tatlılar (baklava çeşitleri, şöbiyet, bülbül yuvası, dolama, burmalı kadayıf)
- Taze peynirler (taze Antep peynirleri, Kars taze kaşar, beyaz peynir)
- Taze Antep fıstığı

**Hasarlı, bozuk veya yanlış ürün**
Ürün hasarlı, bozuk ya da siparişinizden farklı gelirse, hangi ürün grubunda olursa olsun haklarınız 6502 sayılı Kanun'un ayıplı mala ilişkin hükümlerine göre saklıdır. Ürünü değiştirebilir, bedel iadesi ya da indirim isteyebilirsiniz. Hızlı çözüm için durumu teslimattan sonraki 5 iş günü içinde fotoğrafla bildirmenizi rica ederiz. Kargo kutusu hasarlıysa teslim almadan önce kargo görevlisine tutanak tutturun. İade ve kargo masrafı bize aittir.

**Şikâyet ve başvuru**
Sorununuzu bizimle çözemezseniz, yerleşim yerinizdeki Tüketici Hakem Heyeti'ne ya da Tüketici Mahkemesi'ne başvurabilirsiniz.

---

## 2. İptal ve İade sayfası (HTML)

```html
<p>Siparişinizi kargoya verilmeden önce iptal edebilirsiniz. Ürünlerin çoğunda, teslim aldığınız günden itibaren 14 gün cayma hakkınız var. Çabuk bozulan ürünlerde cayma hakkı yoktur; hasarlı veya bozuk gelen her üründe ise haklarınız saklıdır.</p>
<h2>14 günlük cayma hakkı</h2>
<ol>
<li>Cayma kararınızı teslimden itibaren 14 gün içinde <a href="mailto:destek@almacipazari.com.tr">destek@almacipazari.com.tr</a> adresine ya da +90 532 650 80 90 numarasına WhatsApp ile yazın.</li>
<li>Ürünü bildiriminizden sonraki 14 gün içinde geri gönderin. Bizim belirttiğimiz kargo firmasıyla gönderirseniz kargo ücretini biz karşılarız.</li>
<li>Ödemeniz, ürünü kargoya teslim ettiğiniz tarihten itibaren en geç 14 gün içinde, size gönderim ücreti dahil, ödeme yönteminize iade edilir.</li>
</ol>
<p>Ürünleri siparişinize göre tartıp kapalı, etiketli paketlerde gönderiyoruz. Paketi açılmış gıda ürünlerini sağlık ve hijyen nedeniyle iade alamıyoruz.</p>
<h2>Cayma hakkı olmayan ürünler</h2>
<p>Çabuk bozulan şu ürünlerde cayma hakkı yoktur: taze pişirilen yöresel yemekler (lahmacun, börekler, sarma, dolma, içli köfte, yuvalama), şerbetli tatlılar (baklava çeşitleri, şöbiyet, bülbül yuvası, dolama, burmalı kadayıf), taze peynirler ve taze Antep fıstığı.</p>
<h2>Hasarlı, bozuk veya yanlış ürün gelirse</h2>
<p>Hangi ürün olursa olsun değişim, bedel iadesi veya indirim isteyebilirsiniz; masrafı biz karşılarız. Hızlı çözüm için durumu teslimattan sonraki 5 iş günü içinde fotoğrafla bildirmenizi rica ederiz. Kargo kutusu hasarlıysa teslim almadan önce kargo görevlisine tutanak tutturun.</p>
<p>Ayrıntılar için <a href="/policies/refund-policy">iptal, cayma ve iade politikamızı</a> okuyabilirsiniz.</p>
```

---

## 3. SSS cevabı (build.py, "Ürün iadesi yapabilir miyim?")

> Evet, ürünlerin çoğunda. Teslim aldığınız günden itibaren 14 gün içinde, paketi açılmamış ürünler için cayma hakkınızı kullanabilirsiniz. Talebinizi {EPOSTA} adresine ya da {WHATSAPP} numarasına WhatsApp ile iletin. Ürünü 14 gün içinde geri gönderin. Ödemeniz, ürünü kargoya teslim ettiğiniz tarihten itibaren en geç 14 gün içinde iade edilir. Taze pişirilen yöresel yemekler, şerbetli tatlılar, taze peynirler ve taze Antep fıstığı çabuk bozulduğu için cayma hakkı kapsamı dışındadır. Hasarlı veya bozuk gelen her üründe değişim ya da para iadesi yaparız. Bunun için durumu teslimattan sonraki 5 iş günü içinde fotoğrafla bildirmenizi rica ederiz.

---

## Kaynakla doğrulananlar
- Bedel iadesi: ürün, iade için belirtilen taşıyıcıya teslim edildikten sonra 14 gün içinde yapılır; ilk gönderim masrafı da iade edilir. Başka bir taşıyıcı kullanılırsa süre, malın satıcıya ulaştığı tarihte başlar. Teslimden önce caymada süre, bildirimin satıcıya ulaşmasıyla başlar. Ödeme aracına uygun şekilde ve tek seferde yapılır (MSY md. 12/1, 12/2, 12/4).
- Tüketici malı 14 gün içinde geri gönderir. Bu süre 2022 değişikliğinden önce 10 gündü (MSY md. 13/1).
- İade masrafını tüketiciye yüklemek için ön bilgilendirmede kararlaştırılması ve tutarın yazılması gerekir. Ayıplı malda masraf tüketiciye yüklenemez (MSY md. 13/3). Taslakta iade masrafını mağaza üstleniyor.
- Kaynak: https://mevzuat.adalet.gov.tr/mevzuat/107645

## Avukata sorulacaklar
- **Gri alan:** Kuru baklava, kahke, kurabiye, fitil lokum, köy muska, olgun ve salamura peynirler, tulum, sadeyağ, zeytin ve turşu 14 gün grubunda bırakıldı. Bu, yasal açıdan daha güvenli seçim. Son kullanma tarihi kısa olanlar ürün bazında cayma hakkı olmayan gruba taşınabilir.
- **Paketleme:** md. 15/1-ç'nin uygulanması için mağazada tartılıp kapatılan paketin "koruyucu unsur" sayılması gerekir. Bant veya mühür etiketi bunu güçlendirir.
- **Ön bilgilendirme:** Cayma hakkı olmayan ürünlerin sayfalarına not eklenmeli (md. 5/1-h). Bu iş henüz yapılmadı.
