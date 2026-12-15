# Sağlık iddiası düzeltme tablosu (2026-12-09). Shopify'a yazmaz.
# Alanlar: desc = descriptionHtml, p = custom.production, u = custom.usage.
# (alan, eski cümle, yeni cümle). Yeni boşsa cümle silinir.
# Başlık: ('H', eski başlık, yeni başlık) yeniden adlandırır; yeni None ise başlık ve altındaki paragraflar silinir.
# Dayanak: Sağlık Beyanı Yönetmeliği (RG 20.04.2023/32169) md.4(1)(i), md.5(2)(a), md.10(1).

E = {}

def add(h, *rows):
    E.setdefault(h, []).extend(rows)

# Birden çok üründe aynı başlık
for h in ['bademici-cig-yerli-xl-1', 'hurma-acve-ozel-xl-1', 'incir-duble', 'susam-kabuklu', 'zerdecal-toz']:
    add(h, ('H', 'Sağlıklı Tariflerde', 'Diğer Tariflerde'))
for h in ['bademici-kavrulmus-yerli-xl', 'kaju-cig']:
    add(h, ('H', 'Salata ve Sağlıklı Tariflerde', 'Salata ve Diğer Tariflerde'))
for h in ['kiraz-sapi', 'misir-puskulu']:
    add(h, ('H', 'Ödem Destekleyici İçeceklerde', None))
for h in ['limonlu-melisa-1', 'papatya']:
    add(h, ('H', 'Rahatlatıcı İçecek Olarak', 'Akşam Çayı Olarak'))
for h in ['cevizici', 'cevizici-ozel-maras']:
    add(h,
        ('u', 'Kahvaltıda bal ve peynirle birlikte, salatalarda veya sağlıklı bir ara öğün olarak tüketilebilir.',
              'Kahvaltıda bal ve peynirle birlikte, salatalarda veya ara öğünde tüketilebilir.'),
        ('u', 'hem tatlılarda hem de kahvaltılık tariflerde sık kullanılan besleyici bir yemiştir.',
              'hem tatlılarda hem de kahvaltılık tariflerde sık kullanılan bir yemiştir.'))
for h in ['dut-beyaz', 'dut-beyaz-cekirdeksiz-ozel']:
    add(h,
        ('u', 'Çay saatlerinde veya kuruyemiş tabaklarında sağlıklı bir ikram olarak sunulur.',
              'Çay saatlerinde veya kuruyemiş tabaklarında ikram olarak sunulur.'),
        ('u', 'Besleyici yapısı sayesinde gün içinde doğal ve pratik bir atıştırmalık olarak tüketilebilir.',
              'Gün içinde pratik bir atıştırmalık olarak tüketilebilir.'),
        ('u', 'hem geleneksel ikramlarda hem de sağlıklı tariflerde sık kullanılan bir kuru meyvedir.',
              'hem geleneksel ikramlarda hem de tatlı tariflerinde sık kullanılan bir kuru meyvedir.'))
for h in ['findikici-giresun-cig', 'findikici-giresun-kavrulmus']:
    add(h, ('desc', 'İçerdiği doymamış ya asitleri ile oldukça faydalı olan fındığımızı dedemizden gördüğümüz usulde el emeği ve sevgi ile hazırlıyoruz.',
                    'Fındığımızı dedemizden gördüğümüz usulde el emeği ve sevgi ile hazırlıyoruz.'))
for h in ['kaju-firinda-kavrulmus-kabuklu-xl-1', 'kaju-firinda-kavrulmus-kabuksuz-xl']:
    add(h, ('desc', 'Protein, lif ve sağlıklı yağlarla zenginleştirilmiş olan kajularımız, katkı maddesi içermez.',
                    'Kajularımız katkı maddesi içermez.'))
for h in ['karabiber-tane', 'karabiber-toz']:
    add(h, ('desc', 'Karabiberimiz, eşsiz aroması ve lezzetiyle yemeklerinize benzersiz bir tat katarken, sağlıklı ve doğal bir seçenek sunar.',
                    'Karabiberimiz, aromasıyla yemeklerinize keskin bir tat katar.'))
for h in ['kayisi-gunkurusu', 'kayisi-gunkurusu-ozel-xl']:
    add(h,
        ('u', 'Kahvaltıda veya sağlıklı ara öğünlerde tek başına ya da kuruyemişlerle birlikte tüketilebilir.',
              'Kahvaltıda veya ara öğünlerde tek başına ya da kuruyemişlerle birlikte tüketilebilir.'),
        ('u', 'yoğun aroması ve besleyici yapısıyla birçok tarifte kullanılabilir.',
              'yoğun aromasıyla birçok tarifte kullanılabilir.'))

add('ada-cayi',
    ('H', 'Sindirim Sonrası İçecek Olarak', 'Yemek Sonrası Çay Olarak'),
    ('u', 'Özellikle soğuk havalarda boğazı rahatlatan bir içecek olarak tercih edilir.', 'Özellikle soğuk havalarda sıcak içilir.'),
    ('desc', 'Geleneksel yöntemlerle hasat edilen yapraklarından elde edilen Ada çayı, günlük rutininize sağlık ve lezzet katmak için ideal seçimdir.',
             'Ada çayının yaprakları geleneksel yöntemlerle hasat edilir.'),
    ('desc', 'Stres giderici özellikleriyle tanınan bu çay, sıcak ya da soğuk olarak tüketildiğinde maksimum fayda sağlar.', 'Sıcak ya da soğuk içilebilir.'),
    ('u', 'Kendine has aroması ve ferahlatıcı etkisiyle bilinen ada çayı, en çok bitki çayı olarak tüketilen geleneksel şifalı bitkilerden biridir.',
          'Kendine has aromasıyla bilinen ada çayı en çok bitki çayı olarak içilir.'),
    ('u', 'Yemeklerden sonra rahatlatıcı bir bitki çayı olarak servis edilebilir.', 'Yemeklerden sonra bitki çayı olarak servis edilebilir.'),
    ('p', 'Bu aşama bitkinin şifalı bileşenlerini muhafaza etmek için kritik öneme sahiptir.', 'Bu aşama bitkinin aromasını korumak için önemlidir.'),
    ('desc', 'Zengin antioksidanlar ve doğal bileşenleriyle vücudunuzu destekleyen bu özel çay, her fincan içimde rahatlama ve ferahlık getirir.', ''))
add('andiz-pekmezi-630-gr',
    ('desc', 'Karadeniz bölgemize özgü olan Andız ağacının özünden elde edilen Andız Pekmezimizin birçok faydaları bulunuyor.',
             'Andız pekmezimiz, Karadeniz bölgemize özgü andız ağacının özünden elde edilir.'),
    ('desc', 'Boğaz ağrısı, öksürük ve sindirim sistemine birçok faydası vardır.', ''))
add('ay-cekirdek-siyah-dakota-xl',
    ('u', 'veya sağlıklı karışım kaselerine eklenebilir.', 'veya karışım kaselerine eklenebilir.'),
    ('u', 'hem sağlıklı hem de pratik bir atıştırmalıktır.', 'pratik bir atıştırmalıktır.'))
add('bademici-cig-yerli-xl-1',
    ('u', 'besleyici yapısı ve hafif aroması sayesinde', 'hafif aroması sayesinde'),
    ('u', 'hem geleneksel tariflerde hem de sağlıklı atıştırmalıklarda çok yönlü kullanılan bir yemiştir.',
          'hem geleneksel tariflerde hem de atıştırmalık olarak kullanılan bir yemiştir.'))
add('bademici-kavrulmus-yerli-xl',
    ('u', 'Salatalarda veya sağlıklı ara öğünlerde besleyici bir yemiş olarak tüketilebilir.', 'Salatalarda veya ara öğünlerde yemiş olarak tüketilebilir.'))
