# -*- coding: utf-8 -*-
"""Sabahattin Ali mini dizisi, Bölüm 3: Kürk Mantolu Madonna (1934 – 1943).

Kaynak: Türkçe Vikipedi (Sabahattin Ali, Kürk Mantolu Madonna, Kuyucaklı Yusuf, İçimizdeki Şeytan maddeleri;
Korkmaz 1997, Bezirci 1987), İngilizce Vikipedi (Madonna in a Fur Coat). Romandan alınan cümleler 1943 tarihli
ilk baskıdan (Remzi Kitabevi; Wikimedia Commons'ta kamu malı tarama) doğrulandı.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SFX("wind", gain=0.45)
SIL(0.6)
V("buyukdere1895", "in", focus=(0.45, 0.55))
CAP("Büyükdere, İstanbul")
L("1940'ın sonları. İkinci Dünya Savaşı yüzünden Türkiye seferberlik ilan etmiş. Sabahattin Ali yeniden askere alınmış.")
L("İstanbul'da, Büyükdere'deki bir çadırda, otuz üç yaşındaki bu asker bir hikâye yazıyor.")
L("Hikâye, Hakikat gazetesinde her gün bir bölüm olarak yayımlanıyor. Yazarı da her gün bir sonraki bölümü yetiştirmeye çalışıyor.")
V("portrait", "in", focus=(0.32, 0.3))
SFX("gallop", gain=0.6)
L("Bir gün attan düşüyor. Sağ bileği çatlıyor.")
L("Ama yazmayı bırakmıyor. Kolunu bir tenekede ısıtılan suyun içine sokup yazmaya devam ediyor.")
MUSIC("reveal")
V("kmm_cover", "in", focus=(0.5, 0.4))
L("Hikâye gazetede, Büyük Hikâye başlığıyla kırk sekiz bölüm halinde çıkıyor. Bugün onu başka bir adla tanıyoruz: Kürk Mantolu Madonna.")
L("Önceki bölümde, bir şiir yüzünden hapse giren Sabahattin Ali'nin Sinop günlerini anlattık. Üçüncü bölüm: Kürk Mantolu Madonna.",
  pause=0.8)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Aliye", "1932 – 1937")
MUSIC("love")
V("couple", "in", focus=(0.5, 0.42))
L("Sabahattin Ali, Aliye Hanım'la 1932 yazında İstanbul'da, bir eczacı dostunun evinde tanışmıştı.")
L("Aliye'nin ailesi bu evliliğe mesafeli. Damat adayının polis kayıtlarında sicili var.")
L("Ama Aliye'nin isteğiyle aile sonunda razı oluyor. 16 Mayıs 1935'te Kadıköy Evlendirme Dairesi'nde evleniyorlar.")
V("ulus1930s", "right")
CAP("Ulus, Ankara")
L("Ankara'ya yerleşiyorlar. Ulus'ta bir apartman dairesinde yeni bir hayat başlıyor.")
L("Maddi sıkıntılar azalınca yazmaya daha çok vakit buluyor. Varlık dergisinde Kağnı, Arap Hayri ve Pazarcı gibi öyküleri yayımlanıyor; Knut Hamsun gibi yazarlardan çeviriler yapıyor.")
L("Ardı ardına öykü kitapları çıkıyor: 1935'te Değirmen, 1936'da Kağnı, 1937'de Ses.")
V("signature", "in", mode="framed")
L("Soyadı Kanunu çıkınca ailesi Şenyuva soyadını alıyor. Ama o, babasının adını taşımak istiyor: Ali.")
L("Nüfus müdürlüğü buna izin vermeyince cevabı kısa oluyor: O hâlde Alı olsun.")
V("boulevard1937", "up", focus=(0.5, 0.5))
CAP("Ankara · 1937")
L("Otuz yaşında askerliğini İstanbul'da yapıyor. Aliye'yi de yanına alıyor. Askerliği sırasında, 1937'de kızları Filiz dünyaya geliyor. Filiz Ali ileride piyanist ve müzikbilimci olacak.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "İki Roman, İki Şeytan", "1937 – 1940")
MUSIC("hope")
V("kuyucak1983", "right")
CAP("Kuyucak, Aydın")
L("İlk romanı Kuyucaklı Yusuf, önce Tan gazetesinde tefrika ediliyor, 1937'de de kitap olarak basılıyor.")
L("Roman, Aydın'ın Kuyucak köyünde, anne ve babasının öldürülüşünü gören dokuz yaşındaki bir çocukla başlıyor.")
V("kazdaglari", "right")
L("Yusuf'u bir kaymakam evlat ediniyor. Edremit'te büyüyen Yusuf, kaymakamın kızı Muazzez'e âşık oluyor. Ama kasabanın zenginleri ve güçlüleri bu aşkın önüne dikiliyor.")
L("Edebiyat tarihçisi Berna Moran'a göre Türk romanında ezilen halkı ve köylüyü merkeze koyan romanların ilk örneği bu kitap.")
V("musiki", "in", focus=(0.5, 0.5))
CAP("Musiki Muallim Mektebi, Ankara")
L("Askerlik dönüşü Ankara'daki Musiki Muallim Mektebi'nde Türkçe öğretmeni oluyor. Daha sonra Devlet Konservatuvarı'nda, ünlü Alman tiyatro adamı Carl Ebert'in asistanlığını yapıyor.")
L("Çevresi genişliyor. Sabahattin Eyüboğlu, Azra Erhat ve Mediha Esenel gibi aydınlarla dost oluyor.")
V("galata_bridge", "in")
CAP("İstanbul")
L("1940'ta ikinci romanı çıkıyor: İçimizdeki Şeytan.")
L("İstanbul'da geçen roman, Ömer ile Macide'nin aşkını anlatıyor. Ömer, bütün zaaflarını içindeki bir şeytana yüklüyor. Ama sonunda yaptıklarının sorumluluğunun kendisinde olduğunu kabul ediyor.")
V("ulus_night", "in", focus=(0.5, 0.5))
L("Romanda, güçlü olanın zayıfı ezme hakkı olduğuna inanan karakterler üzerinden dönemin bazı aydın çevreleri eleştiriliyor. Kitap kısa sürede siyasi bir tartışmaya dönüşüyor.")
V("atsiz", "in")
L("Eski arkadaşı Nihal Atsız, bu romana cevap olarak bir kitap yayımlıyor: İçimizdeki Şeytanlar. Kitapta Sabahattin Ali'ye ağır suçlamalar yöneltiyor.")
L("İki eski arkadaş arasındaki bu kavga, birkaç yıl sonra mahkemeye taşınacak.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Kürk Mantolu Madonna", "1940 – 1943")
MUSIC("grief")
V("bankalar", "right")
L("Romanın adı başta başkaymış. Pertev Naili Boratav'a göre Yirmi Sekiz adlı bir öykü olarak başlamış. Cevdet Kudret ise yazarın bir ara Lüzumsuz Adam adını düşündüğünü, ama kulağa hoş gelmediği için vazgeçtiğini anlatıyor.")
L("Kürk Mantolu Madonna, Havranlı sessiz bir memurun, Raif Efendi'nin hikâyesi. Kimse onu fark etmiyor; kimse içinde ne olduğunu merak etmiyor.")
V("potsdamer_platz", "in", focus=(0.5, 0.5))
CAP("Berlin · 1920'ler")
L("Bir gün genç bir adam, Raif Efendi'nin siyah kaplı defterini okuyor. Ve hikâye, onun gençliğine, 1920'lerin Berlin'ine dönüyor.")
Q("Dünyanın en basit, en zavallı, hattâ en ahmak adamı bile, insanı hayretten hayrete düşürecek ne müthiş ve karışık bir ruha mâliktir!",
  "Kürk Mantolu Madonna · 1943", voice="narrator")
V("madonna", "in", focus=(0.5, 0.28))
L("Raif, Berlin'de bir sergide bir kadın portresinin önünde donakalıyor. Katalogda tablonun altında yalnızca üç kelime yazıyor: Maria Puder, Selbstporträt. Yani, kendi portresi.")
L("Bir gazete, tablodaki kadının Andrea del Sarto'nun Madonna delle Arpie tablosundaki Meryem'e şaşırtıcı derecede benzediğini yazıyor ve ona bir ad takıyor: Kürk Mantolu Madonna.")
V("wannsee", "right")
L("Raif ressam kadını buluyor. İkisi arasında tuhaf, kırılgan bir aşk başlıyor.")
Q("Nasıl oluyor da bir insan diğer bir insanı bu kadar çok mesut edebiliyor? İnsanın içinde ne müthiş kuvvetlerin saklı olması lâzım!",
  "Kürk Mantolu Madonna · 1943", voice="narrator")
L("Romanın Berlin'i, Sabahattin Ali'nin gençliğinde yaşadığı Berlin. Maria'nın izleri de o yıllarda.")
V("kmm_cover", "in", focus=(0.5, 0.45))
L("Roman 1943'te kitap olarak yayımlanıyor. İlk tepkilerden biri, Bursa Cezaevi'nde yatan Nâzım Hikmet'ten geliyor.")
V("nazim", "in", focus=(0.5, 0.3))
Q("Kürk Mantolu Madonna, ben bu kitabı hem sevdim, hem kızdım. Kitabın birinci kısmı bir harikadır.",
  "Nâzım Hikmet · Bursa Cezaevi'nden mektup, 1943", voice="narrator")
L("Ama eleştirmenlerin çoğu romanı sıradan bir aşk hikâyesi diye küçümsüyor. Kitap gerçek değerini ancak yıllar sonra bulacak.")
V("radio_house", "right")
CAP("Ankara · 1940'lar")
L("Sabahattin Ali artık tanınmış bir yazar. Ankara'da Türk Dil Kurumu'nda ve Tercüme Odası'nda çalışıyor, Kleist ve Hebbel gibi Alman yazarları Türkçeye çeviriyor.")
L("Ama ünü arttıkça düşmanları da çoğalıyor. Bir kesim onu tehlikeli bir komünist olarak görüyor. Bir kesim ise savunduğu fikirlere göre fazla rahat yaşadığını söylüyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("tension")
V("istranca", "right")
L("Bir sonraki bölümde: Eski bir arkadaşı onu vatan haini ilan ediyor. Sabahattin Ali dönemin en çok satan mizah gazetesini çıkarıyor, yeniden hapse giriyor ve son yolculuğuna çıkıyor.",
  pause=1.4)
END()
L("Son bölümü kaçırmamak için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "SABAHATTİN ALİ", "subtitle": "Bölüm 3 · Kürk Mantolu Madonna", "years": "1934 – 1943",
         "image": "potsdamer_platz"}
END = {"name": "SABAHATTİN ALİ", "years": "Bölüm 3 · Kürk Mantolu Madonna"}
NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"
PRONOUNCE_WITH_MULTILINGUAL = True
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
CROP = {}
# TTS-only punctuation where the multilingual voice slipped into English (subtitles keep the text)
PRONOUNCE = {"Selbstporträt": "Zelbst portre", "genişliyor. Sabahattin": "genişliyor; Sabahattin",
             "buluyor. İkisi": "buluyor; ikisi"}

THUMB = {"image": "portrait", "crop": (0.0, 0.0, 0.62), "line1": "SABAHATTİN ALİ",
         "line2": ["BÖLÜM 3", "KÜRK MANTOLU MADONNA"], "tagline": "Bir çadırda, kırık bilekle yazıldı"}

YOUTUBE = {
    "title": "Sabahattin Ali | Bölüm 3: Kürk Mantolu Madonna",
    "intro": [
        "Bir askerî çadırda, gazeteye günü gününe yetiştirerek yazdı; attan düşüp bileği çatladığında kolunu sıcak suya "
        "sokup yazmaya devam etti. Sabahattin Ali mini dizisinin üçüncü bölümünde Aliye Hanım'la evliliğini, Kuyucaklı "
        "Yusuf ve İçimizdeki Şeytan romanlarını ve Kürk Mantolu Madonna'nın doğuşunu anlatıyoruz.",
        "Bölümler: 1 Yalnız Çocuk · 2 Aldırma Gönül · 3 Kürk Mantolu Madonna · 4 Kırık Gözlük.",
        "Romandan alınan cümleler, Kürk Mantolu Madonna'nın 1943 tarihli ilk baskısından (Remzi Kitabevi) aktarılmıştır.",
    ],
    "opening": "Giriş: Büyükdere'deki çadır",
    "closing": "Kapanış ve bir sonraki bölüm",
    "closing_cue": "tension",
    "question": "Kürk Mantolu Madonna'yı okudunuz mu? En çok hangi sahnesi aklınızda kaldı? Yorumlarda yazın.",
    "hashtags": "#SabahattinAli #KürkMantoluMadonna #MariaPuder #RaifEfendi #Belgesel #MiniDizi #TürkEdebiyatı",
    "tags": ["Sabahattin Ali", "Kürk Mantolu Madonna", "Maria Puder", "Raif Efendi", "Kuyucaklı Yusuf",
             "İçimizdeki Şeytan", "Aliye Ali", "Sabahattin Ali belgesel", "Sabahattin Ali mini dizi",
             "Türk edebiyatı", "edebiyat belgeseli", "yazarım kimdir"],
    "file": "sabahattinali_bolum3",
}

SHORTS = [
    {"id": "kirik_bilekle", "lines": (0, 5), "hook": "Bu romanı *kırık bir bilekle* yazdı",
     "title": "Kürk Mantolu Madonna bir çadırda, kırık bilekle yazıldı ✍️ | Sabahattin Ali, Bölüm 3",
     "desc": "Sabahattin Ali, Kürk Mantolu Madonna'yı askerdeyken gazeteye günü gününe yetiştirdi.",
     "tags": ["#SabahattinAli", "#KürkMantoluMadonna", "#edebiyat", "#minidizi"]},
]
