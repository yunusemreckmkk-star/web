# -*- coding: utf-8 -*-
"""Sabahattin Ali mini dizisi, Bölüm 2: Aldırma Gönül (1930 – 1934).

Kaynak: Türkçe Vikipedi (Sabahattin Ali, Aldırma Gönül, Kuyucaklı Yusuf maddeleri; Korkmaz 1997, Bezirci 1987),
İngilizce Vikipedi (Sabahattin Ali). Şiir metinleri projects/sabahattinali ile aynı, karşılaştırılarak alınmış
metinlerdir; Sabahattin Ali'nin eserleri 2019'dan beri kamu malıdır.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SFX("waves", gain=0.55)
SIL(0.6)
V("sinop_prison", "in", focus=(0.5, 0.5))
CAP("Sinop Cezaevi · 1933")
L("1933. Karadeniz kıyısında, eski bir kalenin duvarları arasında bir cezaevi: Sinop.")
L("Koğuşlardan birinde genç bir mahkûm geceleri sabaha kadar kitap okuyor, gündüzleri bir sandığın üstünde yazı yazıyor.")
V("kogus", "in", focus=(0.45, 0.5))
L("Yirmi altı yaşında, öğretmenlikten atılmış bir genç bu. Suçu, bir şiir.")
Q("Dışarda deli dalgalar, gelip duvarları yalar; seni bu sesler oyalar, aldırma gönül, aldırma.",
  "Hapishane Şarkısı V", voice="narrator",
  show="Dışarda deli dalgalar / Gelip duvarları yalar; / Seni bu sesler oyalar, / Aldırma gönül, aldırma")
MUSIC("reveal")
V("sinop_wallphoto", "in", focus=(0.5, 0.45))
L("Bu dizeler bugün Sinop Cezaevi'nin duvarında, onun fotoğrafının yanında duruyor.")
L("Önceki bölümde Sabahattin Ali'nin yalnız geçen çocukluğunu ve Almanya yıllarını anlattık.")
L("Şimdi onu hapishaneler bekliyor. İkinci bölüm: Aldırma Gönül.", pause=0.8)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "İlk Soruşturma", "1930 – 1931")
MUSIC("dark")
V("galata_bridge", "in")
CAP("İstanbul")
L("Almanya'dan dönünce İstanbul'da, Yüksek Muallim Mektebi'nde kalıyor.")
L("Yanında, ileride Türk edebiyatının ve folklorunun önemli isimleri olacak gençler var: Pertev Naili Boratav, Orhan Şaik Gökyay ve Nihal Atsız.")
L("Şiirleri ve yazıları hem Nâzım Hikmet'in de yazdığı Resimli Ay dergisinde hem de arkadaşı Nihal Atsız'ın çıkardığı Atsız Mecmua'da yayımlanıyor.")
V("nazim", "in", focus=(0.5, 0.3))
L("Romantik öykülerden toplumsal konulara yöneliyor. Bu öyküleri okuyan Nâzım Hikmet ona şöyle diyecek:")
Q("Türk edebiyatında öykücü olarak yalnız sen varsın!", "Nâzım Hikmet", voice="narrator")
V("aydin1930", "in", focus=(0.5, 0.5))
L("Önce Bursa'nın Orhaneli ilçesine ilkokul öğretmeni olarak atanıyor. Aynı yılın Eylül ayında Almanca sınavını kazanıp Aydın Ortaokulu'na Almanca öğretmeni oluyor.")
CAP("Aydın · 1930")
L("Ama Aydın'da başı derde giriyor. Komünizm propagandası yaptığı iddiasıyla hakkında soruşturma açılıyor.")
V("galata_bridge", "in", focus=(0.5, 0.6))
L("1931 Mayıs'ında yargılanmak üzere İstanbul'a gönderiliyor. Mahkeme önce tutuksuz yargılanmasına karar veriyor. Ama soruşturma derinleşince tutuklanıyor.")
V("kuyucak1983", "right")
L("9 Eylül 1931'e kadar Aydın Hapishanesi'nde kalıyor.")
L("Orada Yusuf adında bir mahkûmla tanışıyor. Onun yaşadıkları, yıllar sonra ilk romanına dönüşecek: Kuyucaklı Yusuf.")
L("Serbest kalmasından yirmi bir gün sonra yeni bir görev geliyor: Konya Ortaokulu'nda Almanca öğretmenliği.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Bir Şiir, On Dört Ay", "1931 – 1933")
MUSIC("love")
V("konya1930", "in", focus=(0.5, 0.5))
CAP("Konya · 1930")
L("Konya'da bir aşk yaşıyor. Sevdiği genç kız için Çocuklar Gibi adlı şiirini yazıyor.")
L("Ama bu aşk da yarım kalacak.")
MUSIC("arrest")
SFX("knock", gain=0.8)
V("cell_doors", "in", focus=(0.5, 0.5))
L("22 Aralık 1932'de yeniden tutuklanıyor.")
L("Suçlama ağır. Bir toplantıda Memleketten Haber adlı bir şiir okuduğu, bu şiirde Atatürk'e ve İsmet İnönü'ye hakaret ettiği iddia ediliyor.")
Q("Hey anavatandan ayrılmayanlar, bulanık dereler durulmuş mudur?", "Memleketten Haber", voice="narrator",
  show="Hey anavatandan ayrılmayanlar / Bulanık dereler durulmuş mudur?")
L("Konya Asliye Ceza Mahkemesi onu bir yıl hapse mahkûm ediyor. Temyizde ceza iki ay daha artırılıyor: on dört ay.")
L("Konya Cezaevi'nden arkadaşı Ayşe Sıtkı'ya yazdığı mektupta, kendisini birkaç düşmanının ihbar ettiğini söylüyor.")
Q("Benim mesele, senin zannettiğin gibi fiyakalı bir zamanımda ağzımdan kaçırdığım sözlerin neticesi değildir. Aramın açıldığı bir iki namussuz başıma bu işi getirdi.",
  "Sabahattin Ali · Konya Cezaevi'nden mektup", voice="narrator")
V("portrait", "in", focus=(0.38, 0.3))
L("Atatürk'e de bir mektup yazıyor. Kendisini en çok üzen şeyin ceza değil, Atatürk'ün adının kişisel bir intikama alet edilmesi olduğunu söylüyor.")
L("29 Nisan 1933'te öğretmenlikten de çıkarılıyor. Ardından Sinop Cezaevi'ne gönderiliyor.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Aldırma Gönül", "1933 – 1934")
MUSIC("gazel")
SFX("waves", gain=0.4)
V("sinop_castle", "right")
CAP("Sinop")
L("Sinop Cezaevi, Karadeniz'e bakan eski kale duvarlarının içinde.")
L("Koğuş arkadaşları onu yıllar sonra şöyle anlatacak: Geceleri hep okuyor, gündüzleri bir sandığın üstünde yazıyordu.")
V("sinop_prison3", "in", focus=(0.5, 0.5))
L("Hapishanede tanıdığı insanlar öykülerine giriyor. Bir Şaka, Kanal, Kazlar, Bir Firar, Katil Osman ve Çaydanlık bu günlerin izlerini taşıyor.")
L("Şiirler de yazıyor. Onlara ad koymuyor, yalnızca numara veriyor: Hapishane Şarkısı, bir, iki, üç…")
V("kogus", "left")
L("Beşincisi, Türkçenin en çok bilinen şiirlerinden biri olacak.")
Q("Başın öne eğilmesin, aldırma gönül, aldırma. Ağladığın duyulmasın, aldırma gönül, aldırma.",
  "Hapishane Şarkısı V · Sinop, 1933", voice="narrator",
  show="Başın öne eğilmesin / Aldırma gönül, aldırma / Ağladığın duyulmasın, / Aldırma gönül, aldırma")
V("sinop_wall", "up")
L("Hapishane şarkıları, 1934'te yayımlanacak ilk şiir kitabı Dağlar ve Rüzgâr'da yer alacak.")
L("Bu şiir 1976'da bestelenecek. Ertesi yıl Edip Akbayram'ın sesiyle bütün Türkiye'ye yayılacak.")
Q("Kurşun ata ata biter, yollar gide gide biter, ceza yata yata biter, aldırma gönül, aldırma.",
  "Hapishane Şarkısı V", voice="narrator",
  show="Kurşun ata ata biter / Yollar gide gide biter; / Ceza yata yata biter; / Aldırma gönül, aldırma")
MUSIC("hope")
V("sinop_gate", "in", focus=(0.5, 0.5))
L("Ceza gerçekten de bitiyor. Cumhuriyet'in onuncu yılı için çıkarılan af sayesinde, on ay yedi günlük tutukluluğun ardından serbest kalıyor.")
V("ulus1930s", "right")
CAP("Ankara · 1930'lar")
L("Yeniden öğretmen olabilmek için Ankara'ya gidiyor. Ama kapılar kapalı. Kimse, Atatürk'e hakaretten hüküm giymiş birinin sorumluluğunu almak istemiyor.")
L("Sonunda Hasan Âli Yücel araya giriyor ve durumu Maarif Vekili Hikmet Bayur'a anlatıyor.")
L("Bakanla görüşmesini bir mektubunda anlatırken, ona şöyle dediğini yazıyor:")
Q("İkinci bir şiir yazmamı mı istiyorsunuz?", "Sabahattin Ali · Maarif Vekili Hikmet Bayur'a", voice="narrator")
V("bankalar", "left")
L("Bakan yine de onu göreve almıyor. Bir süre dayısının evinde kalıyor, küçük çeviriler yaparak geçiniyor.")
L("Bu bekleyişin ortasında, cezaevinden mektuplar yazdığı Ayşe Hanım'a bir mektubun sonuna not düşerek evlenme teklif ediyor. Ayşe Hanım teklifi bir şaka sayıp geri çeviriyor.")
V("ataturk", "in", focus=(0.5, 0.3))
L("1934'te ondan Atatürk için bir şiir yazması isteniyor. Varlık dergisinin 15 Ocak 1934 tarihli sayısında Benim Aşkım adlı şiiri yayımlanıyor.")
Q("Kısacası gönlümü verdim Ulu Gazi'ye, göğsümde şimdi yalnız onun aşkı yatıyor.", "Benim Aşkım · Varlık, 1934",
  voice="narrator", show="Kısacası gönlümü verdim Ulu Gazi'ye / Göğsümde şimdi yalnız onun aşkı yatıyor")
L("Bakanla yeniden görüşüyor. Komünist olmadığını kanıtlamak için yazılar yazdığını, Esirler adlı oyununun halkevlerinde sahneleneceğini anlatıyor.")
L("Sonunda Atatürk'ün izniyle, 1934 Mayıs'ında Maarif Vekâleti'nde bir göreve atanıyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("tension")
V("couple", "in", focus=(0.5, 0.42))
L("Bir sonraki bölümde: Sabahattin Ali hayatının kadınıyla evleniyor, ilk romanlarını yazıyor ve bir askerî çadırda, bugün milyonlarca kişinin okuduğu romanı kaleme alıyor.",
  pause=1.4)
V("ulus_night", "in", focus=(0.5, 0.5))
END()
L("Üçüncü bölümü kaçırmamak için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "SABAHATTİN ALİ", "subtitle": "Bölüm 2 · Aldırma Gönül", "years": "1930 – 1934", "image": "sinop_castle"}
END = {"name": "SABAHATTİN ALİ", "years": "Bölüm 2 · Aldırma Gönül"}
NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"
PRONOUNCE_WITH_MULTILINGUAL = True
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
CROP = {}
# TTS-only punctuation where the multilingual voice slipped into English or Spanish (subtitles and quote cards keep the text)
PRONOUNCE = {"yöneliyor. Bu": "yöneliyor; bu", "Hey anavatandan": "Hey ana vatandan", "yazıyor. Onlara": "yazıyor; onlara",
             "aldırma. Ağladığın": "aldırma; ağladığın"}

THUMB = {"image": "portrait", "crop": (0.0, 0.0, 0.62), "line1": "SABAHATTİN ALİ",
         "line2": ["BÖLÜM 2", "ALDIRMA GÖNÜL"], "tagline": "Bir şiir yüzünden 14 ay hapis"}

YOUTUBE = {
    "title": "Sabahattin Ali | Bölüm 2: Aldırma Gönül",
    "intro": [
        "Aydın'da komünizm propagandası suçlamasıyla tutuklandı, Konya'da bir şiir yüzünden on dört ay hapse mahkûm "
        "edildi. Sabahattin Ali mini dizisinin ikinci bölümünde Aydın ve Konya cezaevlerini, Sinop'ta yazılan "
        "Hapishane Şarkıları'nı, Aldırma Gönül'ün hikâyesini ve öğretmenliğe dönüş mücadelesini anlatıyoruz.",
        "Bölümler: 1 Yalnız Çocuk · 2 Aldırma Gönül · 3 Kürk Mantolu Madonna · 4 Kırık Gözlük.",
    ],
    "opening": "Giriş: Sinop Cezaevi",
    "closing": "Kapanış ve bir sonraki bölüm",
    "closing_cue": "tension",
    "question": "Aldırma Gönül'ü ilk kez kimin sesinden duydunuz? Yorumlarda yazın.",
    "hashtags": "#SabahattinAli #AldırmaGönül #SinopCezaevi #Belgesel #MiniDizi #TürkEdebiyatı",
    "tags": ["Sabahattin Ali", "Aldırma Gönül", "Hapishane Şarkısı", "Sinop Cezaevi", "Memleketten Haber",
             "Sabahattin Ali belgesel", "Sabahattin Ali mini dizi", "Kuyucaklı Yusuf", "Türk edebiyatı",
             "edebiyat belgeseli", "biyografi", "yazarım kimdir"],
    "file": "sabahattinali_bolum2",
}

SHORTS = [
    {"id": "aldirma_gonul_hikayesi", "lines": (31, 36), "hook": "Bu şiir *bir hapishanede* yazıldı",
     "title": "Aldırma Gönül, Sinop Cezaevi'nde yazıldı 🌊 | Sabahattin Ali, Bölüm 2",
     "desc": "Sabahattin Ali'nin Sinop Cezaevi'nde yazdığı Hapishane Şarkısı V'in hikâyesi.",
     "tags": ["#SabahattinAli", "#AldırmaGönül", "#şiir", "#minidizi"]},
]