add('bamya-kurusu', ('desc', 'Aile sofrasında sağlıklı beslenmeyi destekleyen kaliteli bir üründür.', ''))
add('bamya-tohumu',
    ('desc', 'Doğal bamya tohumu ile sindirim ve metabolizmanızı destekleyin.', ''),
    ('desc', 'Çay olarak tüketilebilir, sağlıklı yaşam için geleneksel bir şifa kaynağıdır.', 'Bamya tohumu çay olarak demlenebilir.'),
    ('u', 'Yoğurt veya bal ile karıştırılarak besleyici bir karışım olarak tüketilebilir.', 'Yoğurt veya bal ile karıştırılarak da tüketilebilir.'))
add('bugday-asurelik-dogme',
    ('u', 'Çorbalara kıvam ve besleyici bir yapı kazandırır.', 'Çorbalara kıvam kazandırır.'),
    ('u', 'sağlıklı garnitürlerde', 'garnitürlerde'))
add('bugday-cerezi-gavurga',
    ('u', 'Yüksek lifli yapısı sayesinde gün içinde enerji veren sağlıklı bir atıştırmalık olarak tercih edilir.', 'Gün içinde atıştırmalık olarak tercih edilir.'),
    ('u', 'Anadolu’da geleneksel bir atıştırmalık olarak tüketilen besleyici bir üründür.', 'Anadolu’da geleneksel olarak tüketilen bir atıştırmalıktır.'))
add('cennet-hurmasi',
    ('u', 'Kurutulmuş hali ceviz veya fındık ile birlikte besleyici bir kış atıştırmalığı olarak sunulur.', 'Kurutulmuş hali ceviz veya fındık ile birlikte kış atıştırmalığı olarak sunulur.'),
    ('u', 'farklı tariflerde kullanılan besleyici bir meyvedir.', 'farklı tariflerde kullanılan bir meyvedir.'))
add('ceviz-kabuklu-maras-ozel',
    ('desc', 'Sepetinize ekleyerek sağlıklı bir atıştırmalıkla beslenme rutininizi destekleyebilirsiniz.', ''),
    ('u', 'Peynir ve bal ile birlikte kahvaltı sofralarında besleyici bir seçenek olarak tüketilir.', 'Peynir ve bal ile birlikte kahvaltı sofralarında tüketilir.'),
    ('desc', 'Doğal Kabuklu Ceviz ürünümüz, besleyici ve lezzetli bir atıştırmalık seçeneği sunuyor.', ''),
    ('desc', 'Protein, lif ve antioksidanlarla zenginleştirilmiş olan cevizlerimiz katkı maddesi içermez.', 'Cevizlerimiz katkı maddesi içermez.'),
    ('u', 'Kabuğu kırılarak doğal haliyle sağlıklı bir ara öğün olarak tüketilebilir.', 'Kabuğu kırılarak ara öğünde tüketilebilir.'))
add('corbalik-antep-tarhana',
    ('H', 'Besleyici Öğünlerde', 'Pratik Öğünlerde'),
    ('u', 'Fermente yapısı sayesinde besleyici ve pratik bir öğün alternatifi sunar.', 'Pratik bir öğün alternatifidir.'),
    ('u', 'Gaziantep mutfağının en besleyici kış lezzetlerinden biridir.', 'Gaziantep mutfağının bilinen kış lezzetlerinden biridir.'),
    ('u', 'sofralarda yer alan geleneksel ve besleyici bir çorba temelidir.', 'sofralarda yer alan geleneksel bir çorba temelidir.'))
add('defne-yapragi',
    ('desc', 'Doğal tarım yöntemlerimizle elde ettiğimiz defne yaprağı, sağlıklı ve kaliteli bir seçenek olup, lezzetli yemeklerimizin vazgeçilmez bir parçası haline geliriz.',
             'Doğal tarım yöntemlerimizle elde ettiğimiz defne yaprağı, yemeklerin vazgeçilmez baharatlarından biridir.'))
add('deve-gozu',
    ('H', 'Sindirim Destekleyici Olarak', 'Yemek Sonrası Çay Olarak'),
    ('u', 'Yemeklerden sonra sindirim sistemini desteklemek amacıyla bitki çayı şeklinde tercih edilir.', 'Yemeklerden sonra bitki çayı olarak içilir.'),
    ('H', 'Bitkisel Kürlerde', None),
    ('u', 'Deve gözü, yemeklerde kullanılmaz; daha çok bitki çayı ve bitkisel kürlerde değerlendirilen geleneksel bir bitkidir.',
          'Deve gözü yemeklerde kullanılmaz; daha çok bitki çayı olarak değerlendirilir.'),
    ('p', 'çiçeklerinin en canlı ve etken maddeler bakımından en zengin olduğu dönemde hasat edilir.', 'çiçeklerinin en canlı olduğu dönemde hasat edilir.'),
    ('p', 'doğal aromasını ve faydalı bileşenlerini koruyacak şekilde', 'doğal aromasını koruyacak şekilde'))
add('dut-beyaz',
    ('desc', 'Reçel ve şurup yapımında sıklıkla kullanılan, cilde iyi gelen ve antioksidan özelliği olan beyaz dutu sizler için kimyasal ve koruyucu katmadan hazırlıyoruz.',
             'Reçel ve şurup yapımında sıklıkla kullanılan beyaz dutu sizler için kimyasal ve koruyucu katmadan hazırlıyoruz.'))
add('dut-beyaz-cekirdeksiz-ozel',
    ('desc', 'Besleyici değerleri ve antioksidan değerleri ile birçok faydası olan dut kurumuzda herhangi bir koruyucu, kimyasal veya katkı maddesi kullanmıyoruz.',
             'Dut kurumuzda herhangi bir koruyucu, kimyasal veya katkı maddesi kullanmıyoruz.'))
add('erik-kurusu-siyah-cekirdeksiz',
    ('u', 'Kek, granola ve sağlıklı tatlı tariflerinde', 'Kek, granola ve tatlı tariflerinde'),
    ('u', 'Doğrudan tüketilerek besleyici bir atıştırmalık olarak tercih edilebilir.', 'Doğrudan atıştırmalık olarak tüketilebilir.'))
add('findikici-giresun-cig',
    ('u', 'Bal ile birlikte veya kahvaltılık karışımlarda besleyici bir alternatif sunar.', 'Bal ile birlikte veya kahvaltılık karışımlarda tüketilebilir.'),
    ('u', 'hem geleneksel tatlılarda hem de sağlıklı atıştırmalıklarda sık tercih edilen bir üründür.', 'hem geleneksel tatlılarda hem de atıştırmalık olarak sık tercih edilen bir üründür.'))
add('firik-bulguru',
    ('desc', 'Doğal ve işlenmemiş yapısı ile sağlıklı beslenme tercihlerinize uygun bir seçenektir.', ''),
    ('u', 'Besleyici salata kaselerinde ve sağlıklı garnitürlerde tercih edilebilir.', 'Salata kaselerinde ve garnitürlerde tercih edilebilir.'))
add('fistik-ezmesi-sargili',
    ('u', 'Yüksek fıstık oranı sayesinde gün içinde doğal bir enerji kaynağı olarak tüketilebilir.', 'Gün içinde atıştırmalık olarak tüketilebilir.'))
add('fistik-ezmesi-sivi-kahvaltilik',
    ('desc', 'sofrana sağlık ve tat katmak için hemen sipariş ver!', 'sofrana tat katmak için hemen sipariş ver!'),
    ('u', 'Smoothie, meyve kâsesi ve sağlıklı atıştırmalık karışımlarında doğal bir enerji kaynağı olarak kullanılabilir.', 'Smoothie, meyve kâsesi ve atıştırmalık karışımlarında kullanılabilir.'))
