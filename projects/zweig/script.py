# -*- coding: utf-8 -*-
"""Stefan Zweig belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py)."""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SFX("wind", gain=0.35)
SIL(0.6)
V("burn_historia", "in", focus=(0.5, 0.5))
SFX("fire", gain=0.8)
CAP("Berlin, Opera Meydanı · 10 Mayıs 1933")
L("10 Mayıs 1933 gecesi. Berlin'in göbeğindeki Opera Meydanı'nda binlerce öğrenci toplanmış.")
L("Ortada dev bir ateş yanıyor. Kamyonlarla getirilen binlerce kitap, birer birer alevlere atılıyor.")
V("burn_truck", "in", focus=(0.5, 0.5))
L("Öğrenciler ateşe kitap attıkça, yasaklanan yazarların adlarını haykırıyor. Kalabalık da onları alkışlıyor.")
V("burn_ba", "in", focus=(0.5, 0.5))
L("O gece yakılan kitaplar arasında, o yıllarda dünyada en çok okunan yazarlardan birinin kitapları da var.")
V("salzburg", "right")
L("O ise sınırın öte yanında, Avusturya'da. Kendi dilinde yazdığı kitapların, o dili konuşan insanlar tarafından yakıldığı haberini alıyor.")
L("Peki dünyanın en sevilen yazarlarından biri, nasıl olur da önce kitaplarını, sonra evini, vatanını ve sonunda her şeyini kaybeder?")
MUSIC("reveal")
V("setzer1927", "in", focus=(0.5, 0.3))
L("Bu adamın adı Stefan Zweig. Ve bu, kaybolan bir dünyanın en güzel tanığının hikâyesi.", pause=0.6)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Güvenliğin Altın Çağı", "1881 – 1904")
MUSIC("childhood")
V("vienna_parliament", "right")
CAP("Viyana · 1881")
L("28 Kasım 1881. Yer, Avusturya-Macaristan İmparatorluğu'nun görkemli başkenti Viyana.")
V("schottenring", "in", focus=(0.5, 0.5))
CAP("Doğduğu ev · Schottenring 14")
L("Varlıklı bir Yahudi ailenin ikinci oğlu dünyaya geliyor. Babası Moritz bir tekstil fabrikatörü, annesi Ida ise zengin bir bankacı ailesinden.")
L("Stefan, tiyatronun, müziğin ve edebiyatın her şeyden önemli sayıldığı bir şehirde büyüyor.")
L("Yıllar sonra, çocukluğunun bu dünyasını şöyle anlatacak:")
Q("Büyüdüğüm dönemi tek bir sözle anlatmam gerekse, şöyle derdim: Güvenliğin altın çağıydı.", "Dünün Dünyası · 1942",
  voice="narrator_slow", pause=0.8)
