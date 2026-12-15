# Tema ve blog: sağlık ve analiz ifadeleri taslağı (2026-12-11)

Durum (2026-12-15): Şiveydiz yazısı canlıda. Tema metinleri (1-6) yayınlandı ve canlıda doğrulandı (6 sayfa, eski ifade yok). Yedek: `yedek-tema-siveydiz-2026-12-15.json`. Yayındaki tema: 187829649708.

Canlı kontrol (2026-12-11): ana sayfa, /collections/all ve bir ürün sayfası tarandı. Aşağıdaki 1-5 numaralı metinler canlıda görünüyor. 6 numara şablonda var ama kapalı bölümde.

Dayanak: Sağlık Beyanı Yönetmeliği (RG 20.04.2023/32169) md.4(1)(i), md.5(2)(a), md.10(1). Hukuki görüş değildir; son metni avukata göstermeniz önerilir.

Dayanak bilgi: mağazanın kendi SSS cevabı "Pul biber ve Antep fıstığı için aflatoksin analizi yaptırıyoruz." Analiz ifadesi yalnız bu iki ürün için kullanılabilir (proje kuralı).

## 1. Ambalaj bölümü (ana sayfa, koleksiyon, ürün sayfası)

Aynı bölüm üç şablonda var: `templates/index.json`, `templates/collection.json`, `templates/product.json`. Üçü birlikte değişir.

| Alan | Şimdi | Öneri |
|---|---|---|
| Üst etiket | Sağlık İçin | Ambalaj |
| Başlık (H2) | Sadece Üründe Değil Her Yerde Sağlık | Gıdayla temasa uygun paketlerde gönderiyoruz |
| Metin | Tüm paketlerimiz gıda  temasına uygundur. Sizler için her paketi analiz ediyor ve sağlığınız için çalışıyoruz. | Bütün paketlerimiz gıdayla temasa uygun malzemeden yapılır. Pul biber ve Antep fıstığı için aflatoksin analizi yaptırıyoruz. |

Neden: "her paketi analiz ediyor" kanıtlanamaz (analiz yalnız iki ürün için var). "Sağlığınız için" ve "Her Yerde Sağlık" genel sağlık beyanı.

Daha somut olabilir: ambalaj malzemesi nedir (ör. kilitli kraft torba, cam kavanoz)? Bilgi gelirse başlığa yazılır.

## 2. Ürün sayfası rozeti: "Analizli Ürün"

Yer: `templates/product.json`, "Tarladan Sofraya Takip" ve "EXPRES Kargo Seçeneği" ile aynı şeritte. Bütün ürünlerde görünüyor; analiz ise yalnız pul biber ve Antep fıstığı için var.

Karar (2026-12-11, kullanıcı): "Gıdaya Uygun Ambalaj".

## 3. Ana sayfa özellik kartı: "🔬 Analizli Ürün"

Yer: `templates/index.json`, "🚚 VİP Kurye" ile aynı dizi.

- Öneri: "📦 Gıdaya Uygun Ambalaj" (2 numarada A seçilirse rozetle aynı dil).

## 4. Ana sayfa özellik kartı: "🧑🏼‍⚕️ Sağlıklı Gıda"

Yer: `templates/index.json`. "Sağlıklı" genel sağlık beyanı; doktor simgesi de sağlık çağrışımını artırıyor.

- Öneri: "🕰️ 1929'dan Beri" (mağazanın kendi metninde geçen kuruluş yılı).

## 5. Ana sayfa baharat bölümü alt yazısı

| Şimdi | Öneri |
|---|---|
| Sofralarınıza lezzet katacak analizli premium baharatlarımız | Sofralarınıza lezzet katacak Gaziantep baharatlarımız |

Neden: baharatların çoğu için analiz yok.

## 6. Kapalı bölüm (ana sayfa ve koleksiyon)

"1929'dan bu yana ailecek mutfağın sağlık, sağlığın her şey demek olduğunun bilincinde..." Bölüm şu an kapalı, canlıda görünmüyor. Açılmadan önce düzeltilmeli. Önerim: o cümle "1929'dan bu yana aileyle aynı kaliteyi sürdürüyoruz." diye kısalsın.

## 7. Blog yazısı: Şiveydiz (bütün ürün sayfalarındaki blog kartında görünüyor)