add('fitil-lokum-bol-fistikli',
    ('desc', 'Doğal bileşenleri sayesinde sağlıklı bir seçim olan bu lokum, misafirlerinizi ağırlamak veya özel anlarınızı tatlandırmak için mükemmel bir tercih olacaktır.',
             'Bu lokum misafir ikramında ve özel günlerde sunulur.'))
add('hashas-mavi', ('u', 'Kahvaltı kaselerinde ve sağlıklı atıştırmalıklarda', 'Kahvaltı kaselerinde ve atıştırmalıklarda'))
add('hurma-acve-ozel-xl-1',
    ('u', 'Acve hurması, doğal enerji kaynağı olması nedeniyle hem günlük tüketimde hem de özel sunumlarda sık tercih edilir.', 'Acve hurması hem günlük tüketimde hem de özel sunumlarda sık tercih edilir.'),
    ('u', 'hem geleneksel ikramlarda hem de sağlıklı beslenme tariflerinde tercih edilen değerli bir meyvedir.', 'hem geleneksel ikramlarda hem de farklı tariflerde tercih edilen bir meyvedir.'))
add('ihlamur-cicegi',
    ('desc', 'Geleneksel Türk kültüründe yüzyıllardır değer gören bu çiçek, ferah aroması ve sakinleştirici özellikleriyle bilinir.',
             'Geleneksel Türk kültüründe yüzyıllardır değer gören bu çiçek, ferah aromasıyla bilinir.'),
    ('H', 'Bağışıklık Destekleyici İçeceklerde', 'Kış İçeceklerinde'),
    ('H', 'Rahatlatıcı Akşam İçeceği', 'Akşam Çayı Olarak'),
    ('desc', 'Sıcak su ile demlenerek içilen ıhlamur, stres giderici ve rahatlatıcı etkisiyle vücudu ve zihni dengeye getirir.', 'Ihlamur sıcak suda demlenerek içilir.'),
    ('u', 'Yatmadan önce içilen ıhlamur çayı, rahatlatıcı bir bitki içeceği olarak tercih edilir.', 'Ihlamur çayı akşam saatlerinde ve yatmadan önce de içilir.'),
    ('u', 'Hoş kokusu ve yatıştırıcı etkisiyle bilinen ıhlamur çiçeği', 'Hoş kokusuyla bilinen ıhlamur çiçeği'),
    ('p', 'Bu aşama çiçeklerin renk, aroma ve faydalı bileşenlerini muhafaza eder.', 'Bu aşama çiçeklerin renk ve aromasını korur.'))
add('incir-duble',
    ('u', 'enerji topları ve sağlıklı atıştırmalık tariflerinde', 'enerji topları ve atıştırmalık tariflerinde'),
    ('u', 'hem geleneksel mutfakta hem de modern sağlıklı tariflerde rahatlıkla değerlendirilebilen besleyici bir kuru meyvedir.',
          'hem geleneksel mutfakta hem de modern tariflerde değerlendirilebilen bir kuru meyvedir.'))
add('incir-ozel-xl',
    ('u', 'hem geleneksel hem de modern tariflerde kullanılan besleyici bir kuru meyvedir.', 'hem geleneksel hem de modern tariflerde kullanılan bir kuru meyvedir.'),
    ('u', 'enerji topları ve sağlıklı atıştırmalık tariflerinde', 'enerji topları ve atıştırmalık tariflerinde'))
add('irmik', ('u', 'Ayrıca bebek muhallebilerinde de kullanılır.', ''))
add('kabak-cekirdek-ozel-xl',
    ('u', 'Salatalara ve sağlıklı atıştırmalık karışımlarına', 'Salatalara ve atıştırmalık karışımlarına'),
    ('u', 'bazı tariflerde kullanılabilen besleyici bir üründür.', 'bazı tariflerde kullanılabilen bir üründür.'),
    ('desc', 'Özellikle içerdiği protein ve yağ içerikleri sayesinde prostat sağlığına birebir.', ''),
    ('u', 'Besleyici yapısı sayesinde gün içinde pratik bir ara öğün olarak tüketilebilir.', 'Gün içinde pratik bir ara öğün olarak tüketilebilir.'))
add('kaju-cig',
    ('u', 'hem de modern sağlıklı tariflerde tercih edilen', 'hem de modern tariflerde tercih edilen'),
    ('u', 'smoothie karışımlarında ve sağlıklı atıştırmalık tariflerinde', 'smoothie karışımlarında ve atıştırmalık tariflerinde'),
    ('u', 'birçok tarifte kullanılan besleyici bir yemiştir.', 'birçok tarifte kullanılan bir yemiştir.'))
add('kaju-firinda-kavrulmus-kabuksuz-xl',
    ('u', 'çeşitli tariflerde kullanılan besleyici bir kuruyemiştir.', 'çeşitli tariflerde kullanılan bir kuruyemiştir.'),
    ('u', 'Tek başına gün içinde pratik ve besleyici bir atıştırmalık olarak tüketilir.', 'Tek başına gün içinde pratik bir atıştırmalık olarak tüketilir.'),
    ('u', 'Enerji veren yapısı sayesinde sağlıklı ara öğün olarak tercih edilir.', 'Ara öğünde de tercih edilir.'),
    ('p', 'kavrulmasıyla hazırlanan besleyici bir kuruyemiştir.', 'kavrulmasıyla hazırlanan bir kuruyemiştir.'))
add('kakao-ozel',
    ('desc', 'Yüksek kakao içeriği sayesinde antioksidan açısından zengindir ve sağlıklı bir yaşam tarzının parçası olabilir.', ''),
    ('u', 'Enerji topları, sağlıklı atıştırmalıklar ve smoothie kaselerinde', 'Enerji topları, atıştırmalıklar ve smoothie kaselerinde'))
add('karabiber-toz', ('p', 'Paketleme öncesinde mikrobiyolojik analizler ve kalite kontrol testleri gerçekleştirilir.', ''))
add('karanfil', ('desc', 'Sağlık açısından da faydalı olan karanfil, sindirim sistemini destekler ve antioksidan özellikleriyle vücudunuzu korur.', ''))
add('karisik-antep-cerezi', ('u', 'Gün içinde enerji veren sağlıklı bir ara öğün olarak tüketilebilir.', 'Gün içinde ara öğünde tüketilebilir.'))
add('kayisi-sari-ozel',
    ('u', 'Kahvaltılarda veya sağlıklı atıştırmalık tabaklarında', 'Kahvaltılarda veya atıştırmalık tabaklarında'),
    ('u', 'tariflerde kullanılabilen besleyici bir kuru meyvedir.', 'tariflerde kullanılabilen bir kuru meyvedir.'),
    ('desc', 'Sarı kayısımız, C vitamini, lif ve antioksidanlar açısından zengindir.', ''))
add('keciboynuzu-pekmezi',
    ('u', 'Tahin ile birlikte tüketilerek kahvaltı sofralarında doğal bir enerji kaynağı olarak yer alır.', 'Tahin ile birlikte kahvaltı sofralarında yer alır.'))
add('keciboynuzu-tane',
    ('desc', 'Katkısız, sağlıklı ve taze.', 'Katkısız ve taze.'),
    ('u', 'geleneksel ürünlerin hazırlanmasında kullanılan besleyici bir üründür.', 'geleneksel ürünlerin hazırlanmasında kullanılan bir üründür.'),
    ('u', 'Kurutulmuş haliyle çiğnenerek doğal ve besleyici bir atıştırmalık olarak tüketilebilir.', 'Kurutulmuş haliyle çiğnenerek atıştırmalık olarak tüketilebilir.'),
    ('H', 'Bitkisel Kür ve Karışımlarda', None))
add('keciboynuzu-toz',
    ('u', 'yoğurt karışımlarında besleyici bir bileşen olarak tercih edilir.', 'yoğurt karışımlarında tercih edilir.'))