V("griensteidl", "in", focus=(0.5, 0.5))
CAP("Viyana kahvehaneleri")
L("Ama okuldaki dersler onu sıkıyor. Arkadaşlarıyla sıraların altında şiir okuyor, kahvehanelerde saatlerce edebiyat tartışıyor.")
V("zweig1900", "in", focus=(0.62, 0.25))
CAP("Stefan (ayakta) ve ağabeyi Alfred · 1900 civarı")
L("1901'de, henüz bir öğrenciyken ilk şiir kitabı yayımlanıyor: Gümüş Teller.")
V("herzl", "in", focus=(0.5, 0.3))
L("Viyana'nın en saygın gazetesi Neue Freie Presse'nin kültür sayfası da ona kapılarını açıyor. Yazılarını kabul eden editör, ileride siyasi Siyonizmin kurucusu olarak tanınacak olan Theodor Herzl.")
V("univ_vienna", "right")
CAP("Viyana Üniversitesi · 1904")
L("1904'te Viyana Üniversitesi'nde felsefe doktorasını tamamlıyor.")
L("Sonra dünyayı dolaşmaya başlıyor: Paris, Londra, Hindistan, Amerika... Üstelik cebinde bir pasaport bile olmadan.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Savaşa Karşı Bir Ses", "1914 – 1918")
MUSIC("dark")
V("vienna1914", "in", focus=(0.5, 0.5))
CAP("Viyana · 1914")
SFX("drumroll", gain=0.4)
L("1914 yazında Birinci Dünya Savaşı patlıyor. Viyana'nın sokaklarında insanlar bayraklar ve şarkılarla askerleri uğurluyor.")
L("Ama Zweig cepheye gönderilmiyor. Ona Savaş Arşivi'nde bir görev veriliyor.")
V("rolland", "in", focus=(0.5, 0.3))
L("Ama savaşın gerçek yüzünü gördükçe, kalbi barıştan yana atıyor. En yakın dostlarından biri, savaşa karşı çıktığı için kendi ülkesinde hain diye suçlanan Fransız yazar Romain Rolland.")
L("Birbirine düşman iki ülkenin iki yazarı, savaş boyunca mektuplaşmayı sürdürüyor.")
V("zurich", "right")
CAP("Zürih · 1918")
L("Zweig, savaşa karşı bir oyun yazıyor: Jeremias. Oyun 1918'de, tarafsız bir ülke olan İsviçre'de, Zürih'te sahneleniyor.")
L("Zweig, savaş bitene kadar İsviçre'de kalıyor.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Salzburg'daki Ev", "1919 – 1933")
MUSIC("hope")
V("fortress", "right")
CAP("Salzburg · 1919")
L("Savaş bitiyor ve Habsburg İmparatorluğu tarihe karışıyor. Zweig, Viyana'yı bırakıp Salzburg'a yerleşiyor.")
V("paschinger", "in", focus=(0.5, 0.5))
L("Kapuzinerberg tepesinde, şehre tepeden bakan eski bir köşkü evi yapıyor.")
V("friderike1922", "in", focus=(0.5, 0.35))
L("1920'de yazar Friderike ile evleniyor. Friderike, iki kızıyla birlikte bu eve taşınıyor.")
V("livingroom1922", "in", focus=(0.5, 0.5))
L("Bu ev kısa sürede Avrupa kültür hayatının buluşma noktalarından birine dönüşüyor. Dünyanın dört bir yanından yazarlar, besteciler ve sanatçılar kapısını çalıyor.")
V("nfp1922", "in", focus=(0.5, 0.3))
CAP("1 Ocak 1922")
L("1922'nin ilk günü, Neue Freie Presse'de bir öykü yayımlanıyor: Bilinmeyen Bir Kadının Mektubu.")
L("Bir kadın, hayatı boyunca gizlice sevdiği ünlü bir yazara uzun bir mektup yazıyor. Ama adam onu hiç hatırlamıyor.")
V("amok", "in", focus=(0.5, 0.4))
L("Ardından Amok Koşucusu, Bir Kadının Hayatından Yirmi Dört Saat ve Duyguların Karmaşası geliyor. Zweig, insan ruhunun en gizli tutkularını anlatan bir usta olarak tanınıyor.")
V("sternstunden", "in", focus=(0.5, 0.4))
CAP("1927")
L("1927'de, tarihin akışını değiştiren anları anlatan Yıldızın Parladığı Anlar'ı yayımlıyor. Kitap sonraki yıllarda yeni öykülerle genişleyecek; bunlardan biri de 1453'te İstanbul'un fethi.")
V("setzer1927", "in", focus=(0.5, 0.3), zoom=1.3)
L("Ardından Joseph Fouché ve Marie Antoinette biyografileri geliyor. Zweig artık dünyanın en çok çevrilen yazarlarından biri.")
V("weigel_mozart", "in", focus=(0.5, 0.4))
L("Bir tutkusu daha var: Mozart'tan Beethoven'a, büyük dâhilerin el yazmalarını topluyor. Bu koleksiyonun bir bölümü bugün Londra'daki British Library'de korunuyor.")

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "Kara Bulutlar", "1933 – 1935")
MUSIC("arrest")
V("burn_ba", "in", focus=(0.5, 0.5), zoom=1.3)
L("Ocak 1933'te Hitler Almanya'da iktidara geliyor. Birkaç ay sonra, o mayıs gecesi, Zweig'ın kitapları da ateşe atılıyor.")
V("paschinger", "in", focus=(0.5, 0.5), zoom=1.3)
CAP("Salzburg · Şubat 1934")
SFX("knock", gain=0.8)
L("Şubat 1934'te Avusturya'da iç çatışmalar çıkıyor. Bir gün polisler Zweig'ın Salzburg'daki evinin kapısını çalıyor. Evde silah arayacaklar.")
L("Hayatı boyunca barışı savunmuş bir yazarın evinde, silah aranıyor.")
L("Zweig o gün neyin yaklaştığını anlıyor. Bavullarını hazırlıyor ve Londra'ya gidiyor.")
V("strauss", "in", focus=(0.5, 0.3))
L("1935'te ünlü besteci Richard Strauss için yazdığı opera metni, Sessiz Kadın, Dresden'de sahneleniyor.")
L("Strauss, Yahudi yazarın adının afişlerden silinmesine izin vermiyor. Ama opera, yalnızca birkaç gösterimden sonra yasaklanıyor.")

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Sürgün", "1934 – 1940")
MUSIC("exile")
V("hallam", "in", focus=(0.5, 0.5))
CAP("Londra · 1934")
L("Londra'da yeni bir hayat kuruyor. İşlerine yardım etmesi için genç bir sekreter tutuyor: Lotte Altmann.")
L("Sessiz, çekingen ve ondan yirmi yedi yaş küçük.")
V("ostend", "in", focus=(0.5, 0.45))
CAP("Ostende · 1936")
L("1936 yazında Belçika'nın Ostende sahilinde, sürgündeki yazar dostlarıyla buluşuyor. Yanındaki adam, yoksulluk içindeki büyük romancı Joseph Roth. Zweig ona yıllarca maddi destek oluyor.")
L("Fotoğrafı çekenin Lotte olduğu düşünülüyor.")
V("erasmus", "in", focus=(0.5, 0.35))
L("Bu yıllarda yazdığı Rotterdamlı Erasmus'ta, fanatiklerin arasında sıkışıp kalan barışsever bir düşünürü anlatıyor. Okurlar bu kitapta Zweig'ın kendi portresini görüyor.")
MUSIC("dark")
V("anschluss", "in", focus=(0.5, 0.5))
CAP("Mart 1938")
L("Mart 1938'de Hitler'in orduları Avusturya'ya giriyor. Zweig'ın vatanı bir gecede haritadan siliniyor.")
L("Avusturya pasaportu artık geçersiz. Dünyanın en ünlü yazarlarından biri, şimdi vatansız bir mülteci.")
L("Yıllar sonra o eski dünyayı şöyle anacak:")
Q("1914'ten önce dünya bütün insanlara aitti. Herkes istediği yere gider, istediği kadar kalırdı. Ne izinler vardı ne de vizeler.",
  "Dünün Dünyası · 1942", voice="narrator_slow", pause=0.8)