Kart yazının başlığını ve özetini gösteriyor; değişiklik yazının kendisinde yapılır (tema değil).

Arama sonuçlarında başlık kalıbı "Antep Usulü Şiveydiz Tarifi" ve "Yöresel Şiveydiz Tarifi".

| Alan | Şimdi | Öneri |
|---|---|---|
| Başlık | Şiveydiz: Gaziantep'in Doğal Antibiyotiği | Antep Usulü Şiveydiz Tarifi: Taze Sarımsak ve Yoğurtla |
| Özet | Bağışıklık güçlendiren taze sarımsak ve süzme yoğurdun muazzam buluşması: Şiveydiz! ... en besleyici tercihi olmaya aday." Hangi tarzı tercih edersin? Eğer istersen | Kuzu eti, taze sarımsak, taze soğan, nohut ve süzme yoğurtla yapılan Antep usulü şiveydiz. 5-6 kişilik ölçüler ve yoğurdu kesmeden bağlama adımı tarifte. |
| Meta açıklama (153 karakter) | Bağışıklık güçlendiren orijinal Antep Şiveydiz tarifi! ... | Antep usulü şiveydiz tarifi: kuzu eti, taze sarımsak, taze soğan, nohut ve süzme yoğurtla 5-6 kişilik. Yoğurdu kesmeden bağlamanın yolunu tarifte okuyun. |
| Gövde, 1. paragraf | ...pişirilen bu yemek, sadece bir öğün değil, tam bir şifa deposudur. | ...pişirilen bir yemektir. |
| Gövde, 2. paragraf | Bağışıklığı tavan yaptıracak, damaklarda iz bırakacak orijinal Antep usulü şiveydiz tarifine hazır mısınız? | Aşağıda 5-6 kişilik Antep usulü şiveydiz tarifi var. |

Not: özetin sonundaki "Hangi tarzı tercih edersin? Eğer istersen" yapıştırma artığı; siliniyor.

Adres (handle): `siveydiz-gaziantep-in-dogal-antibiyotigi`. "dogal-antibiyotigi" adreste kalıyor. Değiştirilirse eski adresten 301 yönlendirme kurulur. Karar sizin.

## Aynı sorun blogun başka yazılarında da var (bu taslağa dahil değil)

- "Antep Fıstığının 15 Kanıtlanmış Sağlık Faydası" (blog/antep-fistiginin-15-kanitlanmis-saglik-faydasi)
- "Baharatların Faydaları: Hangi Baharat Hangi Hastalığa İyi Gelir?"
- "2025 Süper Food Trendleri: Yenilikçi Lezzetler ve Sağlıklı Seçimler"
- Tavuk çorbası özeti: "şifa dolu"; tarhana çorbası özeti: "Türk mutfağının şifası"
- Şirinli çorba ve maş çorbası özetleri: "besleyici", "protein açısından zengin"

İlk ikisi doğrudan hastalık ve sağlık faydası iddiası. Yeniden yazmak ya da yayından kaldırmak ayrı bir karar.

## Uygulama sırası ("yükle" denince)

1. Üç şablonun ve blog yazısının yedeği `almacipazari-seo/` altına tarihli alınır.
2. Tema metinleri `theme_bash` ile değiştirilir, kaydedilir.
3. Blog yazısı `articleUpdate` ile güncellenir.
4. Ana sayfa, koleksiyon ve bir ürün sayfası canlıda yeniden taranır.

## Yükleme notları (2026-12-15)

- Temanın kayıtlı ama yayınlanmamış sürümünde canlıdan farklı iki slayt vardı: "TAZE ANTEP FISTIKLARIMIZ STOKLARDA" (ekli; bağlandığı `taze-antep-ben-fistik` ürünü taslakta) ve "Yeni Sezon Nar Ekşimiz Çok Yakında!" (açık; canlıda kapalı). Yayınla birlikte canlıya çıkmasınlar diye canlıdaki hâle getirildi.
- Üç şablonun md5 değeri "canlı sürüm + onaylı metinler" ile aynı.
- Taslakta olmayan yeni bulgu: ana sayfa şeridinde "Aflatoksinsiz Ürün" ifadesi canlıda. Kullanıcı kararı (2026-12-15): kalsın.
- Şiveydiz adresi (handle) değiştirilmedi.