add('kendir-tohumu-cig',
    ('H', 'Sağlıklı Atıştırmalıklarda', 'Atıştırmalıklarda'),
    ('u', 'tariflere hem besleyici değer hem doğal bir doku kazandırmak için güvenle tercih edilir.', 'tariflere doğal bir doku kazandırmak için tercih edilir.'),
    ('u', 'besleyici yapısı ve hafif fındıksı aromasıyla öne çıkar.', 'hafif fındıksı aromasıyla öne çıkar.'))
add('kendir-tohumu-kavrulmus',
    ('u', 'modern tariflerde kullanılan besleyici bir tohumdur.', 'modern tariflerde kullanılan bir tohumdur.'),
    ('p', 'kavrulmasıyla hazırlanan besleyici bir üründür.', 'kavrulmasıyla hazırlanan bir üründür.'),
    ('u', 'geleneksel olarak tüketilen aromatik ve besleyici bir çerezdir.', 'geleneksel olarak tüketilen aromatik bir çerezdir.'),
    ('p', 'doğal yağ yapısını ve besleyici özelliklerini korur.', 'doğal yağ yapısını ve aromasını korur.'))
# keten ve kendir açıklaması aynı keten metni; kendir için kendi kullanım metninden tek cümle.
KETEN_DESC = '<p>Keten tohumu küçük, kahverengi veya altın renkli tohumlardır.</p>'
KENDIR_DESC = '<p>Kavrulmuş kendir tohumu (çedene), Anadolu’da geleneksel olarak tüketilen aromatik bir çerezdir.</p>'
add('keten-tohumu',
    ('DESC=', KETEN_DESC),
    ('H', 'Kahvaltı ve Sağlıklı Karışımlarda', 'Kahvaltı Karışımlarında'),
    ('u', 'hem geleneksel hem modern tariflerde kullanılan besleyici bir tohumdur.', 'hem geleneksel hem modern tariflerde kullanılan bir tohumdur.'),
    ('u', 'Salatalarda da besleyici bir katkı sağlar.', 'Salatalara da eklenir.'))
add('kendir-tohumu-kavrulmus', ('DESC=', KENDIR_DESC))
add('kimyon-toz',
    ('desc', 'Yüksek kaliteli kimyonumuz, doğal antioksidanlar içererek sindirim sağlığını destekler.', ''),
    ('u', 'Nohut ve fasulye yemeklerinde sindirimi destekleyici olarak da tercih edilir.', 'Nohut ve kuru fasulye yemeklerine de konur.'))
add('kiraz-sapi',
    ('p', 'renk, aroma ve mineral içeriğini korumak için önemlidir.', 'renk ve aromasını korumak için önemlidir.'),
    ('p', 'doğal bileşenlerini ve aromasını koruyacak şekilde', 'aromasını koruyacak şekilde'))
add('misir-puskulu',
    ('p', 'koçanlar süt olgunluğu dönemindeyken ve etken maddeler açısından en zengin olduğu zamanda özenle toplanır.', 'koçanlar süt olgunluğu dönemindeyken özenle toplanır.'))
add('kisnis',
    ('u', 'Nohut ve mercimek gibi bakliyat yemeklerinde sindirimi destekleyici olarak tercih edilir.', 'Nohut ve mercimek gibi bakliyat yemeklerinde de kullanılır.'),
    ('desc', 'Sağlığa faydalı özellikleriyle de bilinir.', ''))
for h in ['leblebi-citir', 'leblebi-sari-tuzlu']:
    add(h, ('u', 'sağlıklı atıştırmalık karışımlarında', 'atıştırmalık karışımlarında'))
add('limonlu-melisa-1',
    ('u', 'Limonlu melisa, özellikle rahatlatıcı bitki çayı olarak tüketilen aromatik bir bitkidir.', 'Limonlu melisa en çok bitki çayı olarak içilen aromatik bir bitkidir.'),
    ('u', 'Stresli günlerde veya yatmadan önce tüketilen bitki çayları arasında sık tercih edilir.', 'Akşam saatlerinde veya yatmadan önce içilen bitki çayları arasında sık tercih edilir.'))
add('lolaz-borulce',
    ('u', 'Yemeğe besleyici bir yapı kazandırır.', 'Yemeğe kıvam kazandırır.'),
    ('u', 'besleyici yapısı ve hafif aromasıyla', 'hafif aromasıyla'))
add('mas-fasulyesi-yerli',
    ('u', 'Yemeklere besleyici ve doyurucu bir yapı kazandırır.', 'Yemeklere kıvam kazandırır.'),
    ('u', 'tariflere hem besleyici değer hem dengeli bir bakliyat aroması kazandırır.', 'tariflere dengeli bir bakliyat aroması kazandırır.'))
add('mercimek-corbalik-kirmizi',
    ('u', 'tariflere hem besleyici değer hem de doğal bir kıvam kazandıran temel bir bakliyattır.', 'tariflere doğal bir kıvam kazandıran temel bir bakliyattır.'))
add('mercimek-pilavlik-antep',
    ('u', 'çorbalarda hem kıvam hem besleyici değer sağlar.', 'çorbalarda kıvam sağlar.'))
add('mercimek-yesil',
    ('u', 'modern mutfakta sık kullanılan besleyici bir bakliyattır.', 'modern mutfakta sık kullanılan bir bakliyattır.'),
    ('u', 'birçok yemekte tercih edilen besleyici bir bakliyattır.', 'birçok yemekte tercih edilen bir bakliyattır.'),
    ('u', 'vegan tariflerde ve sağlıklı öğün kaselerinde', 'vegan tariflerde ve öğün kaselerinde'))
add('muskat-hint-cevizi',
    ('desc', 'Tropikal bölgelerde yetişen Muskat cevizi meyvesinden elde ettiğimiz ürünümüzün birden çok faydası bulunmaktadır.', ''))
add('nar-eksisi',
    ('desc', 'Salatalarınızda ve yemeklerinizde vazgeçilmeziniz olacak bu ürünü, sağlıklı günlerde tüketmeniz dileğiyle, afiyet olsun.', 'Salatalarınızda ve yemeklerinizde afiyetle kullanın.'))
add('nohut-xl', ('u', 'fırınlanarak sağlıklı atıştırmalık olarak', 'fırınlanarak atıştırmalık olarak'))
add('nohut-yerli',
    ('u', 'fırınlanarak sağlıklı atıştırmalık olarak', 'fırınlanarak atıştırmalık olarak'),
    ('u', 'tariflere hem besleyici değer hem de dengeli bir bakliyat aroması kazandırır.', 'tariflere dengeli bir bakliyat aroması kazandırır.'),
    ('u', 'Yoğun aroması ve besleyici yapısıyla bilinen yerli nohut', 'Yoğun aromasıyla bilinen yerli nohut'))
add('ozel-et-kofte-baharati',
    ('desc', 'Tarım kimyasallarına karşı bağımsız laboratuvar analizlerinden geçiren ve özenle seçtiğimiz baharatlar arasında yeni bahar, karabiber, hint cevizi, kimyon ve karanfil bulunuyor.',
             'Özenle seçtiğimiz baharatlar arasında yeni bahar, karabiber, hint cevizi, kimyon ve karanfil bulunuyor.'),
    ('p', 'Aflatoksin ve saflık testleri tamamlanan karışım, aromasını koruyacak ambalajlama yöntemleriyle sizlere sunulur.',
          'Karışım, aromasını koruyacak şekilde ambalajlanarak sizlere sunulur.'))
