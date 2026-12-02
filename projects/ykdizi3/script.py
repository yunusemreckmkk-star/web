# -*- coding: utf-8 -*-
"""Yaşar Kemal mini dizisi, Bölüm 3: İnce Memed (1951 – 1971).

Kaynak: Türkçe ve İngilizce Wikipedia (Yaşar Kemal maddesi ve bibliyografyası), yazarın aktarılan sözleri.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SFX("waves", gain=0.4)
SIL(0.5)
V("akdamar", "in", focus=(0.5, 0.5))
CAP("Akdamar Adası, Van Gölü · 1951")
L("Yıl 1951. Kemal, Van Gölü'nün kıyısında; ailesinin otuz altı yıl önce terk etmek zorunda kaldığı topraklarda.")
L("Bir kayıkla Akdamar Adası'na geçiyor. Adada bin yıllık bir kilise var: Akdamar Kilisesi.")
SFX("heartbeat", gain=0.6)
V("akdamar2", "in", focus=(0.5, 0.45))
L("Ama adada onu sarsan bir manzarayla karşılaşıyor: kilisenin yıkımı başlamış.")
L("Hemen harekete geçiyor. Tanıdıklarına haber veriyor ve yıkımın durdurulmasına yardım ediyor.")
L("Kilise ayakta kalıyor ve yıllar sonra restore edilerek yeniden ziyaretçilere açılıyor.")
MUSIC("reveal")
V("wax", "in", focus=(0.42, 0.25))
L("O sırada adını kimsenin bilmediği genç bir yazar. Ama birkaç yıl içinde bütün Türkiye onu tanıyacak.")
L("Üçüncü bölüm: İnce Memed.", pause=0.8)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Yaşar Kemal Doğuyor", "1951 – 1955")
MUSIC("adventure")
V("galata1950", "up")
CAP("İstanbul · 1951")
L("Bu yolculuktan birkaç ay önce, İstanbul'da parasız bir genç. Bebek öyküsünü, Arif Dino aracılığıyla Cumhuriyet gazetesinin sahibi Nadir Nadi'ye ulaştırmış.")
L("Nadir Nadi'nin ona bir mektup yazacağını öğreniyor. Mektup, Maya Galerisi'ne gelecek.")
L("Kemal haftada bir iki kez galeriye uğruyor. Orada Sait Faik ve Sabahattin Eyüboğlu gibi isimlerle tanışıyor.")
Q("Nadir Beyden gelen mektubu elime alınca neredeyse sevincimden uçacaktım.", "Yaşar Kemal", voice="narrator")
V("karakoy", "left")
L("Nadir Nadi, onu görüşmek için gazeteye davet ediyor. Ama kapıdaki görevli kötü haberi veriyor: Nadir Bey Avrupa'ya gitmiş.")
L("Sonraki gidişlerinde de kapıdan çevriliyor. Sonunda nedenini anlıyor: üstü başı yüzünden içeri alınmıyor.")
L("Gazetenin karşısındaki bir dükkândan Nadir Nadi'yi telefonla arıyor ve olanları anlatıyor.")
L("Nadir Nadi ona çok güzel bir dili olduğunu söylüyor. Bebek gazetede tefrika edilecek; üstelik ona röportaj yazarlığı teklif ediliyor.")
L("İlk görev yeri: Diyarbakır.")
V("abidin", "in", focus=(0.5, 0.3))
CAP("Abidin Dino")
L("Yola çıkmadan önce Ankara'ya, Abidin Dino'nun yanına gidiyor. Dino'nun tavsiyesiyle yazılarını yeni bir adla imzalamaya karar veriyor: Yaşar Kemal.")
V("diyarbakir", "right")
CAP("Diyarbakır · 1951")
L("Diyarbakır'da tarihi surların çevresini geziyor. Dört sayfalık röportajını dört günde bitirip gazeteye yolluyor.")
V("van_castle", "in", focus=(0.5, 0.5))
CAP("Van")
L("Diyarbakır'dan sonra Van'a gidiyor. Röportajlarının yayımlanıp yayımlanmadığını bile bilmiyor.")
L("Van'da bindiği bir vapurda, bir yüzbaşının elindeki Cumhuriyet gazetesini istiyor. Röportajları Anadolu Notları başlığıyla yayımlanmış.")
L("İstanbul'a döndüğünde röportajlarının ses getirdiğini, artık birçok kişinin onu tanıdığını görüyor.")
V("typewriter", "in", focus=(0.5, 0.5))
SFX("pen", gain=0.5)
L("Gazete için röportajlar hazırlıyor. Anadolu'yu köy köy dolaşıyor; yoksulluğu, kuraklığı ve unutulmuş insanları anlatıyor.")
L("Yanan Ormanlarda Elli Gün, Çukurova Yana Yana, Dünyanın En Büyük Çiftliğinde Yedi Gün… Bu röportajlar okurları derinden etkiliyor.")
V("peribacalari", "in", focus=(0.5, 0.5))
L("Dünyanın En Büyük Çiftliğinde Yedi Gün ile 1955'te Gazeteciler Cemiyeti'nin ödülünü kazanıyor. Kapadokya'yı anlattığı Peri Bacaları da bu yılların ürünü.")
L("Gazetedeki yazılarını yıllar sonra Taş Çatlasa ve Baldaki Tuz adlı kitaplarda toplayacak.")
L("1952'de ilk öykü kitabı Sarı Sıcak yayımlanıyor. İçindeki Bebek öyküsü de daha önce bu gazetede tefrika edilmiş.")
MUSIC("love")
V("karakoy", "right")
L("Aynı yıl hayatının kadınıyla evleniyor: Thilda Serrero.")
L("Thilda, İstanbul'un köklü bir Sefarad Yahudi ailesinden geliyor. Dedesi, Sultan İkinci Abdülhamit'in başhekimi Jak Mandil Paşa.")
V("weirs", "in", focus=(0.5, 0.5))
L("Thilda, eşinin on yedi kitabını İngilizceye çevirecek ve ömür boyu onun en büyük destekçisi olacak.")
L("İngilizce konuşan okurlar, Yaşar Kemal'in romanlarının çoğunu onun çevirileriyle okuyacak.")
L("Evlilikleri neredeyse elli yıl sürecek. Bir oğulları oluyor: Raşit.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "İnce Memed", "1953 – 1956")
MUSIC("tension")
V("taurus_tufanbeyli", "right")
CAP("Toroslar")
L("Yaşar Kemal bir romana 1947'de başlamış ama yarım bırakmış.")
L("Bu romanı yazmasının nedeni, eşkıya olan amcasının oğlunun dağda vurulması.")
L("Bir ayrıntı daha: Bu hikâye önce bir film senaryosu olarak kaleme alınıyor. Senaryoyu isteyenlerle anlaşamayınca Yaşar Kemal onu roman olarak yazıyor.")
L("1953 ve 1954'te romanı sonunda bitiriyor. Roman, Cumhuriyet gazetesinde tefrika ediliyor.")
MUSIC("triumph")
V("taurus1973", "in", focus=(0.5, 0.5))
SFX("gallop", gain=0.5)
L("Kahramanı, Toroslar'ın yoksul bir köyünden ince, çelimsiz bir çocuk: Memed.")
L("Memed'in köyü, zalim Abdi Ağa'nın elinde. Köylüler onun tarlalarında çalışıyor, ürünlerinin çoğunu ona veriyor.")
L("Memed sevdiği kız Hatçe ile köyden kaçınca Abdi Ağa'nın öfkesi büyüyor. Memed sonunda silaha sarılıp dağa çıkıyor ve eşkıya oluyor.")
L("Ama sıradan bir eşkıya değil. Ağaların zulmüne karşı yoksul köylülerin umudu oluyor.")
L("Romandaki pek çok hikâye, Yaşar Kemal'in çocukluğunda dinlediklerinden geliyor. Ünlü Çakırdikeni hikâyesini ona Kadirli'den Remzi Bey anlatmış.")
V("taurus_clouds", "left")
L("1955'te İnce Memed kitap olarak yayımlanıyor ve büyük bir olay oluyor. 1956'da Varlık Roman Armağanı'nı kazanıyor.")
L("İlk çevirisi 1957'de Bulgarca yapılıyor. 1959'da ise Nâzım Hikmet onu Rusçaya çeviriyor.")
L("Roman, İngilizcede Memed, My Hawk adıyla yayımlanıyor ve Yaşar Kemal'e uluslararası bir ün kazandırıyor.")
L("İnce Memed'i bitirdikten sadece bir ay sonra yeni bir romana başlıyor: Teneke. Çukurova'nın çeltik ağalarını anlatan bu roman da 1955'te çıkıyor.")
Q("İki romanı arka arkaya okursak, o romanları ayrı ayrı yazarların yazdığını sanırız.", "Yaşar Kemal", voice="narrator")
L("Bu roman tiyatroya da uyarlanıyor. Yıllar sonra İtalyan besteci Fabio Vacchi onu bir operaya dönüştürecek; opera 2007'de Milano'daki La Scala'da sahnelenecek.")
COUNTER("40+ DİL")
L("İnce Memed zamanla kırktan fazla dile çevriliyor. 2017'de yüz kişilik bir jüri, onu Türk edebiyatının en iyi romanı seçiyor.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Dağın Öte Yüzü", "1960 – 1971")
MUSIC("hope")
V("workers1984", "right")
L("1960'larda Yaşar Kemal'in en verimli yılları başlıyor. Orta Direk, Yer Demir Gök Bakır ve Ölmez Otu romanlarıyla Dağın Öte Yüzü üçlemesini yazıyor.")
L("Bu romanlar, Toros köylülerinin her yıl pamuk toplamak için Çukurova'ya inişini anlatıyor.")
V("camp1972", "in", focus=(0.5, 0.5))
L("Yer Demir Gök Bakır'dan uyarlanan oyun, 1966'da Fransa'daki Nancy Tiyatro Festivali'nde birincilik ödülü kazanıyor.")
V("typewriter2", "in", focus=(0.5, 0.5))
L("1963'te Cumhuriyet gazetesinden ayrılıyor ve kendini tamamen romanlarına veriyor.")
L("Sinema için de yazıyor. Bu Vatanın Çocukları, Murad'ın Türküsü ve Ölüm Tarlası filmlerinin senaryolarını o kaleme alıyor.")
L("1967'de Köroğlu, Karacaoğlan ve Alageyik hikâyelerini Üç Anadolu Efsanesi adıyla yeniden yazıyor.")
MUSIC("arrest")
V("nomads_taurus", "right")
L("Siyasetten de uzak durmuyor. 1962'de Türkiye İşçi Partisi'ne katılıyor ve partinin yöneticilerinden biri oluyor. Partide sekiz yıl çalışıyor.")
Q("Halkın mutluluğunun önüne kim geçiyorsa ben sanatımla ve bütün hayatımla onun karşısındayım.", "Yaşar Kemal", voice="narrator")
L("1967'de arkadaşlarıyla birlikte Ant dergisini kuruyor.")
L("1969'da İnce Memed'in ikinci cildi yayımlanıyor.")
L("Ama 12 Mart 1971 muhtırasının ardından solcu yayınlara baskı başlıyor ve Ant dergisi kapatılıyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("tension")
V("agri", "in", focus=(0.5, 0.5))
L("Bir sonraki bölümde: Efsaneler, sürgün yılları, Nobel'in kapısı ve yetmiş bir yaşında girdiği bir mahkeme salonu.", pause=1.4)
END()
L("Son bölümü kaçırmamak için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "YAŞAR KEMAL", "subtitle": "Bölüm 3 · İnce Memed", "years": "1951 – 1971", "image": "taurus1973"}
END = {"name": "YAŞAR KEMAL", "years": "Bölüm 3 · İnce Memed"}
NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"
PRONOUNCE_WITH_MULTILINGUAL = True
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
CROP = {"wax": (0.38, 0.106, 0.18, 0.25), "cukurova1974": (0.0, 0.0, 0.07, 0.0)}
PRONOUNCE = {}

THUMB = {"image": "wax", "crop": (0.0, 0.03, 0.6), "line1": "YAŞAR KEMAL",
         "line2": ["BÖLÜM 3", "İNCE MEMED"], "tagline": "Bir gazeteci nasıl dünya yazarı oldu?"}

YOUTUBE = {
    "title": "Yaşar Kemal | Bölüm 3: İnce Memed (Mini Dizi)",
    "intro": [
        "Nadir Nadi'nin bir mektubu hayatını değiştirdi: Cumhuriyet gazetesine röportaj yazarı olarak giren genç Kemal, "
        "Abidin Dino'nun tavsiyesiyle yeni bir isim aldı: Yaşar Kemal. Mini dizinin üçüncü bölümünde Anadolu röportajlarını, "
        "Akdamar Kilisesi'nin yıkımını durdurmaya yardım edişini, Thilda ile evliliğini, İnce Memed'in doğuşunu ve "
        "Dağın Öte Yüzü üçlemesini anlatıyoruz.",
        "Bölümler: 1 Kekeme Çocuk · 2 Ağıtların Peşinde · 3 İnce Memed · 4 Ölene Kadar Aday.",
        "Not: Yaşar Kemal'in özgür lisanslı bir fotoğrafı bulunmadığından, yüzü Yılmaz Büyükerşen Balmumu Heykeller "
        "Müzesi'ndeki heykeliyle gösterilmiştir (fotoğrafta arka plandaki kitap kapakları kaldırılmıştır).",
    ],
    "opening": "Giriş: Akdamar Adası, 1951",
    "closing": "Kapanış ve son bölüm",
    "closing_cue": "tension",
    "question": "İnce Memed'i okudunuz mu? En sevdiğiniz sahne hangisi? Yorumlarda yazın.",
    "hashtags": "#YaşarKemal #İnceMemed #MiniDizi #Belgesel #TürkEdebiyatı #Edebiyat",
    "tags": ["Yaşar Kemal", "İnce Memed", "Yaşar Kemal mini dizi", "Thilda Kemal", "Akdamar Kilisesi", "Teneke",
             "Orta Direk", "Yer Demir Gök Bakır", "Ölmez Otu", "Cumhuriyet gazetesi", "Türk edebiyatı",
             "edebiyat belgeseli", "yazarım kimdir"],
    "file": "yasarkemal_bolum3",
}

SHORTS = [
    {"id": "akdamar", "lines": (0, 5), "hook": "Bin yıllık kilisenin *yıkımını* durdurmaya yardım etti",
     "title": "Yaşar Kemal, Akdamar Kilisesi'nin yıkılmasını durdurmaya yardım etti ⛪ | Bölüm 3",
     "desc": "1951'de Van Gölü'nde gördüğü manzara karşısında harekete geçen genç yazar.",
     "tags": ["#YaşarKemal", "#Akdamar", "#tarih", "#minidizi"]},
]
