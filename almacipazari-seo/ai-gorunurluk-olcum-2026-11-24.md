# AI görünürlük ölçümü: almacipazari.com.tr

**Tarih:** 24 Kasım 2026 (yeni temanın yayınlandığı günden bir gün sonra)
**Not:** Bu bir *taban çizgisi*. Google ve Perplexity henüz yeni sayfaları yeniden taramamış olabilir. Sonuçları değişikliğin etkisi olarak okumayın.

## Yöntem
- Google (tr, Gaziantep konumu, giriş yapılmamış tarayıcı): her sorgu birden fazla kez, sayfa tam yüklenene kadar beklenerek çalıştırıldı. "AI Bakışı" metni ve organik sonuçlar okundu.
- **Geçerli tur:** 2, 3 ve 4. tur (yüklenme beklemeli). 1. tur beklemesiz çalıştırıldığı için AI Bakışı bazı sorgularda henüz yüklenmemişti. Yalnızca AI Bakışı'nın göründüğü sorgular (güvenilir, kalite) sayıma alındı.
- Perplexity: tarayıcı penceresinde oturum açık olmadığı için yalnızca ilk 2-3 sorgu yanıtlanıyor, sonra "Kaydolun ve isteğinizi tekrar edin" / "oturum açın" ekranı geliyor. Hesap açılmadı, sınır aşılmaya çalışılmadı. Bu yüzden Perplexity verisi eksik ve çoğunlukla tek tur.

## Google sonuçları

| Sorgu | AI Bakışı göründü | Marka AI metninde | Site AI kaynağı | Organik sonuçta site | Not |
|---|---|---|---|---|---|
| Almacı Pazarı nedir | 0/4 | yok | yok | 1/4 | Sonuçlar tarihi çarşıyı anlatıyor (Tripadvisor, haber siteleri). |
| Almacı 1929 online sipariş güvenilir mi | 4/4 | **4/4** | **4/4** | 3/4 | AI cevabı olumlu ve olumsuz karışık. Şikayetvar organik sonuçlarda hep var. Son turda ifade yumuşadı ("büyük bir şikayet veya dolandırıcılık kaydı bulunmamakla birlikte…"). |
| Gaziantep'ten online antep fıstığı nereden alınır | 3/4 | 0/3 | 0/3 | 0/4 | Önerilenler: Koz Kuruyemiş, Nasıroğlu Gıda, Fıstıkal, Fıstık Pazarı, Antepsan vb. |
| Antep fıstığı kalitesi nasıl anlaşılır | 4/4 | 0/4 | 0/4 | 0/4 | Kaynaklar: Can Kardeşler, Azotede, Boz Han, Ekşi Sözlük vb. |
| aflatoksin analizli pul biber satın al | 3/4 | **3/3 (öneri olarak)** | 0/3 | 0/4 | AI Bakışı "Almacı Pazarı Pul Biber Psikopat Acı (Cam Baharatlık 100 g)" ürününü aflatoksin analizli olarak öneriyor. Turlardan birinde ikinci bir ürün de (Ravla Pul Biber) listelendi. Site, kaynak olarak bağlanmıyor. |

## Perplexity sonuçları (tek tur)

| Sorgu | Sonuç |
|---|---|
| Almacı Pazarı nedir | 2 tur. Her ikisinde de tarihi çarşıyı anlatıyor, site kaynak olarak yok. İkinci turda ilk kez markayı da anıyor: "bu adı taşıyan çevrimiçi bir doğal gıda mağazası da bulunuyor" (kaynak: Yelp ve bir diğeri, site değil). |
| Almacı 1929 online sipariş güvenilir mi | **Site kaynak.** Cevap, sitedeki bilgileri kullanıyor (1929'dan beri, siparişlerin 1-2 iş günü içinde kargoya verilmesi) ve "bağımsız yorum yeterli görünmüyor" uyarısı veriyor. |
| Gaziantep'ten online antep fıstığı nereden alınır | Önerilen: OnlineÇiftçi, Fıstıkçı Vakkas, Cumba Kuruyemiş. Marka yok. |
| Antep fıstığı kalitesi nasıl anlaşılır | 1 tur. Marka ve site yok (kaynaklar Lebsan vb.). Bir önceki gün site bu sorguda ilk kaynaktı, bu turda yoktu. |
| Aflatoksin analizli pul biber satan site hangisi | **Ölçülemedi** (sorgu sınırı). |

## Okuma
1. **Marka sorguları (güvenilir mi) çalışıyor:** Hem Google hem Perplexity siteyi kaynak olarak kullanıyor. Cevabın tonunu dış kaynaklar (Şikayetvar, "bağımsız yorum yok") belirliyor.
2. **Aflatoksin sorgusu en güçlü fırsat:** Google bu sorguda markayı ürün adıyla öneriyor. Kaynak bağlantısı olmaması, analiz sonuçlarının hâlâ metin olarak yazılmadığını gösteriyor. Bu bir çıkarım, kanıtlanmış bir neden değil.
3. **"Nereden alınır" ve "kalite" sorgularında görünürlük yok.** Kalite rehberi (Perplexity'de bir önceki gün ilk kaynaktı) bu ölçümde Google'da görünmedi.
4. **Bu verilerin yorumu sınırlı:** AI cevapları her çalıştırmada değişiyor. Bir önceki günkü ölçümde "aflatoksin" sorgusunda AI Bakışı hiç yoktu, bugün 3/4. Bunun yeni sayfalardan mı, Google'ın günlük değişkenliğinden mi geldiğini ayıramıyoruz.

## Sonraki ölçüm
Aynı 5 sorgu, her biri 5 kez, 2 ve 4 hafta sonra. Perplexity için oturum açık olmalı (sorgu sınırı).