add('papatya',
    ('p', 'uçucu yağ ve etken maddelerin en yoğun olduğu tam çiçeklenme döneminde', 'tam çiçeklenme döneminde'),
    ('p', 'renk, aroma ve faydalı bileşenlerini muhafaza eder.', 'renk ve aromasını korur.'),
    ('u', 'Hafif aroması ve rahatlatıcı etkisiyle bilinen papatya, en çok bitki çayı olarak tüketilen geleneksel bitkilerden biridir.', 'Hafif aromalı papatya en çok bitki çayı olarak içilir.'),
    ('u', 'Papatya, özellikle rahatlatıcı bitki çayı olarak tüketilen doğal ve geleneksel bir bitkidir.', ''))
add('patlican-kurusu-dogranmis-bork', ('desc', 'Şimdiden afiyet olsun, sağlıklı günlerde tüketmeniz dileğiyle!', 'Şimdiden afiyet olsun!'))
add('pilavlik-yer-fistigi', ('desc', 'Yüksek besin değeriyle sağlıklı bir atıştırmalık alternatifi.', ''))
add('pirinc-unu-yuvarlamalik', ('H', 'Bebek Mamalarında', None))
add('rezene',
    ('u', 'Salata soslarında ve sağlıklı atıştırmalıklarda', 'Salata soslarında ve atıştırmalıklarda'),
    )
add('sadeyag',
    ('desc', 'Sütten elde edilen doğal bir yağ olan sadeyağ, sağlıklı ve doğal bir üretim süreciyle sizler için hazırlanır.', 'Sütten elde edilen sadeyağ, doğal bir üretim süreciyle sizler için hazırlanır.'))
add('sirke-form-500-cc',
    ('desc', 'Bu özel fermantasyon süreci, sirkenin karakteristik tat ve aromasını zenginleştirerek sağlıklı bir ürün elde etmemizi sağlamıştır.',
             'Bu fermantasyon süreci sirkeye karakteristik tadını ve aromasını verir.'))
add('sucuk-baharati',
    ('desc', 'Tarım kimyasallarına karşı bağımsız laboratuvar analizlerinden geçiren ve özenle seçtiğimiz baharatlarımızı kullanıyoruz.', 'Özenle seçtiğimiz baharatlarımızı kullanıyoruz.'))
add('susam', ('u', 'sağlıklı atıştırmalıklarda', 'atıştırmalıklarda'))
add('tahin-helva-fistikli',
    ('desc', 'Sadece doğal malzemelerle lezzetli ve sağlıklı bir tatlı sunuyoruz.', 'Sadece doğal malzemelerle hazırlıyoruz.'),
    ('u', 'tatlı olarak tüketilen besleyici bir geleneksel lezzettir.', 'tatlı olarak tüketilen geleneksel bir lezzettir.'))
add('un-baklavalik', ('p', 'Paketleme öncesinde uygulanan protein oranı, elastikiyet ve kül değeri analizleri, unun kalite standartlarını doğrular.', ''))
add('uzum-sari-cekirdeksiz-izmir',
    ('u', 'modern tariflerde sık tercih edilen besleyici bir kuru meyvedir.', 'modern tariflerde sık tercih edilen bir kuru meyvedir.'),
    ('u', 'kahvaltı karışımlarında veya sağlıklı atıştırmalıklarda yer alabilir.', 'kahvaltı karışımlarında veya atıştırmalık tabaklarında yer alabilir.'),
    ('desc', 'İçerdiği C vitamini ve minarelleri ile sağlığa birçok faydası olan sarı üzümü sizler için özenle hazırlıyoruz.', 'Sarı üzümü sizler için özenle hazırlıyoruz.'))
add('uzum-sucuk-cevizli',
    ('desc', 'Yüksek enerji kaynağı olan cevizli sucuk, hem tatlı ihtiyacınızı doğal yolla karşılar hem de bağışıklığı destekleyen mineraller ve antioksidanlar açısından zengindir.', ''),
    ('u', 'Doğal içeriği sayesinde çocuklar ve yetişkinler için besleyici bir ara öğün olarak kullanılabilir.', 'Çocuklar ve yetişkinler için ara öğünde tüketilebilir.'),
    ('H', 'Sağlıklı Ara Öğünlerde', 'Ara Öğünlerde'))
add('uzum-sucuk-fistikli',
    ('u', 'Besleyici içeriği sayesinde gün içinde doğal bir atıştırmalık olarak tüketilebilir.', 'Gün içinde atıştırmalık olarak tüketilebilir.'),
    ('desc', 'Kahve yanında, spor öncesi enerji desteği olarak ya da çocuklara sağlıklı tatlı alternatifi olarak tercih edilebilir.', 'Kahve yanında ya da çocuklara tatlı olarak verilebilir.'))
add('yesil-cay-seylan',
    ('desc', 'Yüksek düzeyde antioksidanlar ve doğal bileşenler içerir.', ''),
    ('desc', 'Düşük kafein içeriğiyle bilinir ve enerjik bir uyanıklık sağlarken sakinleştirici etkisiyle de tercih edilir.', ''),
    ('u', 'hafif içimi ve antioksidan içeriğiyle en çok tüketilen', 'hafif içimiyle en çok tüketilen'),
    ('H', 'Günlük Sağlıklı İçeceklerde', 'Günlük İçeceklerde'),
    ('u', 'hem sıcak hem de soğuk tüketilebilen sağlıklı bir çay çeşididir.', 'hem sıcak hem de soğuk tüketilebilen bir çay çeşididir.'),
    ('p', 'canlı yeşil rengini, antioksidan değerini ve yumuşak içimini korur.', 'canlı yeşil rengini ve yumuşak içimini korur.'),
    ('u', 'iced tea veya sağlıklı içeceklerde', 'iced tea veya soğuk içeceklerde'))
add('zencefil-toz', ('p', 'doğal aromasının ve aktif bileşenlerinin korunmasını sağlar.', 'doğal aromasının korunmasını sağlar.'))
add('zerdecal-tane', ('u', 'Smoothie kaselerinde ve sağlıklı içeceklerde besin değerini artırmak için kullanılır.', 'Smoothie kaselerinde ve içeceklerde renk ve aroma için kullanılır.'))
add('zerdecal-toz',
    ('p', 'Ardından, zerdeçalın aktif bileşeni olan kurkuminin sabitlenmesi ve doğal renginin ortaya çıkması için',
          'Ardından, zerdeçalın doğal renginin ortaya çıkması için'))

# Yeni alt metinler (8 Aralık dosyasında olmayanlar). İddia içeren her görselin alt metni değişir.
ALT_YENI = {
    'papatya': 'Fincanda demlenmiş papatya çayı ve sarı göbekli kuru papatya çiçekleri.',
    'limonlu-melisa-1': 'Fincanda demlenmiş limon kokulu melisa çayı.',
    'corbalik-antep-tarhana': 'Metal tabakta sıkma tarhana, yanında kuru nane ve pul biber ile sunulmuş yoğurtlu tarhana.',
    'sirke-elma-500-cc': 'Yakından görünüm elma sirkesi şişesinin dibi, doğal fermantasyonla oluşan tortusu (sirke anası) görünen filtresiz sirke.',
    'biber-salca-psikopat-aci': 'Cam kavanozda acı biber salçası ve yanında kuru sivri biberler, geleneksel Antep usulü acı salça.',
}

