# -*- coding: utf-8 -*-
"""Yaşar Kemal mini dizisi, Bölüm 4: Ölene Kadar Aday (1970 – 2015).

Kaynak: Türkçe ve İngilizce Wikipedia (Yaşar Kemal maddesi ve bibliyografyası), yazarın aktarılan sözleri.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("dark")
SIL(0.5)
V("typewriter2", "in", focus=(0.5, 0.5))
CAP("İstanbul · 1995")
L("1995, İstanbul. Devlet Güvenlik Mahkemesi'nde bir dava görülüyor.")
L("Duruşmaya yüzlerce kişi gelmiş. Aralarında Adalet Ağaoğlu, Erdal Öz ve Demirtaş Ceyhun gibi yazarlar var.")
SFX("knock", gain=0.6)
L("Hepsi tek bir kişi için orada. Sanık, yetmiş bir yaşında bir yazar. Suçu, bir dergide yayımlanan bir makalesi.")
MUSIC("reveal")
V("wax", "in", focus=(0.42, 0.25))
L("Bu yazar, dünyanın en çok okunan Türk yazarlarından biri: Yaşar Kemal.")
L("Önceki bölümde İnce Memed'in yazarının nasıl ünlendiğini anlattık. Son bölüm: Ölene Kadar Aday.", pause=0.8)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Efsaneler", "1970 – 1980")
MUSIC("yayla")
V("agri", "right")
CAP("Ağrı Dağı")
L("1970'lerde Yaşar Kemal, Anadolu'nun efsanelerine dönüyor.")
L("Ağrıdağı Efsanesi'nde bir halk destanını yeniden anlatıyor. Binboğalar Efsanesi'nde ise yerleşik hayata zorlanan göçebe Yörüklerin dramını yazıyor.")
V("yoruk_caravan", "left")
L("Demirciler Çarşısı Cinayeti ve Yusufçuk Yusuf ile Çukurova'nın ağalarını anlatan yeni bir seriye başlıyor.")
L("Serinin iki kitabı da aynı cümleyle açılıyor:")
Q("O iyi insanlar, o güzel atlara bindiler, çekip gittiler.", "Yaşar Kemal", voice="author")
V("anavarza_castle", "in", focus=(0.5, 0.5))
L("Üçlemenin son kitabı olması planlanan Anavarza ise hiç yayımlanmıyor.")
L("Demirciler Çarşısı Cinayeti, 1974'te Madaralı Roman Ödülü'nü kazanıyor.")
MUSIC("triumph")
V("stockholm", "in", focus=(0.5, 0.5))
CAP("Stockholm")
L("Adı artık Nobel Edebiyat Ödülü için anılıyor. 1973'te İsveçli iki edebiyatçı onu ödüle aday gösteriyor. Ertesi yıl son beş aday arasına giriyor.")
L("Nobel'e aday gösterilen ilk Türk yazar oluyor. Yıllar sonra bu konuda şöyle diyecek:")
Q("Ölene kadar da aday olacağım.", "Yaşar Kemal", voice="author")
L("1974'te kurulan Türkiye Yazarlar Sendikası'nın ilk genel başkanı oluyor.")
MUSIC("dark")
V("goteborg", "in", focus=(0.5, 0.5))
CAP("İsveç · 1970'lerin sonu")
L("1970'lerin sonunda Türkiye'de siyasi cinayetler artınca bir süre İsveç'e gidiyor ve orada yaklaşık iki yıl yaşıyor.")
L("Teneke romanından uyarlanan oyun, Göteborg'da neredeyse bir yıl sahnede kalıyor.")
V("typewriter2", "right")
L("1978'de Paris'te yeni bir romana başlıyor. İsveç'e gidince, yazdığı kırk sayfayı yırtıyor ve romanı yeniden yazıyor.")
V("van_nomads", "right")
L("Bu roman, 1980'de çıkan Yağmurcuk Kuşu. Birinci Dünya Savaşı'nda Van'dan Adana'ya göç eden bir ailenin hikâyesini anlatıyor.")
L("Kimsecik üçlemesinin ilk kitabı olan bu roman, yazarın kendi hayat hikâyesi olarak görülüyor.")
MUSIC("love")
V("fishing_boats", "right")
CAP("İstanbul")
L("1978'de İstanbul'un balıkçılarını anlatan Deniz Küstü yayımlanıyor.")
L("Aynı yıl çıkan Kuşlar da Gitti'de ise İstanbul'da kuş tutup satan çocukların hikâyesini anlatıyor.")
L("Bazı romanları filme de çekiliyor. Yılanı Öldürseler 1981'de, Yer Demir Gök Bakır 1987'de beyaz perdeye geliyor.")
L("Zamanla sekiz eseri tiyatro sahnesine, on iki eseri sinemaya uyarlanacak.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Kalemin Bedeli", "1984 – 1997")
MUSIC("triumph")
V("legion", "in", focus=(0.5, 0.5))
CAP("Paris · 1984")
L("1984'te Fransa onu Légion d'honneur nişanının komutanlık rütbesiyle onurlandırıyor.")
V("ustinov", "in", focus=(0.5, 0.3))
CAP("Peter Ustinov")
L("Aynı yıl İnce Memed'in üçüncü cildi çıkıyor. Ünlü oyuncu Peter Ustinov da romanı sinemaya uyarlıyor.")
V("taurus_clouds", "right")
CAP("Toroslar")
L("1987'de dördüncü cilt yayımlanıyor ve İnce Memed'in hikâyesi otuz iki yıl sonra tamamlanıyor.")
L("Başta beş cilt olarak tasarlanan seri, dört ciltte tamamlanıyor.")
V("wax", "in", focus=(0.42, 0.25))
L("1989'da, darbeden sonra kapanan Türk PEN Kulübü'nü yeniden açıyor ve başkanı oluyor.")
L("Aynı yıl Fransa'nın Sanat ve Edebiyat Nişanı'nı alıyor. 1991'de Strazburg Üniversitesi ona fahri doktora veriyor.")
MUSIC("dark")
V("typewriter", "in", focus=(0.5, 0.5))
L("1995'in başında Alman Der Spiegel dergisinde Yalanlar Seferi başlıklı bir makalesi yayımlanıyor.")
L("Makalede, Kürt meselesinde devletin yıllardır süren politikasını sert bir dille eleştiriyor.")
SFX("knock", gain=0.6)
L("Bölücülük propagandası suçlamasıyla Devlet Güvenlik Mahkemesi'nde yargılanıyor ve aralık ayında beraat ediyor.")
L("Ama İngiliz Index on Censorship dergisindeki bir başka yazısı başına iş açıyor. Yazının adı: Türkiye Üzerinde Kara Bulutlar.")
L("Bu yazısı yüzünden 1996'da bir yıl sekiz ay hapis cezasına çarptırılıyor. Ceza erteleniyor.")
L("Bu yazıların yer aldığı Düşünce Özgürlüğü ve Türkiye adlı kitap ise 1997'de, raflara çıktıktan iki gün sonra toplatılıyor.")
L("Yıllar sonra Avrupa İnsan Hakları Mahkemesi, bu davada ifade özgürlüğünün ihlal edildiğine karar veriyor.")
L("Bu davalar sırasında dünyanın dört bir yanından destek görüyor. 1996'da Human Rights Watch, ona baskıya karşı cesaret ödülünü veriyor.")
MUSIC("triumph")
V("paulskirche", "up")
CAP("Frankfurt · 1997")
SFX("applause", gain=0.5)
L("1997'de Frankfurt'ta, dünyanın en saygın ödüllerinden biri olan Alman Kitapçılar Birliği Barış Ödülü'nü alıyor.")
L("Onu törende ünlü Alman yazar Günter Grass takdim ediyor.")
L("Aynı yıl İsveç'te Stig Dagerman Ödülü'nü, İtalya'da Nonino Ödülü'nü kazanıyor.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Son Destan", "2001 – 2015")
MUSIC("grief")
V("ceyhan1984", "right")
L("2001'de, yaklaşık elli yıl hayatını paylaştığı Thilda'yı kaybediyor.")
L("2002'de, İstanbul Bilgi Üniversitesi'nde öğretim görevlisi olan Ayşe Semiha Baban ile evleniyor. Kalemini hiç bırakmıyor.")
V("weirs", "in", focus=(0.5, 0.5))
CAP("Marmara Denizi")
L("Ömrünün son yıllarını, Marmara'da bir adada geçen Bir Ada Hikâyesi adlı dört ciltlik romanına veriyor.")
L("Dizinin son cildi Çıplak Deniz Çıplak Ada, 2012'de yayımlanıyor. Yaşar Kemal o sırada neredeyse doksan yaşında.")
L("2010'da şiirlerini Bugünlere Bahar İndi adıyla topluyor. 2013'te son romanı Tek Kanatlı Bir Kuş çıkıyor.")
L("Aslında 1969'da yazdığı bu romanı, ancak kırk dört yıl sonra yayımlamaya karar veriyor.")
L("2008'de Cumhurbaşkanlığı Kültür ve Sanat Büyük Ödülü'nü alıyor; 2009'da da Çukurova Üniversitesi ona fahri doktora veriyor.")
L("2011'de Fransa, onu Légion d'honneur nişanının büyük subay rütbesine yükseltiyor.")
MUSIC("death")
V("tesvikiye", "in", focus=(0.5, 0.45))
CAP("İstanbul · 28 Şubat 2015")
L("Ocak 2015'te solunum yetmezliği nedeniyle hastaneye kaldırılıyor.")
SFX("bell", gain=0.6)
L("28 Şubat 2015'te, doksan bir yaşında hayata gözlerini yumuyor.")
L("Teşvikiye Camii'ndeki cenaze törenine binlerce kişi katılıyor. Törende eski Cumhurbaşkanı Abdullah Gül ve siyasi partilerin liderleri de var.")
V("zincirlikuyu", "right")
L("Zincirlikuyu Mezarlığı'nda, Thilda'nın yanında toprağa veriliyor.")
L("Ölümünün ardından gelen haftada kitaplarının satışı dört kat artıyor. Yeni kuşaklar Yaşar Kemal'i yeniden okumaya başlıyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("cotton1972", "in", focus=(0.5, 0.5), zoom=1.3)
L("Bir zamanlar camide babasının öldürülüşünü gören o kekeme çocuk, bütün bir halkın sesi oldu.")
V("taurus_karaisali", "right")
L("Çukurova'nın ırgatlarını, Toros'un eşkıyalarını, Yörükleri ve balıkçıları dünya edebiyatına taşıdı.")
V("wax", "in", focus=(0.42, 0.25), zoom=1.35)
Q("Benim için dünya bin çiçekli bir kültür bahçesidir; bir çiçeğin bile yok olmasını, dünya için büyük bir kayıp sayarım.",
  "Yaşar Kemal", voice="author")
L("Yaşar Kemal'in destanı, her yeni okurla yeniden anlatılmaya devam ediyor.", pause=1.6)
END()
L("Bu mini diziyi izlediğiniz için teşekkürler. Siz Yaşar Kemal'in hangi kitabını okudunuz? Yorumlarda bize yazın.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "YAŞAR KEMAL", "subtitle": "Bölüm 4 · Ölene Kadar Aday", "years": "1970 – 2015", "image": "agri"}
END = {"name": "YAŞAR KEMAL", "years": "1923 – 2015"}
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
         "line2": ["BÖLÜM 4", "ÖLENE KADAR ADAY"], "tagline": "Mini dizi · Nobel'den mahkeme salonuna"}

YOUTUBE = {
    "title": "Yaşar Kemal | Bölüm 4: Ölene Kadar Aday (Mini Dizi, Final)",
    "intro": [
        "Nobel'e aday gösterilen ilk Türk yazar, yetmiş bir yaşında Devlet Güvenlik Mahkemesi'nde yargılandı. "
        "Mini dizinin son bölümünde efsane romanlarını, İsveç yıllarını, Frankfurt'taki Barış Ödülü'nü ve "
        "Yaşar Kemal'in son destanını anlatıyoruz.",
        "Bölümler: 1 Kekeme Çocuk · 2 Ağıtların Peşinde · 3 İnce Memed · 4 Ölene Kadar Aday.",
        "Not: Yaşar Kemal'in özgür lisanslı bir fotoğrafı bulunmadığından, yüzü Yılmaz Büyükerşen Balmumu Heykeller "
        "Müzesi'ndeki heykeliyle gösterilmiştir (fotoğrafta arka plandaki kitap kapakları kaldırılmıştır).",
    ],
    "opening": "Giriş: Devlet Güvenlik Mahkemesi, 1995",
    "closing": "Kapanış: Yaşar Kemal'in mirası",
    "closing_cue": "finale",
    "question": "Siz Yaşar Kemal'in hangi kitabını okudunuz? Yorumlarda yazın.",
    "hashtags": "#YaşarKemal #MiniDizi #Belgesel #İnceMemed #Nobel #TürkEdebiyatı #Edebiyat",
    "tags": ["Yaşar Kemal", "Yaşar Kemal hayatı", "Yaşar Kemal mini dizi", "Yaşar Kemal Nobel", "Barış Ödülü",
             "Günter Grass", "Bir Ada Hikâyesi", "Deniz Küstü", "Binboğalar Efsanesi", "Türk edebiyatı",
             "edebiyat belgeseli", "yazarım kimdir"],
    "file": "yasarkemal_bolum4",
}

SHORTS = [
    {"id": "nobel", "lines": (12, 14), "hook": "\"Ölene kadar da *aday* olacağım\"",
     "title": "Nobel'e aday gösterilen ilk Türk yazar: \"Ölene kadar da aday olacağım\" 🏅 | Yaşar Kemal",
     "desc": "1973'te aday gösterildi, 1974'te son beş aday arasına girdi.",
     "tags": ["#YaşarKemal", "#Nobel", "#edebiyat", "#minidizi"]},
]
