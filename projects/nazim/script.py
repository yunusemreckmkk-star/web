# -*- coding: utf-8 -*-
"""Nâzım Hikmet belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py).

Anlatım ilkesi: her bölüm hayatından bir sahneyi bir şiire bağlar ("Bu şiiri neden böyle yazdı?").
Omurga, Nâzım'ın hayatını kendi anlattığı "Otobiyografi" şiiri (1961).
Şiirlerin telifi 2033'e kadar sürdüğü için her şiirden yalnızca birkaç dize alıntılandı; geri kalanı anlatıldı.
Kaynağı kesinleşmeyen ayrıntılar (kaçışta binilen Romen gemisinin adı, ölümün hangi evde olduğu,
Atatürk'e yazdığı mektubun neden ulaşmadığı) bilerek dışarıda bırakıldı.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ (kanca)
MUSIC("dark")
SIL(0.6)
V("tarabya_air", "in", focus=(0.5, 0.5))
CAP("Tarabya · İstanbul Boğazı")
SFX("waves", gain=0.5)
L("17 Haziran 1951, bir pazar günü. İstanbul Boğazı'nın kıyısında, Tarabya.")
L("Küçük bir sürat motoru kıyıdan ayrılıyor. Dümende yirmi üç yaşında bir genç var: Refik Erduran.")
L("Yanında kırk dokuz yaşında, kalbi hasta bir adam oturuyor.")
V("nh_cell", "in", focus=(0.5, 0.45))
CAP("Ulucanlar Cezaevi Müzesi · Ankara")
L("Bu adam on iki yılı aşkın bir süre hapis yatmış. Hapisten çıkalı daha bir yıl bile olmamış.")
L("Şimdi de askere çağrılmış. Oysa yasaya göre askerlik yükümlülüğü bile yok.")
L("Bu kalple askere gönderilirse, orada öldürüleceğinden korkuyor.")
MUSIC("tension")
V("rumelifeneri", "right")
CAP("Rumeli Feneri · Boğaz'ın Karadeniz'e açıldığı yer")
L("Motor Boğaz'dan çıkıyor ve Karadeniz'e açılıyor. Açık denizde bir Romen gemisine ulaşıyorlar.")
V("blacksea", "left")
CAP("Karadeniz")
L("Adam, Romanya üzerinden Moskova'ya gidiyor. Bir daha memleketine dönemeyecek.")
V("nh1952air", "in", focus=(0.45, 0.35))
CAP("Berlin · 1952")
L("Bir ay sonra, 25 Temmuz 1951'de, Bakanlar Kurulu kararıyla Türkiye Cumhuriyeti vatandaşlığından çıkarılıyor. Cevabı şu oluyor:")
Q("Beni Türklükten, halkımın evladı olmaktan, milletime ölümsüz bağlı bulunmaktan kimse, hiçbir kuvvet çıkaramaz, ayıramaz.",
  "Vatandaşlıktan çıkarıldığında · 1951", voice="narrator_slow", pause=0.8)
V("destan", "in", focus=(0.5, 0.4))
CAP("Kurtuluş Savaşı Destanı Anıtı · Antalya")
L("Oysa bu memleketi onun kadar güzel anlatan pek az şair var:")
Q("Dörtnala gelip Uzak Asya'dan, Akdeniz'e bir kısrak başı gibi uzanan bu memleket, bizim.", "Davet",
  voice="narrator_slow", pause=0.9,
  show="Dörtnala gelip Uzak Asya'dan / Akdeniz'e bir kısrak başı gibi uzanan / bu memleket, bizim.")
V("koy_mezar", "in", focus=(0.5, 0.5))
CAP("Bir Anadolu köyünün mezarlığı · Sivas")
L("İki yıl sonra, Moskova yakınlarındaki bir sanatoryumda bir vasiyet yazıyor:")
Q("Yoldaşlar, nasip olmazsa görmek o günü, ölürsem kurtuluştan önce yani, alıp götürün, Anadolu'da bir köy mezarlığına gömün beni.",
  "Vasiyet · 1953", voice="narrator_slow", pause=0.9,
  show="Yoldaşlar, nasip olmazsa görmek o günü, / ölürsem kurtuluştan önce yani, / alıp götürün / Anadolu'da bir köy mezarlığına gömün beni.")
V("nh_tomb", "in", focus=(0.5, 0.4))
CAP("Mezarı · Novodeviçi Mezarlığı, Moskova")
L("Ama mezarı bugün hâlâ Moskova'da.", pause=0.8)
MUSIC("reveal")
V("nh1956", "in", focus=(0.5, 0.3))
L("Onun adı: Nâzım Hikmet.")
L("Peki memleketini bu kadar seven bir şair, neden hayatının on iki yılını hapiste, son on iki yılını da memleketinden uzakta geçirdi? Ve şiirlerini neden böyle yazdı?", pause=0.6)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Paşa Torunu", "1902 – 1920")
MUSIC("childhood")
V("selanik_carsi", "right")
CAP("Selanik · 1900 dolaylarında bir kartpostal")
L("15 Ocak 1902. Osmanlı'nın büyük liman şehirlerinden biri: Selanik.")
L("Hariciye Nezareti memuru Hikmet Bey'in bir oğlu oluyor. Adını dedesinden alıyor: Nâzım.")
V("nazimpasa", "in", focus=(0.5, 0.4))
CAP("Dedesi Mehmed Nâzım Paşa")
L("Dedesi Mehmed Nâzım Paşa, Osmanlı'nın valilerinden biri. Aynı zamanda şiir yazan, Mevlevi bir paşa.")
V("celile", "in", focus=(0.5, 0.3))
CAP("Annesi Celile Hanım")
L("Annesi Celile Hanım resim yapıyor, piyano çalıyor, Fransızca konuşuyor.")
V("borzecki", "in", focus=(0.5, 0.35))
CAP("Büyük dedesi Mustafa Celaleddin Paşa · doğum adıyla Konstanty Borzęcki")
L("Annesinin dedesi ise Polonya'dan gelip Osmanlı'ya sığınmış bir subay: Mustafa Celaleddin Paşa.")
L("Yıllar sonra Nâzım, hayatını bir şiirde kendisi anlatacak. O şiir şöyle başlıyor:")
V("selanik_gar", "left")
CAP("Selanik garı · 1900 dolayları")
Q("1902'de doğdum, doğduğum şehre dönmedim bir daha.", "Otobiyografi · 1961", voice="narrator_slow", pause=0.9,
  show="1902'de doğdum / doğduğum şehre dönmedim bir daha")
V("heybeli", "in", focus=(0.5, 0.5))
CAP("Heybeliada Bahriye Mektebi")
L("Çocukluğu Halep'te, Diyarbakır'da ve İstanbul'da geçiyor. İlk şiirini on bir yaşında yazıyor.")
L("On üç yaşındayken bir aile toplantısında, denizciler için yazdığı bir kahramanlık şiirini Bahriye Nazırı Cemal Paşa'ya okuyor.")
L("Şiir öyle beğeniliyor ki, Nâzım'ın denizci olmasına karar veriliyor. Eylül 1915'te Heybeliada'daki Bahriye Mektebi'ne giriyor.")
V("nh_bahriye", "in", focus=(0.5, 0.35))
CAP("Bahriye Mektebi öğrencisi Nâzım · 1917 dolayları")
L("Okulda öğretmenlerinden biri, ünlü şair Yahya Kemal.")
V("yahyakemal", "in", focus=(0.53, 0.36))
CAP("Yahya Kemal · Varşova elçisiyken, Servet-i Fünun, 1928")
L("On altı yaşındayken ilk şiiri Yeni Mecmua dergisinde yayımlanıyor. Adı: Hâlâ Servilerde Ağlıyorlar mı?")
V("hamidiye", "right")
CAP("Hamidiye kruvazörü")
L("Aynı yıl okulu yirmi altı kişi içinde sekizinci olarak bitiriyor ve Hamidiye kruvazörüne stajyer güverte subayı olarak atanıyor.")
L("Ama 1919 kışında zatülcenp, yani akciğer zarı iltihabı geçiriyor.")
L("Mayıs 1920'de sağlık kurulu kararını veriyor: Nâzım askerliğe elverişsiz. Donanmadan ayrılmak zorunda kalıyor.")
L("Denizci olamayan genç, artık bir şair olacak.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Anadolu'dan Moskova'ya", "1921 – 1928")
MUSIC("adventure")
V("blacksea2", "right")
CAP("Karadeniz")
L("Ocak 1921. İstanbul işgal altında, Anadolu'da Kurtuluş Savaşı sürüyor.")
L("On dokuz yaşındaki Nâzım, arkadaşı Vâlâ Nureddin'le birlikte ailesinden habersiz Anadolu'ya geçiyor.")
L("Karadeniz kıyısındaki İnebolu'da, Anadolu köylüsünün yoksulluğunu ve çilesini ilk kez yakından görüyor.")
L("Oradan Ankara'ya yedi gün yürüyorlar.")
V("ankara1922", "in", focus=(0.5, 0.5))
CAP("Ankara · Ağustos 1922")
L("Ankara'da Mustafa Kemal Paşa ile tanıştırılıyorlar. Paşa iki gençten, İstanbul'daki gönüllüleri mücadeleye çağıran bir şiir yazmalarını istiyor.")
L("Şiir beğeniliyor ama ikisi cepheye gönderilmiyor. Bolu'ya öğretmen olarak atanıyorlar.")
L("Bolu'da yeni fikirleri yüzünden pek sevilmiyorlar. Sonunda Rusya'daki devrimi kendi gözleriyle görmeye karar veriyorlar.")
V("batum", "right")
CAP("Batum · 1920")
L("30 Eylül 1921'de Batum'a, Temmuz 1922'de de Moskova'ya varıyorlar.")
V("redsquare", "in", focus=(0.5, 0.5))
CAP("Kızıl Meydan · 1920'ler")
L("Nâzım, Moskova'da Doğu Emekçileri Komünist Üniversitesi'nde okuyor. Ama onu asıl sarsan, şehirdeki yeni sanat oluyor.")
V("mayakovsky", "in", focus=(0.5, 0.3))
CAP("Vladimir Mayakovski · 1927")
L("Şair Mayakovski ve arkadaşları, eski şiirin kalıplarını yıkıyor. Şiiri sokaktaki insanın diliyle yazıyorlar.")
L("Nâzım da artık hece ölçüsüyle yazmıyor. Dizeleri bölüyor, kelimeleri basamak basamak alt alta diziyor.")
L("Türkçenin kendi sesine, kendi ritmine dayanan serbest bir şiir doğuyor.")
L("Ocak 1923'te Moskova'da bir tiyatro sahnesinde bu yeni şiirlerinden birini okuyor. Adı da bir bildiri gibi: Yeni Sanat.")
MUSIC("grief")
V("lenin_coffin", "in", focus=(0.5, 0.45))
CAP("Lenin'in cenazesi · Ocak 1924")
L("Ocak 1924'te Lenin ölüyor. Nâzım onu hiç görmemiş, ama tabutunun başında beş dakika nöbet tutuyor.")
MUSIC("arrest")
V("ankara1mayis", "in", focus=(0.5, 0.5))
CAP("Ankara · 1 Mayıs 1922")
L("Aralık 1924'te Türkiye'ye dönüyor. Aydınlık dergisine şiirler yazıyor, sokaklarda gazete satıyor.")
L("Ama polis peşine düşüyor. 12 Ağustos 1925'te, yokluğunda yargılanıyor ve on beş yıl kürek cezasına çarptırılıyor.")
L("Gizlice yeniden yurt dışına çıkıyor ve Moskova'ya dönüyor.")
V("blacksea", "right", focus=(0.5, 0.5))
CAP("Karadeniz")
L("Temmuz 1928'de sahte bir pasaportla Türkiye'ye giriyor. Hopa'da yakalanıyor.")
L("Bu kez aylarca hapis yatıyor. Sonunda 1925'teki cezası kaldırılıyor ve serbest bırakılıyor.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "835 Satır", "1929 – 1937")
MUSIC("rise")
V("goldenhorn1955", "right")
CAP("Haliç · İstanbul")
L("İstanbul'a dönen Nâzım, 1929'da Resimli Ay dergisinde çalışmaya başlıyor. Aynı yıl yeni şiirlerini topladığı kitabı çıkıyor: 835 Satır.")
L("Kitap edebiyat dünyasında büyük bir yankı uyandırıyor. Okurlar böyle bir şiir hiç görmemiş: Kırık dizeler, konuşma dili, makineler ve işçiler.")
V("hasim", "in", focus=(0.5, 0.35))
CAP("Ahmet Haşim")
L("Eski şiirin ustalarından Ahmet Haşim bile bu kitabı övüyor.")
L("Ama Nâzım, Putları Yıkıyoruz adlı bir yazı dizisiyle eski edebiyatın ünlü isimlerine saldırınca ortalık karışıyor.")
L("Kitapları hakkında birbiri ardına davalar açılıyor. Hepsi beraatla bitiyor.")
MUSIC("tension")
V("destan2", "in", focus=(0.5, 0.4))
CAP("Kurtuluş Savaşı Destanı Anıtı · Antalya")
L("Mayıs 1930'da Kerem Gibi adlı şiirini yazıyor. Halk hikâyesinde Kerem, Aslı'ya duyduğu aşkla yanıp kül olur.")
L("Nâzım ise bu yanmayı herkese yapılan bir çağrıya dönüştürüyor:")
Q("Ben yanmasam, sen yanmasan, biz yanmasak, nasıl çıkar karanlıklar aydınlığa?", "Kerem Gibi · 1930",
  voice="narrator_slow", pause=0.9,
  show="Ben yanmasam / sen yanmasan / biz yanmasak, / nasıl / çıkar / karanlıklar / aydınlığa")
MUSIC("love")
V("tarabya", "in", focus=(0.5, 0.5))
CAP("Boğaziçi · İstanbul")
L("Aynı yıl hayatına bir kadın giriyor: Piraye.")
MUSIC("arrest")
SFX("chains", gain=0.5)
V("bursa_ulucami", "in", focus=(0.5, 0.5))
CAP("Bursa Ulu Camii · John Frederick Lewis'in resmi, 1840'lar")
L("Mart 1933'te yeniden tutuklanıyor ve Bursa Cezaevi'ne gönderiliyor.")
L("Savcı, gizli bir örgüte katıldığını ve bildiriler yazdığını ileri sürüyor. İstediği ceza: idam.")
L("Mahkeme onu hapis cezasına çarptırıyor. Ama çıkan bir af sayesinde Nâzım serbest kalıyor.")
MUSIC("love")
L("31 Ocak 1935'te Piraye ile evleniyor. Hayatına üvey oğlu Memet Fuat da giriyor.")
MUSIC("dark")
V("karaburun", "right")
CAP("Karaburun · İzmir")
L("Hapiste bir gece saat ikide, yirmi sekiz kişinin uyuduğu bir koğuşta bir kitapçık okuyor.")
L("Konusu, beş yüz yıl önce yaşamış bir isyancı: Simavne Kadısı oğlu Şeyh Bedreddin.")
L("On beşinci yüzyılın başında Bedreddin'in müritleri, Karaburun'dan Rumeli'ye kadar ayaklanmış. Malın mülkün ortak olduğu bir düzen istedikleri anlatılır. Sonunda isyan kanla bastırılmış.")
L("Nâzım o gece okuduklarından bir destan çıkarıyor:")
Q("yârin yanağından gayrı her şeyde, her yerde, hep beraber!", "Şeyh Bedreddin Destanı · 1936",
  voice="narrator_slow", pause=0.9, show="yârin yanağından gayrı her şeyde / her yerde / hep beraber!")
L("Bu kitap, Nâzım'ın Türkiye'de sağlığında yayımlanan son kitabı oluyor.")

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "Yirmi Sekiz Yıl", "1938")
MUSIC("arrest")
V("ankara1935", "in", focus=(0.5, 0.5))
CAP("Ankara · 1935")
L("17 Ocak 1938 gecesi gözaltına alınıyor ve Ankara'ya götürülüyor.")
L("Suçlama: Ordu içinde komünizm propagandası yapmak, askerleri komutanlarına karşı kışkırtmak.")
L("Harp Okulu'nun askerî mahkemesinde yargılanıyor. Birlikte yargılanan öğrencilerin onun şiirlerini okuduğu ileri sürülüyor.")
L("29 Mart 1938'de karar açıklanıyor: on beş yıl ağır hapis. Öğrenciler de on aydan yedi buçuk yıla kadar cezalar alıyor.")
V("yavuz", "right")
CAP("Yavuz zırhlısı · İstanbul, 1947")
L("Ağustosta bir dava daha açılıyor. Bu kez Donanma Komutanlığı'nın askerî mahkemesinde. Bu davadaki suçlama, donanmayı isyana teşvik.")
V("ataturk1935", "in", focus=(0.5, 0.4))
CAP("Atatürk · Ankara, Mayıs 1935")
SFX("pen", gain=0.5)
L("Nâzım o günlerde Atatürk'e bir mektup yazıyor:")
Q("Başvurabileceğim en inkılapçı baş sensin. Kemalizm'den ve senden adalet istiyorum. Türk inkılabına ve senin başına and içerim ki suçsuzum.",
  "Atatürk'e yazdığı mektup · 1938", voice="narrator_slow", pause=0.9)
L("Ama mektuba hiçbir cevap gelmiyor. Atatürk o günlerde çok hasta; üç ay sonra hayatını kaybediyor.")
L("Mektup, yetmiş üç yıl sonra, 2011'de Çankaya Köşkü'nün arşivinde bulunuyor.")
MUSIC("dark")
V("nh_cell", "in", focus=(0.5, 0.5))
CAP("Ulucanlar Cezaevi Müzesi'nde Nâzım Hikmet'e ayrılan koğuş")
L("Donanma davasında ne bir tanık var, ne de bir delil. Ama yine mahkûm ediliyor.")
COUNTER("28 YIL 4 AY")
L("İki davanın sonunda toplam ceza: yirmi sekiz yıl, dört ay.", pause=0.8)
L("Otobiyografi'de, otuz altı yaşında dört metrekarelik bir betonu yarım yılda geçtiğini yazacak.")

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Saat 21-22", "1938 – 1949")
MUSIC("hope")
V("bursa_ulucami", "left", focus=(0.5, 0.5))
CAP("Bursa · John Frederick Lewis'in resmi, 1840'lar")
L("Ağustos 1938'in sonunda İstanbul'daki tevkifhaneye, 1940 şubatında da Çankırı Cezaevi'ne gönderiliyor. Orada romancı Kemal Tahir'le dost oluyor.")
L("Sağlığı bozulunca, aynı yılın aralık ayında Bursa Cezaevi'ne naklediliyor. Önünde uzun yıllar var.")
V("loom", "in", focus=(0.5, 0.5))
CAP("El dokuma tezgâhı · Taraklı, Sakarya")
L("Bursa'da tezgâh başında kumaş dokuyor, tahta oyuyor.")
L("Genç mahkûmlarla ilgileniyor. İçlerinden birine köylü ressam diyor: İbrahim Balaban. Ona resim öğretiyor.")
L("Bir başkası, Orhan Kemal. Nâzım onu da bir öykücü olarak yetiştirmek istiyor.")
MUSIC("rise")
V("haydarpasa", "in", focus=(0.5, 0.5))
CAP("Haydarpaşa Garı · İstanbul")
SFX("train", gain=0.5)
L("Bursa'da en büyük eserini yazmaya başlıyor: Memleketimden İnsan Manzaraları.")
L("Binlerce dizelik bir destan. Haydarpaşa Garı'ndan kalkan bir trenle yola çıkıyor ve memleketin insanlarını tek tek anlatıyor:")
Q("Haydarpaşa garında, 1941 baharında, saat on beş.", "Memleketimden İnsan Manzaraları",
  voice="narrator_slow", pause=0.9, show="Haydarpaşa garında / 1941 baharında / saat on beş.")
L("Bu insanların bazılarını, hapishanede yanı başında yatan mahkûmlardan tanıyor. Onların hikâyelerini dinliyor ve şiire döküyor.")
MUSIC("love")
V("loom2", "in", focus=(0.5, 0.5))
CAP("El dokuma tezgâhı")
SFX("clock", gain=0.4)
L("Gündüzleri bu destanla uğraşıyor. Ama her akşam saat dokuzla on arası yalnızca Piraye'ye ayrılıyor.")
L("Bu saatlerde, 1945 sonbaharında ona otuz bir şiir yazıyor: Saat 21-22 Şiirleri.")
Q("Ne güzel şey hatırlamak seni: ölüm ve zafer haberleri içinden.", "Saat 21-22 Şiirleri · 1945",
  voice="narrator_slow", pause=0.9, show="Ne güzel şey hatırlamak seni: / ölüm ve zafer haberleri içinden")
L("Bunları hapiste, kırk yaşını geçmişken yazıyor.")
MUSIC("hope")
V("nh_cell", "out", focus=(0.5, 0.5))
CAP("Ulucanlar Cezaevi Müzesi · Ankara")
L("Ve hapiste dokuz yılı geride bırakmışken, belki de en çok sevilen şiirlerinden birini yazıyor: Yaşamaya Dair.")
Q("Diyelim ki hapisteyiz, yaşımız da elliye yakın, daha da on sekiz sene olsun açılmasına demir kapının. Yine de dışarıyla birlikte yaşayacağız.",
  "Yaşamaya Dair", voice="narrator_slow", pause=0.9,
  show="Diyelim ki hapisteyiz, / yaşımız da elliye yakın, / daha da on sekiz sene olsun açılmasına demir kapının. / Yine de dışarıyla birlikte yaşayacağız")
L("Bu bir varsayım değil. Cezasının bitmesine gerçekten de on sekiz yıldan fazla var.")

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Açlık Grevi", "1949 – 1951")
MUSIC("hope")
V("yalman", "in", focus=(0.5, 0.35))
CAP("Ahmet Emin Yalman · Resimli Gazete'de bir çizim, 1923")
L("Ağustos 1949. Vatan gazetesinin sahibi Ahmet Emin Yalman, Bursa'ya gidip Nâzım'la görüşüyor.")
L("19 Ağustos'ta bir başyazı yayımlıyor ve bir kampanya başlatıyor. Gazetenin avukatı Mehmet Ali Sebük de davayı baştan sona inceliyor.")
L("Kamuoyunda bir görüş ağırlık kazanıyor: Nâzım Hikmet, bir adli hata yüzünden hapiste.")
L("Aydınlar Cumhurbaşkanı İsmet İnönü'ye dilekçeler gönderiyor. Paris'te bir komite kuruluyor; Picasso, Sartre, Camus ve Aragon destek veriyor.")
MUSIC("tension")
V("loom", "out", focus=(0.5, 0.5))
CAP("El dokuma tezgâhı · Taraklı, Sakarya")
L("Ama meclis, af yasasını çıkarmadan tatile giriyor. 8 Nisan 1950'de Nâzım açlık grevine başlıyor.")
V("celile1950", "in", focus=(0.5, 0.4))
CAP("Celile Hanım · Milliyet gazetesi, 10 Mayıs 1950")
L("9 Mayıs'ta, oğlu için annesi Celile Hanım da açlık grevine başlıyor. Ertesi gün Milliyet gazetesi onu elinde bir pankartla gösteriyor.")
V("orhanveli", "in", focus=(0.5, 0.3))
CAP("Orhan Veli Kanık")
L("10 Mayıs'ta şairler Orhan Veli, Melih Cevdet ve Oktay Rifat da açlık grevine katılıyor.")
L("14 Mayıs seçimlerinde iktidar değişiyor. Avukatlarının ve dostlarının ricasıyla Nâzım, 19 Mayıs'ta greve ara veriyor.")
MUSIC("triumph")
V("tarabya", "out", focus=(0.5, 0.5))
CAP("Boğaziçi · İstanbul")
L("Sonunda yeni meclis genel af yasasını çıkarıyor. 15 Temmuz 1950'de, on iki yılı aşkın bir süre sonra, Nâzım Hikmet özgür.")
V("robeson", "in", focus=(0.5, 0.3))
CAP("Paul Robeson · 1942")
L("Kasım 1950'de Dünya Barış Konseyi ona Uluslararası Barış Ödülü'nü veriyor. Picasso, Neruda ve Paul Robeson'la birlikte.")
V("neruda", "in", focus=(0.5, 0.35))
CAP("Pablo Neruda")
L("Kendisi törene gidemiyor. Ödülü onun adına Şilili şair Pablo Neruda alıyor.")
L("Otobiyografi'de bu iki olayı yan yana koyacak:")
Q("otuzumda asılmamı istediler, kırk sekizimde Barış madalyasının bana verilmesini, verdiler de.", "Otobiyografi · 1961",
  voice="narrator_slow", pause=0.9,
  show="otuzumda asılmamı istediler / kırk sekizimde Barış madalyasının bana verilmesini / verdiler de")
MUSIC("dark")
V("tarabya_melling", "out", focus=(0.5, 0.5))
CAP("Tarabya · Antoine Ignace Melling'in gravürü")
L("Hapisten çıktıktan sonra Piraye'den ayrılıyor. Mart 1951'de, Münevver Hanım'dan oğlu Mehmet doğuyor.")
L("Ve o askerlik çağrısı geliyor.")
V("rumelifeneri", "left")
CAP("Rumeli Feneri · İstanbul")
L("Gerisini biliyoruz: 17 Haziran, Tarabya, küçük bir sürat motoru ve Karadeniz. Motoru, Barış Ödülü'nün parasının bir kısmıyla almış.")
L("Otobiyografi'de bu yolculuğu, genç bir arkadaşla denizde ölümün üstüne yürümek diye anlatacak.")

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Ceviz Ağacı", "1951 – 1963")
MUSIC("exile")
V("nh1952air2", "in", focus=(0.5, 0.35))
CAP("Nâzım Hikmet · Berlin, Mayıs 1952")
L("Moskova'da ona büyük bir daire veriliyor, kitapları Rusça basılıyor.")
L("Türk vatandaşlığını kaybedince Polonya vatandaşı oluyor. Burası, büyük dedesinin memleketi. Soyadı artık Borzęcki.")
L("Türk hükûmetinin engelleri yüzünden Münevver Hanım'dan ve oğlu Mehmet'ten ayrı kalıyor.")
V("nh1952kong", "in", focus=(0.5, 0.4))
CAP("Doğu Berlin'de bir yazarlar kongresi · Mayıs 1952")
L("Dünya Barış Konseyi adına ülke ülke dolaşıyor: Doğu Almanya'dan Çin'e, Fransa'dan Küba'ya.")
MUSIC("grief")
SFX("heartbeat", gain=0.6)
L("Çin yolculuğunda, 1952'de kalp krizi geçiriyor. Dört ay hastanede kalıyor. Otobiyografi'de çatlak bir yürekle sırtüstü ölümü beklediğini yazacak.")
V("cinar", "in", focus=(0.5, 0.4))
CAP("Yazır Camii'nin asırlık çınarı · Acıpayam, Denizli")
L("Vasiyet'i bu hastalıktan sonra yazıyor. Şiirin sonunda tek bir isteği daha var: Başında bir çınar olursa, mezar taşı bile istemiyor.")
L("Şubat 1956'da annesi Celile Hanım, Ankara'da hayatını kaybediyor.")
MUSIC("dark")
V("hiroshima", "in", focus=(0.5, 0.5))
CAP("Hiroşima · Ağustos 1945")
SFX("knock", gain=0.6)
L("Hiroşima'ya atom bombası atılalı on yıldan fazla olmuş. Nâzım, 1956'da kapı kapı dolaşan ölü bir kız çocuğunun ağzından bir şiir yazıyor:")
Q("Hiroşima'da öleli oluyor bir on yıl kadar. Yedi yaşında bir kızım, büyümez ölü çocuklar.", "Kız Çocuğu · 1956",
  voice="narrator_slow", pause=0.9,
  show="Hiroşima'da öleli / oluyor bir on yıl kadar. / Yedi yaşında bir kızım, / büyümez ölü çocuklar.")
V("seeger", "in", focus=(0.5, 0.3))
CAP("Pete Seeger · I Come and Stand at Every Door")
L("Şiir başka dillere de çevriliyor. Amerikalı şarkıcı Pete Seeger onu eski bir halk ezgisiyle şarkı yapıyor.")
V("baez", "in", focus=(0.5, 0.3))
CAP("Joan Baez · 1966")
L("The Byrds grubu 1966'da bu şarkıyı kaydediyor. Joan Baez onu Türkçe söylüyor. Türkiye'de ise Zülfü Livaneli'nin bestesiyle tanınıyor.")
MUSIC("yayla")
V("gulhane", "in", focus=(0.5, 0.5))
CAP("Gülhane Parkı · İstanbul")
L("Ertesi yıl, sürgünde, İstanbul'un ortasındaki bir parkta kendini bir ağaç olarak hayal ediyor:")
Q("Başım köpük köpük bulut, içim dışım deniz, ben bir ceviz ağacıyım Gülhane Parkı'nda.", "Ceviz Ağacı · 1957",
  voice="narrator_slow", pause=0.9,
  show="Başım köpük köpük bulut, içim dışım deniz, / ben bir ceviz ağacıyım Gülhane Parkı'nda")
V("walnut", "in", focus=(0.5, 0.5))
CAP("Ceviz ağacı")
L("Ağaç olup memleketine dönüyor. Yapraklarıyla İstanbul'a dokunuyor. Ve şiirin sonunda acı bir şaka yapıyor:")
Q("Ne sen bunun farkındasın, ne polis farkında.", "Ceviz Ağacı · 1957", voice="narrator_slow", pause=0.9)
MUSIC("love")
V("nh_esya", "in", focus=(0.5, 0.5))
CAP("Nâzım ile Vera'nın eşyaları · bir sergiden")
L("Sürgünde yeniden âşık oluyor: Vera Tulyakova. 18 Kasım 1960'ta evleniyorlar.")
MUSIC("grief")
V("berlin1961", "in", focus=(0.5, 0.45))
CAP("Doğu Berlin · Temmuz 1961")
L("11 Eylül 1961'de, Doğu Berlin'de, bütün hayatını tek bir şiirde anlatıyor: Otobiyografi.")
L("Şiirin belki de en acı dizesi şu:")
Q("yazılarım otuz kırk dilde basılır, Türkiye'mde Türkçemle yasak.", "Otobiyografi · 1961",
  voice="narrator_slow", pause=0.9, show="yazılarım otuz kırk dilde basılır / Türkiye'mde Türkçemle yasak")
V("nh1956b", "in", focus=(0.5, 0.3))
CAP("Nâzım Hikmet · Doğu Berlin, 1956")
L("Ertesi yıl, kendi anlattığına göre, bir Ankara gazetesi onun hakkında üç sütunluk bir başlık atıyor. Nâzım o başlığı bir şiirin ilk dizesi yapıyor:")
Q("Nâzım Hikmet vatan hainliğine devam ediyor hâlâ.", "Vatan Haini · 1962", voice="narrator_slow", pause=0.7)
L("Ve cevap veriyor:")
Q("Evet, vatan hainiyim, siz vatanperverseniz, siz yurtseverseniz, ben yurt hainiyim, ben vatan hainiyim.", "Vatan Haini · 1962",
  voice="narrator_slow", pause=0.8,
  show="Evet, vatan hainiyim, siz vatanperverseniz, / siz yurtseverseniz, ben yurt hainiyim, / ben vatan hainiyim.")
L("Şiirin devamında açıklıyor: Vatan sizin çiftlikleriniz, kasalarınız, polis copunuzsa; vatan halkın açlıktan ölmesiyse, evet, o zaman ben vatan hainiyim.")
MUSIC("death")
V("nh1956", "in", focus=(0.5, 0.3), zoom=1.25)
L("3 Haziran 1963, sabah saat altı buçuk.")
L("Nâzım, sabah gazetesini almak için kapıya yürüyor. Gazeteye uzandığı anda kalp krizi geçiriyor.")
L("Altmış bir yaşında.", pause=0.8)
V("nh_tomb", "in", focus=(0.5, 0.4))
CAP("Mezarı · Novodeviçi Mezarlığı, Moskova")
L("Moskova'daki Novodeviçi Mezarlığı'na gömülüyor. Siyah granit mezar taşında, rüzgâra karşı yürüyen bir adam var.")

# ---------------------------------------------------------------- SONSÖZ
MUSIC("hope")
V("nh_stamp", "in", focus=(0.5, 0.4))
CAP("Sovyetler Birliği pulu · 1982")
L("Ölümünden sonra şiirleri dünyanın dört bir yanında okunmaya devam ediyor.")
L("Türkiye'de ise kitapları ancak 1960'ların ortasından sonra yeniden basılabiliyor.")
L("Memleketimden İnsan Manzaraları, 1966 ile 1967 arasında beş cilt hâlinde, üvey oğlu Memet Fuat'ın hazırlığıyla yayımlanıyor.")
V("destan", "right", focus=(0.5, 0.45))
CAP("Kurtuluş Savaşı Destanı Anıtı · Antalya")
L("Antalya'da bir anıt, onun Kurtuluş Savaşı Destanı'nın adını taşıyor.")
L("Doğumunun yüzüncü yılı olan 2002, UNESCO tarafından Nâzım Hikmet Yılı ilan ediliyor.")
V("nh_statue", "in", focus=(0.5, 0.35))
CAP("Nâzım Hikmet heykeli · Şişli, İstanbul")
L("5 Ocak 2009'da Bakanlar Kurulu, onu vatandaşlıktan çıkaran kararı kaldırıyor.")
L("Nâzım Hikmet, elli sekiz yıl sonra yeniden Türkiye Cumhuriyeti vatandaşı.")
V("nh_kadikoy", "in", focus=(0.5, 0.35))
CAP("Nâzım Hikmet heykeli · Kadıköy, İstanbul")
L("Ama mezarı hâlâ Moskova'da. Vasiyetindeki köy mezarlığı ve çınar, bir şiirde kalıyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("walnut_old", "in", focus=(0.5, 0.5))
L("Hayatının on iki yılı hapiste, on iki yılı sürgünde geçti. Doğduğu şehre de, memleketine de dönemedi.")
L("Ama aynı Otobiyografi'de şöyle diyordu:")
V("nh1956", "out", focus=(0.5, 0.3))
Q("bugün Berlin'de kederden gebermekte olsam da, insanca yaşadım diyebilirim.", "Otobiyografi · 1961",
  voice="narrator_slow", pause=0.9, show="bugün Berlin'de kederden gebermekte olsam da / insanca yaşadım diyebilirim")
L("Kendisi dönemedi. Ama şiirleri, onun yerine memleketine döndü.", pause=1.6)
END()
L("Siz Nâzım Hikmet'in hangi şiirini seviyorsunuz? Yorumlarda bize yazın. Yeni belgeseller için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "NÂZIM HİKMET", "subtitle": "Memleketine Dönemeyen Şair", "years": "1902 – 1963", "image": "nh1956"}
END = {"name": "NÂZIM HİKMET", "years": "1902 – 1963"}
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
NARRATOR_RATE = "+6%"
CROP = {"loom2": (0.0, 0.0, 0.0, 0.14),  # tarih damgası
        "yahyakemal": (0.0, 0.0, 0.0, 0.16)}  # alttaki el yazısı ithaf
COUNTER_SUB = "hapis cezası"

# William yabancı isimleri kendi dillerinde okur. Buraya yalnızca okunuş düzeltmeleri girer;
# ekrandaki ve altyazıdaki yazım değişmez.
# Foreign names keep the plain capital I in uppercase captions/titles (PABLO, not PABLO; ROBESON, not ROBESON).
LATIN_CAPS = ["Konstanty", "Borzęcki", "Vladimir", "Pablo", "Neruda", "Picasso", "Sartre", "Camus", "Aragon",
              "Paul", "Robeson", "Pete", "Seeger", "Joan", "Baez", "Byrds", "John", "Frederick", "Lewis",
              "Tulyakova", "Come", "Stand", "Every", "Door", "The"]
PRONOUNCE = {"Nâzım": "Nazım", "Vâlâ": "Vala", "1902'de": "Bin dokuz yüz ikide", "Borzęcki": "Bojentski", "Saat 21-22": "Saat yirmi bir, yirmi iki"}

THUMB = {"image": "nh1956", "crop": (0.0, 0.18, 1.0), "max_w": 660, "line1": "NÂZIM HİKMET",
         "line2": ["MEMLEKETİNE", "DÖNEMEDİ"], "tagline": "Şiirlerini neden böyle yazdı?"}

YOUTUBE = {
    "title": "Nâzım Hikmet: Memleketine Dönemeyen Şair | Şiirlerini Neden Böyle Yazdı? (Belgesel)",
    "intro": [
        "17 Haziran 1951'de kırk dokuz yaşında, kalbi hasta bir şair İstanbul'da Tarabya'dan küçük bir sürat motoruyla "
        "Karadeniz'e açıldı. On iki yılı aşkın hapisten çıkalı bir yıl olmamıştı; yasal yükümlülüğü yokken askere "
        "çağrılmıştı. Bir ay sonra Türkiye Cumhuriyeti vatandaşlığından çıkarıldı. Bir daha memleketine dönemedi; "
        "Anadolu'da bir köy mezarlığına gömülmeyi vasiyet etti ama mezarı bugün hâlâ Moskova'da.",
        "Selanik'te doğan paşa torunundan Heybeliada'daki Bahriye Mektebi'ne, Moskova'da doğan serbest şiirden "
        "835 Satır'a, Şeyh Bedreddin Destanı'ndan 28 yıl 4 aylık hapis cezasına, Bursa Cezaevi'nde yazılan "
        "Memleketimden İnsan Manzaraları'ndan annesinin de katıldığı açlık grevine, Kız Çocuğu'ndan Ceviz Ağacı'na "
        "uzanan bir hayat. Her bölümde aynı soru: Nâzım Hikmet bu şiiri neden böyle yazdı?",
    ],
    "opening": "Giriş: 17 Haziran 1951, Tarabya",
    "epilogue": ("nh_stamp", "Sonsöz: Yasaklar, UNESCO ve vatandaşlık (1963 – 2009)"),
    "closing": "Kapanış: İnsanca yaşadım",
    "closing_cue": "finale",
    "question": "Siz Nâzım Hikmet'in hangi şiirini seviyorsunuz? Yorumlarda yazın.",
    "hashtags": "#NazımHikmet #Şiir #TürkŞiiri #MemleketimdenİnsanManzaraları #Belgesel #Edebiyat",
    "tags": ["Nazım Hikmet", "Nâzım Hikmet", "Nazım Hikmet hayatı", "Nazım Hikmet belgesel", "Nazım Hikmet şiirleri",
             "Otobiyografi", "Vasiyet", "Davet", "Kerem Gibi", "835 Satır", "Şeyh Bedreddin Destanı",
             "Memleketimden İnsan Manzaraları", "Saat 21-22 Şiirleri", "Yaşamaya Dair", "Kız Çocuğu",
             "Ceviz Ağacı", "Vatan Haini", "Piraye", "Türk şiiri", "edebiyat belgeseli", "biyografi", "yazarım kimdir"],
    "file": "nazim",
}

SHORTS = [
    {"id": "kacis", "lines": (0, 7), "hook": "49 yaşında *Karadeniz'e* açıldı",
     "title": "49 yaşında, hasta kalbiyle Karadeniz'e açıldı ve bir daha dönemedi | Nâzım Hikmet",
     "desc": "17 Haziran 1951'de Nâzım Hikmet, Tarabya'dan küçük bir sürat motoruyla Karadeniz'e açıldı. Dümende 23 yaşındaki Refik Erduran vardı. On iki yılı aşkın hapisten çıkalı bir yıl olmamıştı; yasal yükümlülüğü yokken askere çağrılmıştı. Romanya üzerinden Moskova'ya gitti ve bir daha memleketine dönemedi.",
     "tags": ["#NazımHikmet", "#şiir", "#edebiyat"]},
    {"id": "mektup", "lines": (75, 81), "hook": "Atatürk'e yazdı: *Suçsuzum*",
     "title": "Nâzım Hikmet'in Atatürk'e yazdığı mektup 73 yıl sonra bulundu | 28 yıl 4 ay hapis",
     "desc": "1938'de iki askerî mahkemede yargılanan Nâzım Hikmet, Ağustos 1938'de Atatürk'e bir mektup yazdı: Kemalizm'den ve senden adalet istiyorum. Mektuba cevap gelmedi; 2011'de Çankaya Köşkü arşivinde bulundu. Donanma davasında ne tanık vardı ne delil. Toplam ceza: 28 yıl 4 ay.",
     "tags": ["#NazımHikmet", "#tarih", "#edebiyat"]},
    {"id": "anne", "lines": (103, 107), "hook": "Annesi de *açlık grevine* girdi",
     "title": "Oğlu hapisteydi, annesi de açlık grevine girdi | Nâzım Hikmet, 1950",
     "desc": "8 Nisan 1950'de Bursa Cezaevi'ndeki Nâzım Hikmet açlık grevine başladı. 9 Mayıs'ta annesi Celile Hanım da greve girdi; ertesi gün Milliyet onu elinde bir pankartla gösterdi. Orhan Veli, Melih Cevdet ve Oktay Rifat da katıldı. 15 Temmuz 1950'de genel af yasasıyla Nâzım özgür kaldı.",
     "tags": ["#NazımHikmet", "#OrhanVeli", "#edebiyat"]},
    {"id": "kizcocugu", "lines": (123, 126), "hook": "Bu şiiri *dünya* söyledi",
     "title": "Kız Çocuğu: Nâzım Hikmet'in Hiroşima şiiri dünyayı dolaştı | The Byrds, Joan Baez",
     "desc": "Nâzım Hikmet 1956'da Hiroşima'da ölen yedi yaşında bir kız çocuğunun ağzından bir şiir yazdı. İngilizce çevirisini Pete Seeger şarkıya dönüştürdü: I Come and Stand at Every Door. The Byrds 1966'da kaydetti, Joan Baez Türkçe söyledi; Türkiye'de Zülfü Livaneli'nin bestesiyle tanınıyor.",
     "tags": ["#NazımHikmet", "#KızÇocuğu", "#şiir"]},
]

NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"  # ana anlatıcı
PRONOUNCE_WITH_MULTILINGUAL = True