# Yeni meta açıklamalar (150-160 karakter, sipariş çağrısıyla biter).
SEO = {
 'kimyon-toz': 'Kimyon toz: tane kimyonun düşük ısılı değirmende öğütülmüş, katkısız hali. Mercimek köftesi, lahmacun harcı ve bakliyat yemekleri için hemen sipariş verin.',
 'kimyon-tane': 'Tane kimyon: bütün kimyon tohumu. Köfte harcında, bakliyat yemeklerinde ve turşuda kullanın, isterseniz evde taze öğütün. Katkısız tane kimyonu hemen sipariş verin!',
 'papatya': 'Kurutulmuş papatya çiçeğiyle demlikte ya da fincanda papatya çayı hazırlayın. Ihlamur, melisa veya rezeneyle karışım çayı da yapılır. Hemen sipariş verin!',
 'kiraz-sapi': 'Kurutulmuş kiraz sapıyla demleme bitki çayı hazırlayın. Tek başına ya da yeşil çay, mısır püskülü ve rezeneyle karıştırarak demleyin. Hemen sipariş verin!',
 'misir-puskulu': 'Kurutulmuş mısır püskülüyle demleme bitki çayı hazırlayın. Tek başına ya da kiraz sapı, rezene veya yeşil çayla karıştırarak demleyin. Hemen sipariş verin!',
 'limonlu-melisa-1': 'Kurutulmuş limonlu melisa yapraklarıyla limon kokulu bitki çayı hazırlayın. Akşam çayı olarak ya da başka bitkilerle karıştırarak demleyin. Hemen sipariş verin!',
 'sirke-alic-500-cc': 'Alıç sirkesi: alıç meyvesinin doğal fermantasyonuyla yapılan katkısız sirke. Salatada, turşuda ve marinasyonda kullanın. 500 cc şişeyi hemen sipariş verin!',
 'sirke-form-500-cc': 'Form sirkesi: kayısı ve elmayla hazırlanan, doğal fermantasyonla yapılan katkısız karışım sirke. Salatada ve soslarda kullanın. 500 cc şişeyi hemen sipariş verin!',
 'bulgur-koftelik': 'Köftelik bulgur: ince çekilmiş, katkısız bulgur. Çiğ köfte, içli köfte, kısır ve mercimek köftesi için Gaziantep usulü köftelik bulguru hemen sipariş verin!',
 'bulgur-koftelik-esmer-siyah': 'Esmer köftelik bulgur: ince çekilmiş esmer buğday bulguru. Çiğ köfte, kısır ve içli köfte harcında kullanın. Katkısız esmer köftelik bulguru hemen sipariş verin!',
 'bulgur-pilavlik-altin-iri': 'Pilavlık altın iri bulgur: tanesi dağılmayan, iri çekilmiş bulgur. Bulgur pilavı, firikli ve nohutlu pilavlar için katkısız iri bulguru hemen sipariş verin!',
 'bulgur-pilavlik-altin-orta': 'Pilavlık altın orta bulgur: orta boy çekilmiş bulgur. Domatesli bulgur pilavı, sebzeli pilav ve dolma içi için katkısız orta bulguru hemen sipariş verin!',
 'firik-bulguru': 'Firik bulguru: yeşilken hasat edilip közlenen buğdaydan yapılan, isli aromalı bulgur. Firik pilavı ve salatalar için katkısız firik bulgurunu hemen sipariş verin!',
 'lolaz-borulce': 'Lolaz börülce: Gaziantep’te lolaz denen siyah gözlü kuru börülce. Zeytinyağlı lolaz, salata ve etli yemekler için katkısız kuru börülceyi hemen sipariş verin!',
 'mas-fasulyesi-yerli': 'Yerli maş fasulyesi: küçük taneli yeşil bakliyat. Maş çorbası, pilav, salata ve filiz çimlendirmek için katkısız yerli maş fasulyesini hemen sipariş verin!',
 'mercimek-corbalik-kirmizi': 'Çorbalık kırmızı mercimek: çabuk dağılıp kıvam veren kabuksuz mercimek. Mercimek çorbası ve mercimek köftesi için katkısız kırmızı mercimeği hemen sipariş verin!',
 'mercimek-pilavlik-antep': 'Antep pilavlık mercimek: tanesi dağılmayan yeşil mercimek. Mercimekli bulgur pilavı ve alaca çorba için katkısız Antep pilavlık mercimeği hemen sipariş verin!',
 'mercimek-yesil': 'Yeşil mercimek: haşlayınca diri kalan iri taneli mercimek. Yeşil mercimek yemeği, salata ve pilavlar için katkısız yeşil mercimeği Almacı Pazarı’ndan sipariş verin!',
 'nohut-xl': 'İri taneli XL nohut: haşlayınca dolgun kalan kuru nohut. Etli nohut, humus, pilav ve fırında nohut için katkısız XL nohutu Almacı Pazarı’ndan hemen sipariş verin!',
 'nohut-yerli': 'Yerli nohut: yurt içinde yetişen kuru nohut. Etli nohut, humus, nohutlu pilav ve salatalar için katkısız yerli nohutu Almacı Pazarı’ndan hemen sipariş verin!',
 'pirinc-sariceltik': 'Sarıçeltik pirinci: Anadolu’nun geleneksel yerli pirinç çeşidi. Tane tane pilav, dolma ve sütlaç için katkısız Sarıçeltik pirincini hemen sipariş verin!',
 'dut-pekmezi': 'Dut pekmezi: dut şırasının kaynatılıp koyulaştırılmasıyla yapılan katkısız pekmez. Kahvaltıda tahinle ya da tatlılarda kullanın. Hemen sipariş verin!',
 'keciboynuzu-pekmezi': 'Keçiboynuzu (harnup) pekmezi: katkısız ve koruyucusuz, koyu kıvamlı pekmez. Kahvaltıda tahinle karıştırarak ya da tatlılarda kullanın. Hemen sipariş verin!',
 'andiz-pekmezi-630-gr': 'Andız pekmezi: andız ağacının özünden yapılan, siyah renkli ve yoğun kıvamlı katkısız pekmez. Kahvaltıda kaşıkla ya da tahinle tüketin. Hemen sipariş verin!',
 'bademici-cig-yerli-xl-1': 'Çiğ yerli badem içi XL: kavrulmamış, tuzsuz ve katkısız iri badem. Kahvaltıda, tatlılarda ve kurabiye tariflerinde kullanın. Hemen sipariş verin!',
 'antep-fistik-agacalti-ben': 'Ağaçaltı ben fıstık: ağacın altına dökülen, kabuğunda ben lekesi olan Antep fıstığı. Katkısız, aflatoksin analizli kavrulmuş fıstığı hemen sipariş verin!',
 'bugday-cerezi-gavurga': 'Buğday çerezi (gavurga): kavrulmuş buğdaydan yapılan geleneksel Anadolu çerezi. Katkısız gavurgayı ara öğünde ya da kuruyemiş tabağında sunun. Hemen sipariş verin!',
 'findikici-giresun-cig': 'Giresun çiğ fındık içi: kavrulmamış, katkısız fındık. Tatlılarda, kahvaltıda ve fındık ezmesi yapımında kullanın. Giresun fındık içini hemen sipariş verin!',
 'kaju-cig': 'Çiğ kaju: kavrulmamış, tuzsuz ve katkısız iri kaju. Kaju sosu, vegan tarifler, salata ve smoothie için kullanın. Çiğ kajuyu Almacı Pazarı’ndan hemen sipariş verin!',
 'kendir-tohumu-kavrulmus': 'Kavrulmuş kendir tohumu (çedene): Anadolu’da çerez olarak yenen aromatik tohum. Kahvaltıda, salatada ve hamur işlerinde kullanın. Hemen sipariş verin!',
 'leblebi-citir': 'Çıtır leblebi: nohudun kavrulmasıyla yapılan geleneksel çerez. Kuruyemiş tabağında, salata ve kahvaltı kaselerinde çıtırlık için kullanın. Hemen sipariş verin!',
 'leblebi-tuzsuz-dagli': 'Tuzsuz dağlı leblebi: tuz eklenmeden kavrulmuş geleneksel nohut çerezi. Kuruyemiş tabağında ya da tatlı ve salata tariflerinde kullanın. Hemen sipariş verin!',
 'kaju-firinda-kavrulmus-kabuklu-xl-1': 'Fırında kavrulmuş kabuklu XL kaju: iri taneli, zarıyla kavrulmuş kaju. Kuruyemiş tabağında ve ikramlarda sunun. Katkısız kavrulmuş kajuyu hemen sipariş verin!',
 'kaju-firinda-kavrulmus-kabuksuz-xl': 'Fırında kavrulmuş kabuksuz XL kaju: kızartılmadan fırında kavrulmuş iri kaju. Kuruyemiş tabağında, salatada ve tatlılarda kullanın. Hemen sipariş verin!',
 'ceviz-kabuklu-maras-ozel': 'Kahramanmaraş kabuklu ceviz: katkısız ve taze, kabuğu kırılarak yenen ceviz. Kahvaltıda peynir ve balla, tatlılarda ve ara öğünde tüketin. Hemen sipariş verin!',
 'dut-beyaz': 'Beyaz dut kurusu: güneşte kurutulmuş, koruyucusuz ve katkısız dut. Reçel, şurup ve pekmez yapımında ya da atıştırmalık olarak kullanın. Hemen sipariş verin!',
 'dut-beyaz-cekirdeksiz-ozel': 'Çekirdeksiz beyaz dut kurusu: doğal tatlılığı olan katkısız kuru dut. Kahvaltıda, kuruyemiş tabağında ve tatlı tariflerinde kullanın. Hemen sipariş verin!',
 'erik-kurusu-siyah-cekirdeksiz': 'Çekirdeksiz siyah erik kurusu: katkısız kuru erik. Hoşaf, etli yemekler ve kek tariflerinde ya da atıştırmalık olarak kullanın. Hemen sipariş verin!',
 'hurma-medine-mebrum-ozel': 'Medine Mebrum hurması: uzun taneli, yumuşak dokulu hurma. Koruyucusuz ve katkısız, el emeğiyle ayıklanmış. İftar ve kahve yanı için hemen sipariş verin!',
 'cennet-hurmasi': 'Cennet hurması kurusu: balımsı aromalı, yumuşak dokulu kuru trabzon hurması. Koruyucusuz ve katkısız. Ceviz ya da fındıkla kış atıştırmalığı için sipariş verin!',
 'kayisi-sari-ozel': 'Malatya sarı kayısı kurusu: doğal kurutulmuş, katkısız iri kayısı. Kahvaltıda, kuruyemiş tabağında ve tatlı tariflerinde kullanın. Hemen sipariş verin!',
 'biberiye': 'Kurutulmuş biberiye: iğne yapraklı, keskin aromalı baharat. Kuzu ve tavuk etinde, fırın patateste ve zeytinyağı marinasyonunda kullanın. Hemen sipariş verin!',
 'bugday-asurelik-dogme': 'Aşurelik buğday (döğme): kabuğu soyulmuş bütün buğday. Aşure, keşkek, yarma çorbası ve buğday salatası için katkısız döğmeyi hemen sipariş verin!',
 'rezene': 'Rezene tohumu: anason notalı aromatik baharat. Bitki çayı, ekmek ve hamur işleri, salata sosları ve balık yemeklerinde kullanın. Hemen sipariş verin!',
 'tahin-helva-fistikli': 'Fıstıklı tahin helvası: tahin ve Antep fıstığıyla hazırlanan geleneksel helva. Kahvaltıda ya da çay yanında tatlı olarak sunun. Hemen sipariş verin!',
 'corbalik-antep-tarhana': 'Çorbalık Antep tarhanası: yoğurt, döğme ve baharatların fermente edilip kurutulmasıyla yapılır. Kış çorbası için Antep tarhanasını hemen sipariş verin!',
 'sadeyag': 'Sadeyağ: tereyağının eritilip süzülmesiyle elde edilen berrak yağ. Baklava, pilav ve kızartmalarda kullanın. Almacı Pazarı sadeyağını hemen sipariş verin!',
 'karabiber-toz': 'Toz karabiber: tane karabiberin öğütülmüş, katkısız ve koruyucusuz hali. Et yemeklerinde, soslarda ve salatalarda kullanın. Toz karabiberi hemen sipariş verin!',
 'karabiber-tane': 'Tane karabiber: katkısız ve koruyucusuz bütün karabiber. Değirmende taze öğütün ya da turşu ve et haşlamasında bütün kullanın. Hemen sipariş verin!',
 'kendir-tohumu-cig': 'Çiğ kendir tohumu (çetene): hafif fındıksı aromalı tohum. Kahvaltıda, salatada, hamur işlerinde ve atıştırmalıklarda kullanın. Hemen sipariş verin!',
 'keten-tohumu': 'Keten tohumu: küçük, kahverengi bütün tohum. Kahvaltıda yoğurda, ekmek ve hamur işlerine, salatalara ekleyin. Katkısız keten tohumunu hemen sipariş verin!',
 'susam-kabuklu': 'Kabuklu susam: kabuğu soyulmamış bütün susam tohumu. Simit, ekmek, poğaça ve kurabiyelerin üzerinde kullanın. Katkısız kabuklu susamı hemen sipariş verin!',
 'uzerlik': 'Kurutulmuş üzerlik tohumu: geleneksel olarak tütsü ve süs amaçlı kullanılan tohum. Yenmez. Katkısız üzerlik tohumunu Almacı Pazarı’ndan hemen sipariş verin!',
 'uzum-sucuk-cevizli': 'Cevizli üzüm sucuğu: Gaziantep usulü, üzüm pekmezli bulamaca batırılmış ceviz dizisi. Katkısız ve rafine şekersiz. Kahve yanı için hemen sipariş verin!',
 'sucuk-baharati': 'Sucuk baharatı: sucuk harcı için hazırlanmış baharat karışımı. Ev yapımı sucukta, köftede ve kavurmada kullanın. Almacı Pazarı sucuk baharatını hemen sipariş verin!',
 'mercimek-yesil_': '',
}
SEO.pop('mercimek-yesil_')

