# -*- coding: utf-8 -*-
"""Oğuz Atay belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py).

Anlatım ilkesi: her bölüm hayatından bir sahneyi bir kitaba bağlar ("Bu kitabı neden böyle yazdı?").
Alıntılar yalnızca doğrulanmış metinlerden; söyleşi ve eleştiri sözleri dolaylı anlatımla verilir.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ (kanca)
MUSIC("dark")
SIL(0.6)
V("istanbul1979", "in", focus=(0.5, 0.5))
CAP("İstanbul, 1979")
L("13 Aralık 1977. İstanbul, Mecidiyeköy.")
L("Bir arkadaşının evinde, kırk üç yaşında bir adam hayatını kaybediyor. Beyninde bir tümör var.")
V("yildiz05", "in", focus=(0.6, 0.35))
L("Adam bir inşaat mühendisi. İstanbul'da bir mühendislik okulunda ders veriyor. Topografya üzerine bir ders kitabı bile yazmış.")
V("typewriter", "in", focus=(0.5, 0.5))
L("Ama aynı zamanda bir romancı. Ve ülkesinde onu tanıyan pek az kişi var.")
V("geodesy_books", "in", focus=(0.5, 0.5))
L("İlk romanı bir ödül kazanmış, ama basıldıktan sonra bir iki yıl içinde unutulmuş. Sağlığında kitaplarının hiçbiri ikinci baskı yapmamış.")
V("atay_bust", "in", focus=(0.5, 0.3))
L("Romanlarından birinde, kahramanına şu cümleyi söyletmişti:")
Q("Çünkü ben kitap değilim, çünkü ben öldükten sonra kimse beni okuyamaz, yaşarken anlaşılmaya mecburum.",
  "Tehlikeli Oyunlar · 1973", voice="narrator_slow", pause=0.8)
L("Onu da yaşarken anlayan pek olmadı.")
MUSIC("reveal")
V("istiklal_old", "up")
CAP("İstiklal Caddesi · 1970'ler")
L("Ama ölümünden altı yıl sonra, o unutulmuş roman yeniden basılıyor. Ve bu kez elden ele dolaşmaya başlıyor.")
L("Bugün yüzü aşkın baskı yapmış durumda. Türk edebiyatının en çok okunan romanlarından biri.")
V("atay_grave", "in", focus=(0.32, 0.45))
L("Romanın adı: Tutunamayanlar. Yazarın adı: Oğuz Atay.")
L("Peki Atay bu romanı neden böyle yazdı? Ve neden kimse onu zamanında anlamadı?", pause=0.6)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "İnebolu", "1934 – 1951")
MUSIC("childhood")
V("inebolu2", "right")
CAP("İnebolu · Kastamonu")
SFX("waves", gain=0.3)
L("12 Ekim 1934. Karadeniz kıyısında küçük bir liman kasabası: İnebolu.")
L("Oğuz, Cemil ve Muazzez Atay'ın oğlu olarak dünyaya geliyor.")
V("inebolu_branch", "in", focus=(0.5, 0.45))
CAP("Osmanlı Bankası İnebolu Şubesi · 1930")
L("Babası Cemil Bey bir ağır ceza yargıcı. Annesi Muazzez Hanım ise ilkokul öğretmeni.")
V("ulus_night", "in", focus=(0.5, 0.5))
CAP("Ulus Meydanı · Ankara, 1940'lar")
L("Cemil Atay, Cumhuriyet Halk Partisi'nden milletvekili seçiliyor. Önce Sinop, sonra Kastamonu milletvekili olarak Meclis'e giriyor.")
L("Oğuz'un çocukluğu ve gençliği, genç Cumhuriyet'in başkentinde, Ankara'da geçiyor.")
V("station1940", "in", focus=(0.5, 0.55))
CAP("Ankara Garı · 1940'lar")
L("1951'de Ankara Maarif Koleji'ni bitiriyor.")
V("boulevard1937", "in", focus=(0.5, 0.5))
CAP("Cumhuriyet Bulvarı · Ankara, 1937")
L("O yılların Türkiye'sinde, böyle bir ailenin oğlundan beklenen belli: iyi bir okul, sağlam bir meslek, düzenli bir hayat.")
L("Kısacası, hayata tutunmak.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Mühendis", "1951 – 1967")
MUSIC("hope")
V("taskisla", "in", focus=(0.5, 0.5))
CAP("Taşkışla · İstanbul Teknik Üniversitesi")
L("1951'de İstanbul'a geliyor ve İstanbul Teknik Üniversitesi'nin İnşaat Fakültesi'ne giriyor.")
L("1957'de inşaat mühendisi olarak mezun oluyor. Ardından askere gidiyor.")
V("kadikoy_pier", "in", focus=(0.55, 0.45))
CAP("Kadıköy'ün eski vapur iskelesi · bugün")
L("Askerlikten sonra Kadıköy vapur iskelesinin yapımında kontrol elemanı olarak çalışıyor.")
V("yildiz06", "in", focus=(0.5, 0.45))
CAP("Yıldız Teknik Üniversitesi · bugün")
L("1960'ta, bugünkü Yıldız Teknik Üniversitesi'nde öğretim üyesi olarak çalışmaya başlıyor.")
L("Ertesi yıl Fikriye Gürbüz ile evleniyor. Bir kızları oluyor: Özge.")
V("monti3", "in", focus=(0.5, 0.5))
CAP("İstanbul, 1962 · Paolo Monti")
L("Dışarıdan bakınca her şey yolunda. Saygın bir meslek, bir aile, düzenli bir hayat.")
L("Hayata tutunmuş bir adam.")
MUSIC("grief")
V("monti1", "in", focus=(0.5, 0.5))
CAP("İstanbul, 1962 · Paolo Monti")
L("Ama altmışlı yıllar, art arda gelen kayıplarla geçiyor.")
L("1964 yılında annesini kaybediyor.")
L("1967'de evliliği sona eriyor.")
V("inan_library", "in", focus=(0.5, 0.5))
CAP("Mustafa İnan Kütüphanesi · İTÜ")
L("Aynı yıl, üniversitedeki hocası, ünlü bilim insanı Mustafa İnan, Almanya'da hayatını kaybediyor.")
V("monti2", "in", focus=(0.5, 0.5))
CAP("İstanbul, 1962 · Paolo Monti")
L("Oğuz Atay otuz üç yaşında. Ve altmışların sonunda, bir roman yazmaya başlıyor.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Tutunamayanlar", "1968 – 1972")
MUSIC("love")
V("atay_house", "up")
CAP("Oğuz Atay'ın evi · Beyoğlu")
L("Atay artık Beyoğlu'nda, Hayriye Caddesi'ndeki bir binanın ikinci katında yaşıyor.")
L("Hayatında yeni biri var: ressam Sevin Seydi.")
V("cukurcuma", "in", focus=(0.5, 0.55))
CAP("Çukurcuma · Beyoğlu")
L("Ve bu evde, yaklaşık yedi yüz sayfalık bir roman yazıyor.")
V("typewriter", "in", focus=(0.5, 0.45), zoom=1.3)
SFX("typewriter", gain=0.35)
L("Romanın kahramanı Turgut Özben, evli ve iki çocuklu bir mühendis. Düzenli bir hayatı var.")
L("Bir gün gazetede, eski arkadaşı Selim Işık'ın intihar ettiğini okuyor.")
V("galata_bridge", "in", focus=(0.5, 0.5))
CAP("Galata Köprüsü · eski bir fotoğraf")
L("Turgut, Selim'den geriye kalan kâğıtların peşine düşüyor. Şiirler, mektuplar ve notlar.")
L("Ve Selim'i anladıkça, kendi düzenli hayatından kopmaya başlıyor.")
V("prison_library", "in", focus=(0.8, 0.62), zoom=1.5)
L("Selim'in kâğıtları arasında sahte bir ansiklopedi maddesi bile var. Tutunamayanları, sanki ayrı bir türmüş gibi anlatıyor.")
L("Latince bir adları bile var: Disconnectus erectus.")
V("dost1880", "in", focus=(0.5, 0.3))
L("Atay'ın ustaları arasında Dostoyevski var.")
V("kafka", "in", focus=(0.5, 0.3))
L("Kafka da var.")
V("joyce", "in", focus=(0.5, 0.3))
L("Ve James Joyce var.")
V("karakoy_old", "in", focus=(0.5, 0.6))
CAP("Karaköy, 1958 dolayları · Foto Işın")
L("Onlar gibi o da insanın iç dünyasını, yarım kalan düşüncelerini, kendi kendine konuşmalarını yazıya dökmek istiyor.")
L("Bu yüzden roman tek bir sesle anlatılmıyor. Şiirler, mektuplar, günlükler, iç sesler ve parodiler iç içe geçiyor.")
L("Eleştirmen Berna Moran, Tutunamayanlar'ı hem söyledikleriyle hem de söyleyiş biçimiyle bir başkaldırı olarak görecek.")
L("Peki bu kitabı neden böyle yazdı? Çünkü anlatmak istediği insanlar, düzenin içine sığmayan insanlardı. Onların hikâyesi de düzgün, tek sesli bir romana sığmazdı.")
MUSIC("reveal")
V("radio_house", "in", focus=(0.5, 0.5))
CAP("Ankara Radyoevi · 1940'lar")
L("1970'te roman, daha kitap olarak basılmadan bir ödül kazanıyor: TRT Roman Ödülü.")
L("Ardından iki cilt halinde, 1971 ve 1972'de Sinan Yayınları'ndan çıkıyor.")
V("atay_house", "in", focus=(0.5, 0.35), zoom=1.3)
L("Atay kitabı Sevin Seydi'ye ithaf ediyor. İlk baskının kapağını da Seydi tasarlıyor.")
V("typewriter_keys", "in", focus=(0.5, 0.5))
L("Seydi bir şey daha yapıyor. Atay yazdıkça, sayfaları tek tek İngilizceye çeviriyor. Bir oyun gibi.")

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "Sessizlik", "1972 – 1974")
MUSIC("dark")
V("istiklal_old", "in", focus=(0.5, 0.65), zoom=1.3)
CAP("İstiklal Caddesi · 1970'ler")
SFX("clock", gain=0.3)
L("Roman çıkıyor. Ve neredeyse hiçbir şey olmuyor.")
L("Pek ilgi görmüyor. Kitap satmıyor. Bir iki yıl içinde unutuluyor.")
V("istanbul1979", "in", focus=(0.3, 0.55), zoom=1.3)
L("Yıllar sonra Ömer Madra, aydınların bu romanı görmezden geldiğini söyleyecek. Çünkü roman, onları da eleştiriyordu.")
V("pen_writing", "in", focus=(0.5, 0.5))
L("Atay, 1970 baharında bir günlük tutmaya başlamıştı. 25 Nisan 1970 tarihli sayfada şöyle yazıyor:")
Q("Kimse dinlemiyorsa beni – ya da istediğim gibi dinlemiyorsa – günlük tutmaktan başka çare kalmıyor.",
  "Günlük · 25 Nisan 1970", voice="narrator_slow", pause=0.8)
MUSIC("tension")
V("monti8", "in", focus=(0.5, 0.55))
CAP("İstanbul, 1962 · Paolo Monti")
L("Ama Atay yazmayı bırakmıyor. 1973'te ikinci romanı çıkıyor: Tehlikeli Oyunlar.")
V("gecekondu", "in", focus=(0.5, 0.5))
CAP("Bir gecekondu sokağı · İstanbul")
L("Kahramanı Hikmet Benol, bir gecekonduya çekilmiş. Emekli bir albayla birlikte, gerçek hayatın yerine geçen oyunlar kuruyorlar.")
L("Hikmet, kafasının içinde durmadan yeni sahneler kuruyor. Gerçek ile oyun arasındaki çizgi siliniyor.")
V("sheraton", "in", focus=(0.5, 0.5))
CAP("Taksim Meydanı · 1970'ler")
L("Atay bu romanı daha 1971'de, bir söyleşide haber vermişti:")
Q("Sanırım bu romanın kahramanı da tutunamıyor.", "Oğuz Atay · söyleşi, 16 Mart 1971", voice="narrator_slow", pause=0.8)
V("atay_bust", "in", focus=(0.5, 0.25), zoom=1.3)
L("Videonun başındaki cümle de bu romandan. Hikmet Benol'un ağzından çıkıyor, ama sanki Atay kendini anlatıyor: Yaşarken anlaşılmaya mecburum.")
L("Peki bu kitabı neden böyle yazdı? Belki de şu yüzden: Kimsenin dinlemediği bir yazar, kendine bir sahne kuruyordu. Hikmet'in oyunları, biraz da Atay'ın oyunlarıydı.")

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Bir Bilim Adamı", "1975")
MUSIC("hope")
V("inan_library", "in", focus=(0.5, 0.5), zoom=1.3)
CAP("Mustafa İnan Kütüphanesi · İTÜ")
L("1975'te Atay'ın iki kitabı birden çıkıyor.")
L("Birincisi, hocası Mustafa İnan'ın hayatını anlatan bir roman: Bir Bilim Adamının Romanı.")
V("taskisla", "in", focus=(0.4, 0.5), zoom=1.3)
CAP("Taşkışla · İstanbul Teknik Üniversitesi")
L("İnan, Türkiye'nin yetiştirdiği en önemli bilim insanlarından biri. İstanbul Teknik Üniversitesi'nde rektörlük yapmış, TÜBİTAK'ın kuruluşunda yer almış.")
L("Peki bu kitabı neden böyle yazdı? Belki de şu yüzden: Tutunamayanları anlatan yazar, bu kez hayata ve ülkesine tutunmayı başarmış bir adamı anlamak istiyordu.")
MUSIC("grief")
V("ferries_old3", "in", focus=(0.5, 0.5))
CAP("Eminönü · eski bir kartpostal")
L("İkinci kitap, tek öykü kitabı: Korkuyu Beklerken.")
L("Öykülerden birinin adı Babama Mektup. Bir oğul, babasına bir mektup yazıyor. Mektubun bir yerinde şöyle diyor:")
V("ferries_old", "in", focus=(0.5, 0.5))
CAP("Boğaziçi · eski bir kartpostal")
Q("Galiba biz, babacığım, birbirimizi hep böyle anlamadan sevdik…",
  "Babama Mektup · Korkuyu Beklerken, 1975", voice="narrator_slow", pause=0.9)
V("buyuk_tiyatro", "in", focus=(0.5, 0.5))
CAP("Büyük Tiyatro · Ankara, 1952")
L("Aynı yıllarda bir de tiyatro oyunu yazıyor: Oyunlarla Yaşayanlar. Oyun, Devlet Tiyatroları'nda sahneleniyor.")
L("Sorduğu soru, Atay'ın bütün kitaplarının sorusu: Oyun nerede başlıyor, yaşam nerede bitiyor?")
V("yildiz13", "in", focus=(0.5, 0.5))
CAP("Yıldız Teknik Üniversitesi · bugün")
L("1975'te doçent oluyor. Mühendis Atay ile yazar Atay, aynı adamın iki ayrı hayatı gibi yan yana yürüyor.")

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Türkiye'nin Ruhu", "1976 – 1977")
MUSIC("siberia")
V("sheraton", "in", focus=(0.35, 0.6), zoom=1.3)
CAP("Taksim Meydanı · 1970'ler")
L("Atay şimdi en büyük projesinin peşinde. Adını bile koymuş: Türkiye'nin Ruhu.")
L("Bir toplumun ortak bilinçaltını, birey ile devlet ve toplum arasındaki ilişkiyi anlatacak büyük bir roman.")
MUSIC("death")
V("piccadilly1976b", "in", focus=(0.5, 0.3))
CAP("Piccadilly Circus · Londra, 1976")
L("Ama 1976'da baş ağrıları başlıyor. Doktorlar, beyninde bir tümör olduğunu söylüyor.")
L("Aralık 1976'da tedavi için Londra'ya gidiyor.")
L("Tedavi bir yıl sürüyor. Ama sonuç vermiyor.")
V("istanbul1979", "in", focus=(0.7, 0.4), zoom=1.4)
CAP("İstanbul, 1979")
SFX("heartbeat", gain=0.3)
L("13 Aralık 1977'de, arkadaşı Altay Gündüz'ün Mecidiyeköy'deki evinde hayatını kaybediyor. Kırk üç yaşında.")
L("Türkiye'nin Ruhu hiçbir zaman yazılamıyor.")
V("atay_grave", "in", focus=(0.32, 0.45))
CAP("Oğuz Atay'ın mezarı · Edirnekapı, İstanbul")
L("Oğuz Atay, Edirnekapı Mezarlığı'nda, Sakızağacı mevkiinde toprağa veriliyor.")
L("Peki bu son romanı neden böyle yazmak istemişti? Çünkü yıllarca tek tek insanların tutunamayışını anlatan Atay, sonunda bütün bir ülkenin ruhunu anlatmak istiyordu.")

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Tutunamayanların Dönüşü", "1977 – bugün")
MUSIC("rise")
V("geodesy_books", "in", focus=(0.5, 0.5), zoom=1.3)
L("Ama hikâye burada bitmiyor. Çünkü bu romanı unutmayan biri vardı.")
L("12 Mart döneminde cezaevine düşen genç bir aydın, Ömer Madra, 1973'te koğuşun küçük kitaplığında Tutunamayanlar'ın ilk baskısına rastlamıştı.")
L("İki üç yüz kitabın arasında.")
V("cukurcuma", "in", focus=(0.5, 0.5), zoom=1.3)
CAP("Çukurcuma · Beyoğlu")
L("Ocak 1984'te İletişim Yayınları romanı yeniden basıyor. Önsözlerden biri Ömer Madra'nın, diğeri Enis Batur'un.")
MUSIC("triumph")
V("istiklal_old", "up")
CAP("İstiklal Caddesi · 1970'ler")
L("Bu kez her şey farklı. Tutunamayanlar artık elden ele dolaşıyor. Bir kuşaktan ötekine geçiyor.")
L("Kendini dünyaya ait hissetmeyen okurlar, bu romanda kendilerini buluyor.")
L("Nisan 2021'de roman, yüz ikinci baskısına ulaşıyor.")
V("monti3", "in", focus=(0.6, 0.5), zoom=1.3)
CAP("İstanbul, 1962 · Paolo Monti")
L("Eleştirmen Murat Belge, yıllar sonra yazdığı bir yazıda, Oğuz Atay'a 1972'den beri bir borcu olduğunu söyleyecek.")
L("1987'de günlüğü, 1998'de yarım kalan kitabı Eylembilim yayımlanıyor.")
V("atay_house", "in", focus=(0.5, 0.4), zoom=1.3)
CAP("Oğuz Atay'ın evi · Beyoğlu")
L("Ve 2017'de, Sevin Seydi'nin yıllar önce sayfa sayfa yaptığı çeviri sonunda kitap oluyor: The Disconnected.")
L("Yani İngilizcesiyle: Tutunamayanlar.")
V("atay_bust", "in", focus=(0.5, 0.35))
CAP("Oğuz Atay büstü · İnebolu")
L("Doğduğu İnebolu'da bugün onun bir büstü duruyor.")
V("atay_grave", "in", focus=(0.32, 0.4), zoom=1.3)
CAP("Oğuz Atay'ın mezarı · Edirnekapı, İstanbul")
L("Edirnekapı'daki mezarını ziyaret eden okurlar ise yıllarca mezar taşına notlar, sevdikleri cümleleri yazdı.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("inebolu_old", "in", focus=(0.5, 0.5))
L("Oğuz Atay, yaşarken anlaşılmak istedi. Olmadı.")
L("Tehlikeli Oyunlar'daki o cümleyi hatırlayın:")
V("typewriter", "in", focus=(0.5, 0.4), zoom=1.2)
Q("Çünkü ben kitap değilim, çünkü ben öldükten sonra kimse beni okuyamaz, yaşarken anlaşılmaya mecburum.",
  "Tehlikeli Oyunlar · 1973", voice="narrator_slow", pause=0.8)
V("geodesy_books", "out")
L("Ama Oğuz Atay'dan geriye kitaplar kaldı. Ve kitaplar, insanlardan farklı olarak, öldükten sonra da okunabiliyor.")
L("Yaşarken anlaşılamayan adam, ölümünden sonra her yeni okurla yeniden anlaşılıyor.", pause=1.6)
END()
L("Siz Oğuz Atay'ın hangi kitabını okudunuz? Yorumlarda bize yazın. Yeni belgeseller için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "OĞUZ ATAY", "subtitle": "Yaşarken Anlaşılmak", "years": "1934 – 1977", "image": "atay_bust"}
END = {"name": "OĞUZ ATAY", "years": "1934 – 1977"}
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
NARRATOR_RATE = "+6%"
CROP = {}

# William yabancı isimleri kendi dillerinde okur. Buraya yalnızca okunuş düzeltmeleri girer;
# ekrandaki ve altyazıdaki yazım değişmez.
# Foreign names keep the plain capital I in uppercase captions/titles (MONTI, not MONTİ).
LATIN_CAPS = ["Monti", "Paolo", "Disconnectus", "erectus", "Disconnected", "Joyce", "James", "Kafka", "Piccadilly", "Circus"]
PRONOUNCE = {"Disconnectus erectus": "Diskonnektus erektus",
             "Galiba biz, babacığım, birbirimizi": "Galiba biz... babacığım... birbirimizi"}

THUMB = {"image": "atay_bust", "crop": (0.04, 0.0, 0.92), "max_w": 700, "line1": "OĞUZ ATAY",
         "line2": ["YAŞARKEN", "ANLAŞILMADI"], "tagline": "Tutunamayanlar'ı neden böyle yazdı?"}

YOUTUBE = {
    "title": "Oğuz Atay: Yaşarken Anlaşılmayan Yazar | Tutunamayanlar'ı Neden Böyle Yazdı? (Belgesel)",
    "intro": [
        "13 Aralık 1977'de İstanbul'da, kırk üç yaşında bir inşaat mühendisi hayatını kaybetti. İlk romanı bir "
        "ödül kazanmış ama bir iki yıl içinde unutulmuştu. Sağlığında kitaplarının hiçbiri ikinci baskı yapmadı. "
        "Ölümünden altı yıl sonra o roman yeniden basıldı ve bugün yüzü aşkın baskıya ulaştı. Roman Tutunamayanlar, "
        "yazarı Oğuz Atay'dı.",
        "İnebolu'dan Ankara'ya, İTÜ'nün inşaat fakültesinden Beyoğlu'ndaki eve, Tehlikeli Oyunlar'dan Babama "
        "Mektup'a ve hiç yazılamayan Türkiye'nin Ruhu'na uzanan bir hayat. Her bölümde aynı soru: Atay bu kitabı "
        "neden böyle yazdı?",
    ],
    "opening": "Giriş: 13 Aralık 1977, Mecidiyeköy",
    "closing": "Kapanış: Yaşarken anlaşılmak",
    "closing_cue": "finale",
    "question": "Siz Oğuz Atay'ın hangi kitabını okudunuz? Yorumlarda yazın.",
    "hashtags": "#OğuzAtay #Tutunamayanlar #Belgesel #TehlikeliOyunlar #Edebiyat #TürkEdebiyatı",
    "tags": ["Oğuz Atay", "Oğuz Atay hayatı", "Oğuz Atay belgesel", "Tutunamayanlar", "Tehlikeli Oyunlar",
             "Korkuyu Beklerken", "Babama Mektup", "Bir Bilim Adamının Romanı", "Oyunlarla Yaşayanlar", "Günlük",
             "Türkiye'nin Ruhu", "Sevin Seydi", "Selim Işık", "Turgut Özben", "Oğuz Atay sözleri",
             "Türk edebiyatı", "edebiyat belgeseli", "biyografi", "yazarım kimdir"],
    "file": "atay",
}

SHORTS = [
    {"id": "anlasilmak", "lines": (4, 10), "hook": "*Yaşarken* anlaşılmadı",
     "title": "Sağlığında ikinci baskı yapmadı, bugün 100'ü aşkın baskıda 📚 | Oğuz Atay",
     "desc": "Oğuz Atay 1977'de, kırk üç yaşında öldüğünde kitaplarının hiçbiri ikinci baskı yapmamıştı. Bugün Tutunamayanlar yüzü aşkın baskıya ulaştı.",
     "tags": ["#OğuzAtay", "#Tutunamayanlar", "#edebiyat"]},
    {"id": "selim", "lines": (35, 40), "hook": "*Disconnectus erectus* nedir?",
     "title": "Tutunamayanlar'ın sahte ansiklopedi maddesi 📖 | Oğuz Atay",
     "desc": "Turgut Özben, arkadaşı Selim Işık'ın intiharından sonra onun kâğıtlarının peşine düşer. Aralarında tutunamayanları anlatan sahte bir ansiklopedi maddesi vardır.",
     "tags": ["#OğuzAtay", "#Tutunamayanlar", "#kitap"]},
    {"id": "babama", "lines": (68, 72), "hook": "*Anlamadan* sevmek",
     "title": "Galiba biz birbirimizi hep böyle anlamadan sevdik… | Oğuz Atay, Babama Mektup",
     "desc": "Oğuz Atay'ın tek öykü kitabı Korkuyu Beklerken'den Babama Mektup ve tek tiyatro oyunu Oyunlarla Yaşayanlar.",
     "tags": ["#OğuzAtay", "#BabamaMektup", "#KorkuyuBeklerken"]},
    {"id": "madra", "lines": (84, 89), "hook": "Unutulan roman *koğuşta* bulundu",
     "title": "Unutulan roman bir cezaevi koğuşunda bulundu 📚 | Tutunamayanlar",
     "desc": "1973'te Ömer Madra, koğuşun küçük kitaplığında Tutunamayanlar'ın ilk baskısına rastladı. 1984'teki yeni baskıdan sonra roman yüzü aşkın baskı yaptı.",
     "tags": ["#OğuzAtay", "#Tutunamayanlar", "#ÖmerMadra"]},
]

NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"  # ana anlatıcı
PRONOUNCE_WITH_MULTILINGUAL = True