V("bath", "right")
CAP("Bath · Eylül 1939")
L("Eşi Friderike'den ayrılıyor. Eylül 1939'da, İkinci Dünya Savaşı'nın ilk günlerinde, İngiltere'nin Bath kasabasında Lotte ile evleniyor.")
L("Savaş başlayınca İngiltere'de düşman yabancı sayılıyor. Hitler'den kaçan adam, şimdi Hitler'in vatandaşı muamelesi görüyor.")
V("freud", "in", focus=(0.5, 0.3))
L("Aynı ay, Londra'ya sığınmış olan dostu Sigmund Freud hayatını kaybediyor. Cenazesindeki veda konuşmasını Zweig yapıyor.")
V("hallam", "in", focus=(0.5, 0.45), zoom=1.3)
L("Aynı yıl, tek romanı Sabırsız Yürek yayımlanıyor: acımanın, insanı nasıl bir tuzağa sürükleyebileceğinin hikâyesi.")
V("blackbook", "in", focus=(0.5, 0.4))
L("1940'ta İngiliz vatandaşı oluyor. Ama Nazilerin, İngiltere'yi işgal ettiklerinde tutuklayacakları kişilerin gizli listesinde, onun adı ve Londra'daki adresi de yazılı.")
L("Haziran 1940'ta Alman orduları Paris'e giriyor. Zweig ve Lotte, okyanusu aşmaya karar veriyor.")

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Geleceğin Ülkesi", "1940 – 1941")
MUSIC("love")
SFX("waves", gain=0.5)
V("liner", "in", focus=(0.5, 0.5))
CAP("New York · 1940")
L("Önce New York'a, oradan da Brezilya'ya gidiyorlar.")
V("brazil1936", "in", focus=(0.5, 0.4))
CAP("Rio de Janeiro · 1936")
L("Zweig, Brezilya'yı 1936'daki ilk ziyaretinden tanıyor. O zaman bir devlet konuğu gibi karşılanmış, bu renkli ülkeye hayran kalmıştı.")
L("Farklı halkların ve kültürlerin bir arada yaşadığı bu ülke hakkında bir kitap yazıyor: Brezilya, Geleceğin Ülkesi.")
MAP()
L("Viyana'da başlayan yolculuk, okyanusun öte yanında sürüyor.", pause=2.6)   # rota çizilirken harita ekranda kalsın
V("petropolis_house", "in", focus=(0.5, 0.5))
CAP("Petrópolis · 1941")
L("1941'de, Rio'nun yakınındaki bir dağ kasabasına yerleşiyorlar: Petrópolis. Küçük bir ev kiralıyorlar; verandasından yemyeşil dağlar görünüyor.")
L("Zweig burada anılarını tamamlıyor: Dünün Dünyası. Kaybolan Avrupa'ya yazılmış bir veda.")
V("chess", "in", focus=(0.5, 0.5))
L("Ve son eserini yazıyor: Satranç.")
L("Buenos Aires'e giden bir gemide, dünya satranç şampiyonu gizemli bir yolcuyla karşılaşıyor: Doktor B.")
V("chess_woodcut", "in", focus=(0.5, 0.4))
L("Gestapo, Doktor B.'yi aylarca bir otel odasına kapatmış. Ne bir kitap, ne bir kalem, ne de konuşacak bir insan...")
L("Aklını kaybetmemek için, çaldığı bir satranç kitabındaki oyunları ezberlemiş ve kendi kendine satranç oynamış.")

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Uzun Gece", "1942")
MUSIC("grief")
V("brazil_cm3", "in", focus=(0.5, 0.35))
L("Ama Zweig, Petrópolis'in sessizliğinde huzur bulamıyor. Savaştan gelen haberler her geçen gün daha da kararıyor.")
L("Avrupa yanıyor. Dostları birer birer ölüyor ya da kayboluyor. Kitapları artık kendi dilinde okunamıyor.")
L("Altmış yaşında, yorgun ve umutsuz. Hayatına bir kez daha sıfırdan başlayacak gücü kendinde bulamıyor.")
V("declaracao", "in", focus=(0.5, 0.4))
CAP("Petrópolis · 22 Şubat 1942")
SFX("pen", gain=0.4)
L("22 Şubat 1942'de kısa bir mektup yazıyor. Kendisine kucak açan Brezilya'ya teşekkür ediyor.")
L("Ve mektubunu şu sözlerle bitiriyor:")
Q("Bütün dostlarımı selamlıyorum! Uzun gecenin ardından şafağı görmek onlara nasip olsun! Ben, fazlasıyla sabırsız biri olarak, onlardan önce gidiyorum.",
  "Stefan Zweig · Petrópolis, 22 Şubat 1942", voice="letter", pause=1.0)