# İkinci tur (genişletilmiş tarama, 2026-12-10)
add('keciboynuzu-pekmezi', ('desc', 'Magnezyum, potasyum ve kalsiyum deposu olan ürünümüzü mutfaklarınızdan eksik etmemenizi tavsiye ederiz.', ''))
add('antep-fistik-agacalti-ben', ('desc', 'Sağlıklı atıştırmalıklar arasında yer alan bu benzersiz ürünümüz, hem besleyici hem de doyurucu.', ''))
add('muska-antep-fistikli', ('p', 'Gün içinde besleyici bir ara öğün', 'Gün içinde bir ara öğün'))
add('sirke-form-500-cc',
    ('p', 'enginar, zencefil ve kuşburnu gibi fonksiyonel bitkilerin birleşmesiyle', 'enginar, zencefil ve kuşburnu gibi bitkilerin birleşmesiyle'),
    ('p', 'Bu aşama ürünün doğal aroması ve fonksiyonel bileşenlerini korumasını sağlar.', 'Bu aşama ürünün doğal aromasını korumasını sağlar.'),
    ('u', 'Sirke form, hem içecek hem de soslarda kullanılabilen fonksiyonel bir fermente üründür.', 'Sirke form, hem içecek hem de soslarda kullanılabilen fermente bir üründür.'))
add('sirke-vitamin-500-cc',
    ('p', 'elma, alıç ve kuşburnu gibi vitamin açısından zengin meyvelerin doğal fermantasyonu ile', 'elma, alıç ve kuşburnu meyvelerinin doğal fermantasyonu ile'))
add('hindistan-cevizi-tam-yagli',
    ('desc', 'Kimyasal katamadan elde ettiğimiz hindistan cevizimiz , taze öğütülerek taş değirmende elde edilir ve mineral açısından zengin bir besin kaynağıdır.',
             'Kimyasal katmadan elde ettiğimiz hindistan cevizimiz, taze öğütülerek taş değirmende elde edilir.'))
