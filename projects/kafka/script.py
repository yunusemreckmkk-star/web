# -*- coding: utf-8 -*-
"""Franz Kafka belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py).

Anlatım ilkesi: her bölüm hayatından bir sahneyi bir kitaba bağlar ("Bu kitabı neden böyle yazdı?").
Alıntılar yalnızca doğrulanmış metinlerden (mektuplar, günlükler, eserler); Türkçeleri bizim çevirimiz.
Tarihi kesinleşmeyen ayrıntılar (emeklilik yılı, Babaya Mektup'un yazıldığı yer) bilerek dışarıda bırakıldı.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ (kanca)
MUSIC("dark")
SIL(0.6)
V("kierling2", "in", focus=(0.5, 0.45))
CAP("Kierling · Viyana yakınları")
L("Haziran 1924. Viyana yakınlarında, Kierling adlı küçük bir kasabada bir sanatoryum.")
L("Kırk yaşında bir adam ölüyor. Verem, gırtlağına kadar inmiş. Yutkunmak bile ona acı veriyor.")
L("Neredeyse hiçbir şey yiyemiyor. Konuşmakta da zorlanıyor; söyleyeceklerini çoğu zaman küçük kâğıtlara yazıyor.")
V("pen_writing", "in", focus=(0.5, 0.5))
L("Ama yatağının başında yarım kalmış bir iş var: yeni kitabının baskı provaları. Sayfaları tek tek okuyup düzeltiyor.")
L("Kitabın adı: Bir Açlık Sanatçısı. Kendini aç bırakarak gösteri yapan bir adamın hikâyesi.")
L("Yemek yiyemeyen bir yazar, açlıktan ölen bir adamın hikâyesini düzeltiyor.")
MUSIC("reveal")
V("notebook", "in", focus=(0.5, 0.5))
L("Öldükten sonra, masasında en yakın arkadaşı Max Brod'a yazılmış iki not bulunuyor.")
Q("Sevgili Max, son ricam: Geride bıraktığım her şey; günlükler, el yazmaları, mektuplar, çizimler… Hepsi okunmadan yakılsın.",
  "Max Brod'a bıraktığı not", voice="narrator_slow", pause=0.8)
L("Brod notları okuyor. Ve hiçbir şeyi yakmıyor.")
V("kafka1923", "in", focus=(0.5, 0.33))
L("Bugün o kâğıtlar dünyanın en çok okunan kitapları arasında. Yazarın soyadı ise bir sıfat olmuş: kafkaesk.")
L("Onun adı: Franz Kafka.")
L("Peki bir yazar neden bütün yazdıklarının yakılmasını ister? Ve bu kitapları neden böyle yazmıştı?", pause=0.6)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Babanın Gölgesi", "1883 – 1901")
MUSIC("childhood")
V("prague_oldtown", "right")
CAP("Eski Şehir Meydanı · Prag")
L("3 Temmuz 1883. Prag, Eski Şehir Meydanı'nın hemen yanı başı.")
V("kafka_child", "in", focus=(0.5, 0.3))
CAP("Franz Kafka · çocukluğu")
L("Almanca konuşan, orta halli bir Yahudi ailenin ilk çocuğu dünyaya geliyor: Franz.")
V("hermann2", "in", focus=(0.5, 0.3))
CAP("Hermann Kafka")
L("Babası Hermann Kafka, Güney Bohemya'da bir köy kasabının oğlu. Gençken Prag'a gelmiş, kendi dükkânını açmış.")
L("Dükkânın tabelasında küçük bir karga var. Çünkü Çekçede kavka, küçük karga demek.")
V("parents", "in", focus=(0.5, 0.4))
CAP("Hermann ve Julie Kafka · 1913 civarı")
L("Dükkânda on beş kişiye kadar çalışan var. Annesi Julie de günde on iki saat orada çalışıyor.")
V("kafka_sisters", "in", focus=(0.5, 0.4))
CAP("Franz Kafka ve kız kardeşleri")
L("Çocukları dadılar ve hizmetçiler büyütüyor. Franz'ın iki erkek kardeşi bebekken ölüyor. Ardından üç kız kardeşi doğuyor: Elli, Valli ve Ottla.")
V("kafka13", "in", focus=(0.5, 0.25))
CAP("Franz Kafka · 13 yaşlarında")
L("Franz ince, utangaç, sessiz bir çocuk. Babası ise her bakımdan onun tersi.")
V("kinsky", "right")
CAP("Kinský Sarayı · Eski Şehir Meydanı")
L("Eski Şehir Meydanı'ndaki Kinský Sarayı'nda bulunan Alman lisesinde okuyor.")
V("hermann3", "in", focus=(0.5, 0.3))
L("Yıllar sonra babasını şöyle tarif edecek:")
Q("Güçte, sağlıkta, iştahta, sesinin gürlüğünde, konuşma yeteneğinde, kendinden hoşnutlukta… gerçek bir Kafka.",
  "Babaya Mektup · 1919", voice="narrator_slow", pause=0.8)
V("pavlac", "in", focus=(0.5, 0.5))
CAP("Prag'da avluya bakan bir balkon (pavlaç)")
L("Aynı mektupta, çocukluğundan bir geceyi anlatıyor.")
L("Küçük Franz yatağında durmadan su istiyor. Babası onu yataktan alıyor, avluya bakan balkona çıkarıyor. Ve kapalı kapının önünde, geceliğiyle, bir süre tek başına bırakıyor.")
V("kafka5", "in", focus=(0.5, 0.35))
CAP("Franz Kafka · beş yaşında")
L("Kafka yıllar sonra bile o geceyi unutamadığını yazıyor:")
Q("O dev adam, babam, son merci, neredeyse hiçbir sebep yokken gece gelip beni yataktan balkona taşıyabilirdi. Demek ki onun için böyle bir hiçtim.",
  "Babaya Mektup · 1919", voice="narrator_slow", pause=0.8)
V("bars", "in", focus=(0.5, 0.5))
CAP("Franz Kafka'nın bir çizimi")
L("Son merci. Bu kelimeyi aklınızda tutun.")
L("Kafka'nın kitaplarında hep bir mahkeme olacak. Ve kahramanları o son merciye hiçbir zaman ulaşamayacak.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Gündüz Memur, Gece Yazar", "1901 – 1912")
MUSIC("hope")
V("kafka1901", "in", focus=(0.5, 0.3))
CAP("Franz Kafka · 1901")
L("1901. Franz, Prag'daki Alman üniversitesine giriyor. Kimya okumaya başlıyor, ama iki hafta sonra hukuka geçiyor.")
L("Birinci yılın sonunda, hayatını değiştirecek biriyle tanışıyor: Max Brod.")
V("brod", "in", focus=(0.5, 0.35))
CAP("Max Brod")
L("Brod da hukuk öğrencisi, o da yazıyor. Kafka'nın ömür boyu en yakın dostu olacak.")
V("self_portrait", "in", focus=(0.5, 0.45))
CAP("Franz Kafka'nın defterinden bir çizim")
L("Yirmi yaşındaki Kafka, bir arkadaşına yazdığı mektupta edebiyattan ne beklediğini anlatıyor:")
Q("Bir kitap, içimizdeki donmuş denize inen bir balta olmalı.", "Oskar Pollak'a mektup · 1904",
  voice="narrator_slow", pause=0.8)
V("kafka1906", "in", focus=(0.5, 0.3))
CAP("Franz Kafka · 1906")
L("1906'da hukuk doktoru oluyor. Bir yıl mahkemelerde ücretsiz staj yapıyor.")
L("Ardından bir sigorta şirketinde işe giriyor. Mesai sabah sekizden akşam altıya kadar. Yazmaya vakit kalmıyor.")
V("insurance", "in", focus=(0.5, 0.45))
CAP("İşçi Kaza Sigortası Kurumu'nun binası · Prag")
L("Bir yıl bile dayanamıyor. 1908'de, iş kazalarını sigortalayan yarı resmî bir kuruma geçiyor. Burada mesai öğleden sonra ikide bitiyor.")
L("Babası bu işe ekmek parası için yapılan iş diyor. Kafka için ise asıl hayat geceleri başlıyor.")
V("brescia", "up")
CAP("Bohemia gazetesi · 1909")
L("Kısa yazıları dergilerde, gazetelerde çıkmaya başlıyor. Ama okuyanı az.")
V("sketches", "in", focus=(0.5, 0.5))
CAP("Franz Kafka'nın defterlerinden çizimler")
L("Gündüz sigorta memuru, gece yazar. Bu ikili hayat yıllarca sürecek.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Bir Gecede", "1912 – 1915")
MUSIC("love")
V("felice_solo", "in", focus=(0.5, 0.45))
CAP("Felice Bauer")
L("13 Ağustos 1912'de, Max Brod'un evinde Berlinli genç bir kadınla tanışıyor: Felice Bauer.")
L("Kısa süre sonra ona mektup yazmaya başlıyor. Beş yıl sürecek, yüzlerce mektup.")
MUSIC("tension")
V("thinker", "in", focus=(0.5, 0.45))
CAP("Franz Kafka'nın bir çizimi")
SFX("clock", gain=0.35)
L("Ve birkaç hafta sonra, 22 Eylül 1912 gecesi, masasına oturuyor.")
L("Akşam ondan sabah altıya kadar, tek solukta bir öykü yazıyor. Adı: Yargı.")
L("Öyküde bir baba, oğlunu ölüme mahkûm ediyor. Oğlu da buna hiç itiraz etmiyor.")
L("Kafka o sabah günlüğüne şunu yazıyor:")
Q("Ancak böyle yazılabilir. Ancak böyle bir bütünlük içinde, bedenin ve ruhun böyle tamamen açılmasıyla.",
  "Günlük · 23 Eylül 1912", voice="narrator_slow", pause=0.8)
V("urteil", "up")
CAP("Yargı'nın ilk baskısı · Arkadia, 1913")
L("Öyküyü Felice'ye ithaf ediyor.")
V("drw11", "in", focus=(0.5, 0.55))
CAP("Franz Kafka'nın bir çizimi")
L("Aynı yılın sonbaharında bir öykü daha yazmaya başlıyor. İlk cümlesi, edebiyat tarihinin en ünlü cümlelerinden biri olacak:")
Q("Gregor Samsa bir sabah huzursuz düşlerden uyandığında, kendini yatağında korkunç bir haşereye dönüşmüş buldu.",
  "Dönüşüm · 1915", voice="narrator_slow", pause=0.8)
V("drw13", "in", focus=(0.5, 0.45))
CAP("Franz Kafka'nın bir çizimi")
L("Gregor bir pazarlamacı. Bütün aileyi o geçindiriyor. Ama dönüştüğü sabah, geçindirdiği aile ondan iğrenmeye başlıyor.")
L("Babası ona elmalar fırlatıyor. Elmalardan biri sırtına saplanıp kalıyor.")
L("Kafka'nın kullandığı Almanca kelime, Ungeziefer, belirli bir böceğin adı değil. İstenmeyen, pis sayılan her hayvana bu ad veriliyor.")
V("passport", "in", focus=(0.5, 0.35))
CAP("Franz Kafka · 1915 civarı")
L("Öykü 1915'te kitap olarak basılırken Kafka yayıncısına bir uyarı yazıyor:")
Q("Böceğin kendisi çizilemez. Uzaktan bile gösterilemez.", "Kurt Wolff'a mektup · 1915",
  voice="narrator_slow", pause=0.8)
L("Çünkü önemli olan, Gregor'un ne olduğu değil. Önemli olan, ailesinin gözünde neye dönüştüğü.")

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "Mahkeme", "1914 – 1915")
MUSIC("tension")
V("felice", "out")
CAP("Felice Bauer ve Franz Kafka")
L("Felice ile mektuplaşma iki yıl sürüyor. Sonunda, 1914 yılında nişanlanıyorlar.")
V("askanischer", "right")
CAP("Askanischer Platz ve Anhalter Garı · Berlin")
L("Temmuz 1914. Berlin'de, Askanischer Hof adlı bir otel.")
V("grete", "in", focus=(0.5, 0.4))
CAP("Grete Bloch")
L("Kafka'nın karşısında üç kişi oturuyor: Felice, kız kardeşi Erna ve arkadaşı Grete Bloch. Kafka'dan hesap soruluyor.")
L("O gün nişan bozuluyor.")
MUSIC("dark")
V("war1914", "in", focus=(0.5, 0.35))
CAP("Seferberlik ilanı · 1 Ağustos 1914")
L("Birkaç hafta sonra Avrupa savaşa giriyor. Kafka'nın 2 Ağustos 1914 tarihli günlüğünde yalnızca iki cümle var:")
Q("Almanya Rusya'ya savaş ilan etti. Öğleden sonra yüzme okulu.", "Günlük · 2 Ağustos 1914",
  voice="narrator_slow", pause=0.8)
V("drw02", "in", focus=(0.5, 0.5))
CAP("Franz Kafka'nın bir çizimi")
L("Ve aynı ay yeni bir romana başlıyor:")
Q("Birisi Josef K. hakkında iftira etmiş olmalıydı. Çünkü hiçbir kötülük yapmadığı halde, bir sabah tutuklandı.",
  "Dava · 1914", voice="narrator_slow", pause=0.8)
V("bars", "out")
CAP("Franz Kafka'nın bir çizimi")
L("Josef K. suçunun ne olduğunu hiçbir zaman öğrenemiyor. Asıl yargıçlarını hiç göremiyor. Yüksek mahkemeye hiçbir zaman ulaşamıyor.")
L("Çocukluğundaki o son merci, şimdi romanın hiç görünmeyen mahkemesi.")
L("Nobel ödüllü yazar Elias Canetti'ye göre, bu romanın merkezinde Felice ile yaşananlar var.")
V("gesetz", "up")
CAP("Kanun Önünde'nin ilk baskısı · 1915")
L("Max Brod'un anlattığına göre, Kafka ilk bölümü arkadaşlarına okurken hepsi kahkahalarla gülüyor. Kafka da öyle gülüyor ki, bir ara okumaya devam edemiyor.")
L("Ama Dava yarım kalıyor. Kafka romandan yalnızca küçük bir parçayı yayımlıyor: Kanun Önünde adlı kısa bir mesel.")

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Babaya Mektup", "1917 – 1919")
MUSIC("grief")
V("kafka1917", "in", focus=(0.5, 0.3))
CAP("Franz Kafka · 1917")
L("1917'de Felice ile ikinci kez nişanlanıyorlar.")
L("Ağustos'ta Kafka'ya verem teşhisi konuyor. Yılın sonunda nişan yeniden bozuluyor. Bu kez temelli.")
V("zurau", "in", focus=(0.5, 0.4))
CAP("Franz Kafka · Zürau")
L("Kafka, kız kardeşi Ottla'nın yanına, Zürau adlı bir köye gidiyor. Ottla orada, eniştelerinin çiftliğinde çalışıyor.")
V("ottla", "in", focus=(0.5, 0.4))
CAP("Franz Kafka ve kız kardeşi Ottla")
L("Ottla, en küçük kız kardeşi. Kafka bu köyde geçirdiği ayları, belki de hayatının en güzel dönemi olarak anacak.")
L("Burada defterlerine kısa düşünceler yazıyor. Sonra bunlardan yüz dokuzunu seçip tek tek küçük kâğıtlara geçiriyor. Biri şöyle:")
Q("Bir kafes, bir kuş aramaya çıktı.", "Zürau Aforizmaları · 1917–1918", voice="narrator_slow", pause=1.0)
MUSIC("tension")
V("kafka1920", "in", focus=(0.5, 0.3))
CAP("Franz Kafka · 1920")
L("Prag'a döndükten sonra bir kez daha nişanlanıyor. Bu kez Julie Wohryzek adında genç bir kadınla.")
L("Babası bu evliliğe karşı çıkıyor. Düğün hiç yapılmıyor.")
V("letter", "right")
CAP("Franz Kafka'nın el yazısıyla bir mektubu")
L("Kasım 1919. Otuz altı yaşındaki Franz, babasına bir mektup yazmaya oturuyor.")
L("Kafka'nın elle yazdığı mektup, yüz sayfadan uzun. Şöyle başlıyor:")
Q("Sevgili babacığım, geçenlerde bana bir kez, neden senden korktuğumu söylediğimi sormuştun.",
  "Babaya Mektup · 1919", voice="narrator_slow", pause=0.8)
L("Ve bu mektupta, belgeselin başındaki sorunun cevabını da veriyor. Kitaplarını neden böyle yazdığını babasına kendisi anlatıyor:")
Q("Yazdıklarım hep seninle ilgiliydi. Orada yalnızca, senin göğsünde dökemediğim dertlerimi döküyordum.",
  "Babaya Mektup · 1919", voice="narrator_slow", pause=1.0)
V("hermann", "out")
CAP("Hermann Kafka")
L("Oğlunu ölüme mahkûm eden Yargı'daki baba. Dönüşüm'de oğluna elma fırlatan baba. Dava'nın hiç görünmeyen yargıçları.")
L("Kafka'nın kendi sözlerine bakılırsa, hepsi aynı gölgeden doğdu.")
V("julie", "in", focus=(0.5, 0.3))
CAP("Julie Kafka")
L("Franz mektubu, babasına vermesi için annesine bırakıyor. Annesi mektubu kocasına vermiyor, oğluna geri veriyor.")
L("Hermann Kafka, oğlunun ona yazdığı bu uzun mektubu hiçbir zaman okumuyor.")

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Milena ve Şato", "1920 – 1922")
MUSIC("love")
V("milena", "in", focus=(0.5, 0.35))
CAP("Milena Jesenská")
L("1920. Kafka'nın hayatına yeni biri giriyor: Viyana'da yaşayan Çek gazeteci Milena Jesenská.")
L("Milena, Kafka'nın öykülerini Çekçeye çeviriyor. Aralarında yoğun bir mektuplaşma başlıyor.")
V("vienna", "right")
CAP("Viyana · 1900'ler")
L("Ama Milena evli, Kafka ise hasta. Birbirlerini yalnızca birkaç kez görebiliyorlar.")
L("Kafka'nın ona yazdığı mektuplar, yıllar sonra Milena'ya Mektuplar adıyla yayımlanacak. Ama bu ilişki de, öncekiler gibi, yarım kalıyor.")
MUSIC("dark")
V("spindler", "in", focus=(0.5, 0.5))
CAP("Spindlermühle (bugün Špindlerův Mlýn)")
L("Ocak 1922. Hastalığı ilerleyen Kafka, dinlenmek için karlı bir dağ kasabasına, Spindlermühle'ye gidiyor.")
L("Adını açıkça yazmasına rağmen, otelin misafir tahtasında adı yanlış yazılmış. Orada Josef K. yazıyor.")
L("Yani Dava'nın kahramanının adı.")
L("Kafka aynı akşam yeni bir romana başlıyor. Bu kez kahramanın adı yalnızca K.")
V("drw03", "in", focus=(0.5, 0.5))
CAP("Franz Kafka'nın bir çizimi")
L("K. bir kadastro memuru. Bir şatonun yönettiği karlı bir köye geliyor. Şatonun onu çağırdığını söylüyor.")
L("Ama şatoya bir türlü giremiyor. Kimse onu ne kabul ediyor, ne de geri gönderiyor.")
L("Bu roman da yarım kalıyor. Şato, bir cümlenin ortasında bitiyor.")
L("Aynı yıl kısa bir öykü daha yazıyor: Bir Açlık Sanatçısı.")

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Berlin ve Kierling", "1923 – 1924")
MUSIC("hope")
V("graal", "right")
CAP("Graal-Müritz · Baltık Denizi")
SFX("waves", gain=0.3)
L("Temmuz 1923. Baltık Denizi kıyısında, Graal-Müritz'de bir tatil.")
L("Kafka burada Dora Diamant adında, yirmi beş yaşında bir anaokulu öğretmeniyle tanışıyor.")
V("dora", "in", focus=(0.5, 0.35))
CAP("Dora Diamant")
L("Eylül'de birlikte Berlin'e taşınıyorlar. Kırk yaşındaki Kafka, sonunda Prag'dan ve babasının evinden uzakta.")
V("berlin1923", "in", focus=(0.5, 0.5))
CAP("Berlin · 1920'ler")
L("Berlin'de enflasyon akıl almaz boyutlarda. Fiyatlar neredeyse her gün artıyor.")
V("notebook", "out")
L("Kafka burada, yazdıklarının önemli bir kısmını yakıyor. Dora da ona yardım ediyor.")
L("Bazı kaynaklara göre Kafka, hayatı boyunca yazdıklarının yüzde doksanını yaktı.")
L("Dora yirmi defteri ve otuz beş mektubu gizlice saklıyor. Ama 1933'te Gestapo bunlara el koyuyor. Bugün hâlâ aranıyorlar.")
MUSIC("death")
V("kierling", "in", focus=(0.5, 0.35))
CAP("Kafka'nın öldüğü ev · Kierling")
L("Mart 1924. Hastalığı iyice kötüleşen Kafka, önce Prag'a dönüyor. Sonra Viyana yakınlarında, Kierling'deki sanatoryuma yatırılıyor. Dora bir an bile yanından ayrılmıyor.")
L("Yemek yemek ona o kadar acı veriyor ki yiyemiyor. O yıllarda hastayı damardan besleyecek bir yöntem de yok.")
V("hunger_print", "up")
CAP("Bir Açlık Sanatçısı'nın ilk baskısı · 1922")
L("Son haftalarında, Bir Açlık Sanatçısı'nın baskı provalarını düzeltiyor.")
L("Öyküde, kafes içinde kendini aç bırakarak gösteri yapan bir adam var. Ama seyirciler zamanla ondan sıkılıyor. Açlık sanatçısı, samanların arasında unutuluyor.")
L("Ölmeden önce, neden hep aç kaldığını fısıldıyor:")
Q("Çünkü hoşuma giden yiyeceği bulamadım. Bulsaydım, inan bana, hiç gürültü koparmaz, senin ve herkes gibi karnımı doyururdum.",
  "Bir Açlık Sanatçısı · 1924", voice="narrator_slow", pause=1.0)
V("death_notice", "in", focus=(0.5, 0.5))
CAP("Kafka'nın ölüm ilanı · Haziran 1924")
L("3 Haziran 1924. Franz Kafka, kırk birinci yaş gününe bir ay kala hayatını kaybediyor.")
V("grave", "in", focus=(0.5, 0.45))
CAP("Kafka'nın mezarı · Yeni Yahudi Mezarlığı, Prag")
L("Prag'da, Yeni Yahudi Mezarlığı'na gömülüyor.")
L("Bir Açlık Sanatçısı, ölümünden kısa süre sonra yayımlanıyor. Ama Kafka, kitabın basıldığını göremiyor.")

# ---------------------------------------------------------------- SONSÖZ
MUSIC("reveal")
V("brod_late", "in", focus=(0.5, 0.35))
CAP("Max Brod")
L("Geriye bir tek Max Brod kalıyor. Ve masada bulunan o iki not.")
L("Brod'un anlattığına göre Kafka bu isteğini ona daha önce yüz yüze söylemiş. Brod da bunu asla yapmayacağını açıkça söylemiş.")
L("Brod'a göre Kafka, kâğıtlarının gerçekten yakılmasını isteseydi bu işi başka birine verirdi.")
V("prozess1925", "in", focus=(0.5, 0.45))
CAP("Dava'nın ilk baskısı · 1925")
L("1925'te Dava, 1926'da Şato, 1927'de Amerika yayımlanıyor.")
MUSIC("tension")
V("estate", "in", focus=(0.5, 0.5))
CAP("Max Brod'un sakladığı Kafka defterlerinden biri")
L("14 Mart 1939 gecesi, Max Brod sınır kapanmadan önceki son trenle Prag'dan ayrılıyor. Yanındaki bavulda Kafka'nın kâğıtları var.")
L("Ertesi sabah Alman ordusu Prag'a giriyor.")
L("Max Brod, sonunda Tel Aviv'e varıyor. Kafka'nın kâğıtları da kurtuluyor.")
V("sisters", "in", focus=(0.5, 0.45))
CAP("Elli, Valli ve Ottla")
L("Kafka'nın ailesi ise kurtulamıyor. Üç kız kardeşi de Holokost'ta öldürülüyor.")
L("Ottla, 1943'te Theresienstadt'tan Auschwitz'e götürülen çocuklara gönüllü refakatçi oluyor. Orada öldürülüyor.")
V("ravensbrueck", "in", focus=(0.5, 0.5))
CAP("Ravensbrück Anıt Alanı")
L("Milena Jesenská da 1944'te Ravensbrück toplama kampında hayatını kaybediyor.")
L("Bir sabah hiçbir suç işlemeden tutuklanan Josef K.'nin hikâyesi, Kafka'nın ölümünden yirmi yıl sonra milyonlarca insanın gerçeği oluyor.")
MUSIC("triumph")
V("statue", "up")
CAP("Franz Kafka heykeli · Prag")
L("Bugün kafkaesk kelimesi pek çok dilin sözlüğünde. Anlamsız ve anlaşılmaz bir düzenin içinde çaresiz kalan insanın kâbusunu anlatıyor.")
L("Türkiye'de Dönüşüm ilk kez 1952'de, Vedat Günyol'un çevirisiyle ve Değişim adıyla yayımlanıyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("kafka1923", "in", focus=(0.5, 0.35), zoom=1.2)
L("Franz Kafka, yazdıklarının okunmadan yakılmasını istedi. Belki gerçekten istedi. Belki de dostunun onları yakmayacağını biliyordu.")
L("Kafka'nın yirmi yaşındayken yazdığı o cümleyi hatırlayın:")
Q("Bir kitap, içimizdeki donmuş denize inen bir balta olmalı.", "Oskar Pollak'a mektup · 1904",
  voice="narrator_slow", pause=0.8)
V("sketches", "out")
L("Yakılmayan o kitaplar, yüz yıldır okurların içindeki donmuş denize inmeye devam ediyor.", pause=1.6)
END()
L("Siz Kafka'nın hangi kitabını okudunuz? Yorumlarda bize yazın. Yeni belgeseller için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "FRANZ KAFKA", "subtitle": "Okunmadan Yakılsın", "years": "1883 – 1924", "image": "kafka1923"}
END = {"name": "FRANZ KAFKA", "years": "1883 – 1924"}
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
NARRATOR_RATE = "+6%"
CROP = {}

# William yabancı isimleri kendi dillerinde okur. Buraya yalnızca okunuş düzeltmeleri girer;
# ekrandaki ve altyazıdaki yazım değişmez.
# Foreign names keep the plain capital I in uppercase captions/titles (KINSKÝ, not KİNSKÝ).
LATIN_CAPS = ["Kafka", "Franz", "Hermann", "Julie", "Elli", "Valli", "Ottla", "Kinský", "Max", "Brod", "Oskar",
              "Pollak", "Felice", "Bauer", "Gregor", "Samsa", "Ungeziefer", "Kurt", "Wolff", "Askanischer", "Hof",
              "Erna", "Grete", "Bloch", "Josef", "Elias", "Canetti", "Zürau", "Siřem", "Wohryzek", "Milena",
              "Jesenská", "Spindlermühle", "Špindlerův", "Mlýn", "Dora", "Diamant", "Graal", "Müritz", "Kierling",
              "Gestapo", "Theresienstadt", "Auschwitz", "Ravensbrück", "Tel", "Aviv", "Weißen", "Blätter", "Die"]
PRONOUNCE = {}

THUMB = {"image": "kafka1923", "crop": (0.05, 0.05, 0.82), "max_w": 660, "line1": "FRANZ KAFKA",
         "line2": ["OKUNMADAN", "YAKILSIN"], "tagline": "Dönüşüm'ü neden böyle yazdı?"}

YOUTUBE = {
    "title": "Franz Kafka: Her Şeyin Yakılmasını İsteyen Yazar | Dönüşüm'ü Neden Böyle Yazdı? (Belgesel)",
    "intro": [
        "Haziran 1924'te, Viyana yakınlarındaki bir sanatoryumda, kırk yaşında bir yazar öldü. Verem gırtlağına "
        "inmişti; yemek yiyemiyordu. Son haftalarında, kendini aç bırakan bir adamın hikâyesini anlatan Bir Açlık "
        "Sanatçısı'nın provalarını düzeltiyordu. Ölümünden sonra masasında en yakın arkadaşı Max Brod'a yazılmış iki "
        "not bulundu: Geride kalan her şey okunmadan yakılsın. Brod hiçbir şeyi yakmadı. Yazarın adı Franz Kafka'ydı.",
        "Prag'daki babanın dükkânından sigorta kurumundaki memurluğa, bir gecede yazılan Yargı'dan Dönüşüm'e, "
        "Berlin'deki bir otelde bozulan nişandan Dava'ya, hiç teslim edilmeyen Babaya Mektup'tan yarım kalan "
        "Şato'ya uzanan bir hayat. Her bölümde aynı soru: Kafka bu kitabı neden böyle yazdı?",
    ],
    "opening": "Giriş: Haziran 1924, Kierling",
    "closing": "Kapanış: Yakılmayan kitaplar",
    "closing_cue": "finale",
    "question": "Siz Kafka'nın hangi kitabını okudunuz? Yorumlarda yazın.",
    "hashtags": "#FranzKafka #Dönüşüm #Belgesel #Dava #BabayaMektup #Edebiyat",
    "tags": ["Franz Kafka", "Kafka hayatı", "Kafka belgesel", "Dönüşüm", "Değişim", "Dava", "Şato",
             "Babaya Mektup", "Bir Açlık Sanatçısı", "Milena'ya Mektuplar", "Max Brod", "Felice Bauer",
             "Gregor Samsa", "Josef K.", "kafkaesk", "Kafka sözleri", "dünya edebiyatı", "edebiyat belgeseli",
             "biyografi", "yazarım kimdir"],
    "file": "kafka",
}

SHORTS = [
    {"id": "yakilsin", "lines": (6, 10), "hook": "Son isteği: *Hepsi* yakılsın",
     "title": "Son isteği: Bütün yazdıklarım okunmadan yakılsın 🔥 | Franz Kafka",
     "desc": "Kafka 1924'te öldüğünde masasında en yakın arkadaşı Max Brod'a yazılmış iki not bulundu: Günlükler, el yazmaları, mektuplar okunmadan yakılsın. Brod hiçbirini yakmadı.",
     "tags": ["#FranzKafka", "#MaxBrod", "#edebiyat"]},
    {"id": "balkon", "lines": (22, 27), "hook": "Babası onu gece *balkona* bıraktı",
     "title": "Babası onu gece balkona bıraktı… | Franz Kafka, Babaya Mektup",
     "desc": "Kafka, Babaya Mektup'ta çocukluğundan bir geceyi anlatır: Su istediği için babası onu yataktan alıp avluya bakan balkona bırakır. Son merci dediği baba, romanlarındaki ulaşılamayan mahkemeye dönüşür.",
     "tags": ["#FranzKafka", "#BabayaMektup", "#kitap"]},
    {"id": "bocek", "lines": (47, 54), "hook": "Böcek *çizilemez*",
     "title": "Kafka, Dönüşüm'ün kapağına böcek çizilmesini istemedi 🪲 | Franz Kafka",
     "desc": "Dönüşüm 1915'te kitap olarak basılırken Kafka yayıncısı Kurt Wolff'a yazdı: Böceğin kendisi çizilemez, uzaktan bile gösterilemez. Çünkü önemli olan Gregor'un ne olduğu değil, ailesinin gözünde neye dönüştüğü.",
     "tags": ["#FranzKafka", "#Dönüşüm", "#GregorSamsa"]},
    {"id": "josefk", "lines": (89, 92), "hook": "Otel onun adını *Josef K.* yazdı",
     "title": "Otel tahtasında adı Josef K. diye yazılmıştı… | Franz Kafka",
     "desc": "Ocak 1922'de Kafka dinlenmek için Spindlermühle'ye gitti. Adını açıkça yazmasına rağmen otelin tahtasında Josef K. yazıyordu: Dava'nın kahramanının adı. Aynı akşam Şato'ya başladı.",
     "tags": ["#FranzKafka", "#Dava", "#Şato"]},
]

NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"  # ana anlatıcı
PRONOUNCE_WITH_MULTILINGUAL = True