SFX("bell", gain=0.5)
L("O gece Stefan ve Lotte, birlikte hayatlarına son veriyorlar. Lotte henüz otuz üç yaşındaydı.")
V("petropolis_house", "in", focus=(0.5, 0.5), zoom=1.3)
L("İkisi de Petrópolis'te, yan yana toprağa veriliyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("welt", "in", focus=(0.5, 0.45))
L("Zweig'ın ölümünden birkaç ay sonra Dünün Dünyası ve Satranç yayımlanıyor. İkisi de bugün yirminci yüzyıl edebiyatının klasikleri arasında.")
V("setzer1927", "in", focus=(0.5, 0.3), zoom=1.3)
L("Onun öyküleri defalarca sinemaya uyarlanıyor. 2014'te Wes Anderson, Büyük Budapeşte Oteli filmini onun yazılarından esinlenerek çekiyor.")
L("Türkiye'de ise Satranç'ın onlarca farklı baskısı var. Zweig, bugün de en sevilen yazarlardan biri.")
V("burn_historia", "in", focus=(0.5, 0.5), zoom=1.3)
L("Zweig'ın göremediği şafak, üç yıl sonra geldi. 1945'te savaş bitti. Onu susturmak isteyenlerin yaktığı kitaplar ise, bugün hâlâ dünyanın dört bir yanında okunuyor.")
V("zweig1900", "in", focus=(0.63, 0.2), zoom=1.3)
L("Kaybolan bir dünyanın tanığı olan bu adam, anılarını şu sözlerle bitirmişti:")
Q("Her gölge, aslında ışığın da çocuğudur. Aydınlığı ve karanlığı, savaşı ve barışı, yükselişi ve çöküşü yaşamış olan, ancak o gerçekten yaşamıştır.",
  "Dünün Dünyası · 1942", pause=1.6)
END()
L("Siz Stefan Zweig'ın hangi kitabını okudunuz? Yorumlarda bize yazın. Yeni belgeseller için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "STEFAN ZWEIG", "subtitle": "Dünün Dünyası", "years": "1881 – 1942", "image": "setzer1927"}
END = {"name": "STEFAN ZWEIG", "years": "1881 – 1942"}
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
NARRATOR_RATE = "+6%"
CROP = {"strauss": (0.125, 0.10, 0.14, 0.095)}

# William yabancı isimleri (Stefan Zweig, Neue Freie Presse, Petrópolis...) kendi dillerinde okur. Buraya yalnızca
# okunuş düzeltmeleri girer; ekrandaki ve altyazıdaki yazım değişmez.
PRONOUNCE = {
    "Doktor B.'yi": "Doktor Be'yi", "Doktor B.": "Doktor Be.",
    "Viyana'nın": "Viyananın",   # "Viyana'nın" kesmeyle okunurken "Vienna"ya kayıyor
}

MAP = {
    "title": "Viyana'dan Petrópolis'e · 1881 – 1942",
    "footer": "",     # şehir adları başlığın hemen altına düştüğü için alt yazı yok
    "route": [("Viyana", 16.37, 48.21, "below"), ("Londra", -0.13, 51.51), ("New York", -74.0, 40.71),
              ("Petrópolis", -43.18, -22.51, "right")],
    "texts": [("Atlas Okyanusu", -35, 28), ("Afrika", 18, 8), ("Kuzey Amerika", -104, 38)],
    "proj": {"lon0": -80.0, "lat0": 56.0, "x0": 566, "y0": 232, "scale": 7.7, "kx": 1.0},
    "grid": {"lon": (-80, 20, 20), "lat": (-20, 50, 10)},
    "curve": -0.08,
}

THUMB = {"image": "setzer1927", "crop": (0.0, 0.04, 0.88), "max_w": 780, "line1": "STEFAN ZWEIG",
         "line2": ["ŞÖHRETTEN", "SÜRGÜNE"], "tagline": "Satranç'ın yazarının trajik hikâyesi"}

YOUTUBE = {
    "title": "Stefan Zweig: Kitapları Yakılan, Vatanını Kaybeden Yazar | Satranç'ın Yazarı (Belgesel)",
    "intro": [
        "1930'larda dünyanın en çok çevrilen yazarlarından biriydi. 1933'te kitapları Berlin'de ateşe atıldı; birkaç yıl "
        "içinde evini, vatanını ve pasaportunu kaybetti. O adam Stefan Zweig'dı.",
        "Viyana'daki \"güvenliğin altın çağı\"ndan Salzburg'daki eve, Bilinmeyen Bir Kadının Mektubu'ndan Yıldızın "
        "Parladığı Anlar'a; kitap yakmaları, Londra'daki sürgün, Brezilya ve Satranç... Dünün Dünyası'nın yazarının hayatı.",
    ],
    "opening": "Giriş: Berlin, 10 Mayıs 1933",
    "closing": "Kapanış: Stefan Zweig'ın mirası",
    "closing_cue": "finale",
    "question": "Siz Stefan Zweig'ın hangi kitabını okudunuz? Yorumlarda yazın.",
    "note": "Bu belgesel, Zweig'ın hayatının trajik sonunu da anlatıyor. Zor bir dönemden geçiyorsanız, güvendiğiniz "
            "biriyle ya da bir uzmanla konuşmaktan çekinmeyin; acil durumlarda 112'yi arayabilirsiniz.",
    "hashtags": "#StefanZweig #Belgesel #Satranç #DününDünyası #Edebiyat #Biyografi #AvusturyaEdebiyatı",
    "tags": ["Stefan Zweig", "Stefan Zweig hayatı", "Stefan Zweig belgesel", "Satranç", "Dünün Dünyası",
             "Bilinmeyen Bir Kadının Mektubu", "Yıldızın Parladığı Anlar", "Amok Koşucusu", "Sabırsız Yürek",
             "Stefan Zweig sözleri", "Avusturya edebiyatı", "edebiyat belgeseli", "biyografi", "yazarım kimdir"],
    "file": "zweig",
}

SHORTS = [
    {"id": "kitap_yakma", "lines": (0, 6), "hook": "Kitapları *ateşe* atılan yazar",
     "title": "Kitapları Berlin'de ateşe atılan dünyaca ünlü yazar 🔥 | Stefan Zweig",
     "desc": "10 Mayıs 1933 gecesi Berlin'de yakılan kitaplar arasında Stefan Zweig'ın kitapları da vardı.",
     "tags": ["#StefanZweig", "#edebiyat", "#tarih"]},
    {"id": "silah_aramasi", "lines": (33, 36), "hook": "Barışsever yazarın evinde *silah* aradılar",
     "title": "Barışsever yazarın evinde silah aradılar… | Stefan Zweig",
     "desc": "Şubat 1934'te polis Zweig'ın Salzburg'daki evini aradı; Zweig aynı gün sürgünün yaklaştığını anladı.",
     "tags": ["#StefanZweig", "#edebiyat", "#tarih"]},
    {"id": "vatansiz", "lines": (44, 47), "hook": "Bir gecede *vatansız* kalan yazar",
     "title": "“1914'ten önce dünya herkese aitti” | Stefan Zweig",
     "desc": "1938'de Avusturya ilhak edilince Zweig'ın pasaportu geçersiz oldu. Dünün Dünyası'ndan bir hatıra.",
     "tags": ["#StefanZweig", "#DününDünyası", "#edebiyat"]},
    {"id": "satranc", "lines": (60, 63), "hook": "*Satranç* kitabının hikâyesi",
     "title": "Satranç'taki Doktor B.'nin hikâyesi ♟️ | Stefan Zweig",
     "desc": "Zweig'ın Petrópolis'te yazdığı son eser Satranç, Gestapo'nun bir otel odasına kapattığı bir adamı anlatır.",
     "tags": ["#StefanZweig", "#Satranç", "#kitap"]},
]

NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"  # ana anlatıcı
PRONOUNCE_WITH_MULTILINGUAL = True