add('limonlu-melisa-1',
    ('u', 'Ferahlatıcı limon aroması ve yatıştırıcı etkisiyle bilinen limonlu melisa, en çok bitki çayı olarak tüketilen doğal bitkilerden biridir.',
          'Ferahlatıcı limon aromasıyla bilinen limonlu melisa, en çok bitki çayı olarak içilen bitkilerden biridir.'))
ALT_YENI['mercimek-yesil'] = 'Yakından görünüm tahta kaşıkta yeşil mercimek, haki ve zeytin yeşili renkli, ince kabuklu yerli mercimek.'

SEO.update({
 'kimyon-tane': 'Tane kimyon: bütün kimyon tohumu. Köfte harcında, bakliyat yemeklerinde ve turşuda kullanın ya da evde taze öğütün. Katkısız tane kimyonu hemen sipariş verin!',
 'sirke-form-500-cc': 'Form sirkesi: elma sirkesi, enginar, zencefil ve kuşburnuyla doğal fermantasyonla yapılan karışım sirke. Salatada ve soslarda kullanın. Hemen sipariş verin!',
 'sirke-vitamin-500-cc': 'Vitamin sirkesi: elma, alıç ve kuşburnunun doğal fermantasyonuyla yapılan karışım sirke. Salatada, soslarda ve turşuda kullanın. 500 cc şişeyi sipariş verin!',
 'sirke-elma-500-cc': 'Elma sirkesi: olgun elmaların doğal fermantasyonuyla yapılan geleneksel sirke. Salatada, turşuda ve soslarda kullanın. 500 cc elma sirkesini hemen sipariş verin!',
 'bulgur-koftelik-esmer-siyah': 'Esmer köftelik bulgur: ince çekilmiş esmer buğday bulguru. Çiğ köfte, kısır ve içli köfte harcında kullanın. Katkısız esmer bulguru hemen sipariş verin!',
 'firik-bulguru': 'Firik bulguru: yeşilken hasat edilip közlenen buğdaydan yapılan isli aromalı bulgur. Firik pilavı ve salatalar için katkısız firik bulgurunu sipariş verin!',
 'mercimek-corbalik-kirmizi': 'Çorbalık kırmızı mercimek: çabuk dağılıp kıvam veren kabuksuz mercimek. Mercimek çorbası ve mercimek köftesi için katkısız kırmızı mercimeği sipariş verin!',
 'mercimek-yesil': 'Yeşil mercimek: haşlayınca diri kalan iri taneli mercimek. Yeşil mercimek yemeği, salata ve pilavlar için katkısız yeşil mercimeği hemen sipariş verin!',
 'nohut-xl': 'İri taneli XL nohut: haşlayınca dolgun kalan kuru nohut. Etli nohut, humus, pilav ve fırında nohut için katkısız XL nohutu Almacı Pazarı’ndan sipariş verin!',
 'dut-pekmezi': 'Dut pekmezi: dut şırasının kaynatılıp koyulaştırılmasıyla yapılan katkısız geleneksel pekmez. Kahvaltıda tahinle ya da tatlılarda kullanın. Hemen sipariş verin!',
 'bademici-cig-yerli-xl-1': 'Çiğ yerli badem içi XL: kavrulmamış, tuzsuz ve katkısız iri badem. Kahvaltıda, tatlılarda, kurabiye ve badem ezmesi tariflerinde kullanın. Hemen sipariş verin!',
 'bugday-cerezi-gavurga': 'Buğday çerezi (gavurga): kavrulmuş buğdaydan yapılan geleneksel Anadolu çerezi. Katkısız gavurgayı ara öğünde ya da kuruyemiş tabağında sunun. Sipariş verin!',
 'kaju-cig': 'Çiğ kaju: kavrulmamış, tuzsuz ve katkısız iri kaju. Kaju sosu, vegan tarifler, salata ve smoothie için kullanın. Çiğ kajuyu Almacı Pazarı’ndan sipariş verin!',
 'erik-kurusu-siyah-cekirdeksiz': 'Çekirdeksiz siyah erik kurusu: katkısız kuru erik. Hoşaf, etli yemekler ve kek tariflerinde ya da atıştırmalık olarak kullanın. Siyah erik kurusunu sipariş verin!',
 'bugday-asurelik-dogme': 'Aşurelik buğday (döğme): kabuğu soyulmuş bütün buğday. Aşure, keşkek, yarma çorbası ve buğday salatası için katkısız döğmeyi Almacı Pazarı’ndan sipariş verin!',
 'rezene': 'Rezene tohumu: anason notalı aromatik baharat. Bitki çayında, ekmek ve hamur işlerinde, salata soslarında ve balık yemeklerinde kullanın. Hemen sipariş verin!',
 'tahin-helva-fistikli': 'Fıstıklı tahin helvası: tahin ve Antep fıstığıyla hazırlanan geleneksel helva. Kahvaltıda ya da çay yanında tatlı olarak sunun. Fıstıklı helvayı sipariş verin!',
 'karabiber-tane': 'Tane karabiber: katkısız ve koruyucusuz bütün karabiber. Değirmende taze öğütün ya da turşu ve et haşlamasında bütün olarak kullanın. Hemen sipariş verin!',
 'kendir-tohumu-cig': 'Çiğ kendir tohumu (çetene): hafif fındıksı aromalı tohum. Kahvaltıda, salatada, hamur işlerinde ve atıştırmalık karışımlarında kullanın. Hemen sipariş verin!',
 'sucuk-baharati': 'Sucuk baharatı: sucuk harcı için hazırlanmış baharat karışımı. Ev yapımı sucukta, köftede ve kavurmada kullanın. Almacı Pazarı sucuk baharatını sipariş verin!',
 'tahin-helvasi-sade': 'Sade tahin helvası: taş değirmen tahini, şeker şerbeti ve çöven otu özüyle yoğrulan lifli helva. Kahvaltıda ya da çay yanında sunun. Hemen sipariş verin!',
 'zerdecal-tane': 'Tane zerdeçal: kurutulmuş bütün zerdeçal kökü. Rendeleyerek ya da öğüterek pilava, çorbaya ve köri karışımlarına renk ve aroma katın. Hemen sipariş verin!',
 'zerdecal-toz': 'Toz zerdeçal: öğütülmüş zerdeçal kökü. Pilav, çorba, tavuk ve köri yemeklerine sarı renk ve hafif aroma katmak için kullanın. Toz zerdeçalı sipariş verin!',
 'antep-fistik-agacalti-ben': 'Ağaçaltı ben fıstık: kabuğu pembeleşen ben döneminde toplanıp güneşte kurutulan Antep fıstığı. Katkısız ve aflatoksin analizli. Hemen sipariş verin!',
})
SEO.update({
 'antep-fistik-agacalti-ben': 'Ağaçaltı ben fıstık: kabuğu pembeleşen ben döneminde toplanıp güneşte kurutulan Antep fıstığı. Katkısız ve aflatoksin analizli. Hemen sipariş verin, deneyin!',
 'erik-kurusu-siyah-cekirdeksiz': 'Çekirdeksiz siyah erik kurusu: katkısız kuru erik. Hoşaf, etli yemekler ve kek tariflerinde ya da atıştırmalık olarak kullanın. Erik kurusunu sipariş verin!',
 'sirke-elma-500-cc': 'Elma sirkesi: olgun elmaların doğal fermantasyonuyla yapılan geleneksel sirke. Salatada, turşuda ve soslarda kullanın. 500 cc elma sirkesini sipariş verin!',
})
add('rezene', ('DESC=', '<p>Online mağazamızda sunduğumuz rezene ürünleri, doğal ve kaliteli rezene bitkisinin tohumları veya yapraklarından elde edilir.</p>'))
