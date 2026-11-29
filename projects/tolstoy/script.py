# -*- coding: utf-8 -*-
"""Lev Tolstoy belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py).

Anlatıcı: William (çok dilli). Rusça isimler Türkçe yazımla verildi; İngilizce okunan kelimeler PRONOUNCE ile Türkçe yazıma çevrildi.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
FX("snow")
SFX("wind", gain=0.6)
SIL(0.6)
V("yasnaya", "in", focus=(0.5, 0.5))
CAP("Yasnaya Polyana, Rusya · 28 Ekim 1910")
L("28 Ekim 1910, gece yarısı. Rusya'da, Yasnaya Polyana adlı malikânede, seksen iki yaşında bir adam karanlıkta yatağından kalkıyor.")
L("Karısı uyanmasın diye fısıltıyla konuşuyor, birkaç parça eşya topluyor. Sonra doktoruyla birlikte gizlice evden kaçıyor.")
V("prokudin", "in", focus=(0.5, 0.3))
L("Bu adam, dünyanın en ünlü yazarlarından biri. Bir kont. Büyük bir servete ve milyonlarca okura sahip.")
L("Ama artık hiçbiri onu mutlu etmiyor. Kalan günlerini, sade bir köylü gibi yaşamak istiyor.")
SFX("train", gain=0.7)
V("astapovo_station", "right")
L("Birkaç gün sonra trende zatürreye yakalanıyor ve küçük bir istasyonda, Astapovo'da trenden indiriliyor.")
V("astapovo_house", "in", focus=(0.5, 0.5))
L("Ve bütün dünyanın gözü bu küçük istasyon binasına çevriliyor. İstasyona gazeteciler, fotoğrafçılar ve kameramanlar akın ediyor.")
FX("snow", on=False)
MUSIC("reveal")
V("kramskoi", "in", focus=(0.5, 0.3))
L("Bu adam Lev Tolstoy. Savaş ve Barış'ın, Anna Karenina'nın yazarı. Ve bu, onun kendi romanlarından bile daha çalkantılı hayatının hikâyesi.", pause=0.6)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Yeşil Değnek", "1828 – 1851")
MUSIC("childhood")
V("family_circle", "in", focus=(0.5, 0.5))
CAP("Yasnaya Polyana · 1828")
L("Hikâye 1828'de, aynı malikânede başlıyor. Lev Nikolayeviç Tolstoy, köklü bir soylu ailenin dördüncü oğlu olarak dünyaya geliyor.")
L("Annesi o henüz iki yaşına basmadan ölüyor. Dokuz yaşında da babasını kaybediyor ve akrabaları tarafından büyütülüyor.")
V("yasnaya", "left")
L("Ağabeyi Nikolay, küçük kardeşlerine bir sır anlatıyor: Bahçedeki bir uçurumun kenarına yeşil bir değnek gömülü. Üzerinde, bütün insanları mutlu edecek sır yazılı.")
L("Küçük Lev duygusal, çabuk ağlayan bir çocuk. Kardeşleri ona ağlak Lyova diye takılıyor.")
L("Ama yeşil değnek hikâyesine hayatı boyunca inanacak.")
MUSIC("dark")
V("lev1848", "in", focus=(0.5, 0.3))
CAP("Kazan · 1844")
L("Kazan Üniversitesi'ne giriyor ama diploma almadan bırakıyor. Sonra kumara başlıyor, borçlanıyor ve eğlence hayatına dalıyor.")
L("Bir yandan da günlüğüne kendini düzeltmek için uzun kurallar listeleri yazıyor. Ve neredeyse hepsini çiğniyor.")
L("Kumar borçları yüzünden, yıllar sonra doğduğu evi bile satacak. Ev sökülüp başka bir köye taşınacak.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Savaşın Yüzü", "1851 – 1856")
MUSIC("adventure")
V("roubaud_caucasus", "right")
CAP("Kafkasya · 1851")
L("1851'de ağabeyiyle birlikte Kafkasya'ya gidiyor ve orduya katılıyor. Dağlarda, çatışmaların arasında ilk kitabını yazıyor: Çocukluk.")
V("tolstoi1855", "in", focus=(0.5, 0.3))
L("Kitabı yalnızca adının baş harfleriyle bir dergiye gönderiyor. Yayımlanınca Rus edebiyat çevreleri bu gizemli yazarın kim olduğunu merak ediyor.")
MUSIC("arrest")
V("uniform1854", "in", focus=(0.5, 0.3))
CAP("Sivastopol · 1854")
SFX("cannon", gain=0.7)
L("Kırım Savaşı patlıyor. Tolstoy, kuşatma altındaki Sivastopol'da bir topçu subayı olarak savaşıyor.")
V("sevastopol_pan", "pan", mode="pan")
L("Gördüğü dehşeti Sivastopol Hikâyeleri'nde anlatıyor. Savaşın kahramanlık değil, kan ve çamur olduğunu gösteren bu yazılar Rusya'yı sarsıyor.")
V("writers1856", "in", focus=(0.6, 0.4))
L("Savaştan sonra Petersburg'a ünlü bir yazar olarak dönüyor. Turgenyev gibi büyük isimlerle aynı masaya oturuyor; ama kavgacı ve aykırı tavırlarıyla herkesi yoruyor.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Sofya", "1857 – 1862")
MUSIC("dark")
V("tolstoi1862", "in", focus=(0.5, 0.3))
L("1857'de Avrupa'yı geziyor. Paris'te halka açık bir giyotin idamını izliyor ve derinden sarsılıyor. Hiçbir devlete hizmet etmeyeceğini yazıyor.")
V("yasnaya", "in", focus=(0.4, 0.5), zoom=1.3)
L("Yasnaya Polyana'ya dönünce köylü çocukları için bir okul açıyor ve onlar için kendi ders kitaplarını yazıyor.")
MUSIC("love")
V("sofya1862", "in", focus=(0.5, 0.35))
CAP("1862")
L("1862'de, kendisinden on altı yaş küçük Sofya Andreyevna ile evleniyor. Sofya on sekiz, Tolstoy otuz dört yaşında.")
L("Düğünden önce ona günlüklerini okutuyor. Geçmişindeki bütün ilişkileri, bütün günahları... Genç Sofya yıkılıyor; ama onunla evleniyor.")
V("sofya_lev1862", "in", focus=(0.5, 0.35))
L("Bu, edebiyat tarihinin en tutkulu ve en fırtınalı evliliklerinden biri olacak. On üç çocukları dünyaya gelecek.")

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "Savaş ve Barış", "1863 – 1869")
MUSIC("triumph")
V("pasternak_napoleon", "in", focus=(0.5, 0.45))
CAP("Yasnaya Polyana · 1863")
L("Evliliğin mutlu ilk yıllarında Tolstoy dev bir romana başlıyor: Napolyon'un Rusya'yı işgalini ve beş soylu ailenin hayatını anlatan Savaş ve Barış.")
V("manuscript_wp", "right")
L("Beş yüzden fazla karakter, binlerce sayfa. Tolstoy bazı bölümleri defalarca baştan yazıyor.")
V("sofya1867", "in", focus=(0.5, 0.35))
L("Sofya ise her gece, onun okunması neredeyse imkânsız el yazısını mum ışığında defalarca temize çekiyor.")
V("pasternak_fire", "in", focus=(0.5, 0.5))
L("Moskova'nın yangını, Borodino Savaşı, Nataşa'nın ilk balosu... Roman, savaşın en büyük sahnelerinden insan kalbinin en küçük kıpırtılarına kadar her şeyi anlatıyor.")
V("pasternak_rostova", "in", focus=(0.5, 0.4))
L("1869'da tamamlandığında, dünya edebiyatının belki de en büyük romanı ortaya çıkıyor. Tolstoy ise ilginç bir şekilde, bunun bir roman olmadığını söyleyecek.")

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Anna Karenina", "1873 – 1886")
MUSIC("grief")
V("vrubel_anna", "in", focus=(0.5, 0.4))
L("Ardından ikinci başyapıtı geliyor: Anna Karenina. Kocasını ve oğlunu bir aşk uğruna bırakan bir kadının trajedisi.")
V("anna_manizer", "in", focus=(0.5, 0.4))
L("Romanın fikri gerçek bir trajediden doğuyor. 1872'de, Yasnaya Polyana yakınlarında genç bir kadın, terk edildiği için kendini bir trenin altına atıyor. Tolstoy, kadının cansız bedenini kendi gözleriyle görüyor.")
L("Roman, edebiyatın en ünlü ilk cümlelerinden biriyle açılıyor:")
Q("Bütün mutlu aileler birbirine benzer; her mutsuz ailenin ise kendine özgü bir mutsuzluğu vardır.", "Anna Karenina · 1877", pause=1.0)
MUSIC("dark")
V("tolstoi1887", "in", focus=(0.5, 0.3))
L("Ama tam zirvedeyken Tolstoy derin bir bunalıma düşüyor. Elli yaşında, şöhretin, servetin ve kalabalık bir ailenin ortasında, hayatın anlamını sorguluyor.")
L("Kendine zarar vermekten korktuğu için ipleri saklıyor, ava tüfekle çıkmayı bırakıyor.")
V("repin_study", "in", focus=(0.5, 0.5))
L("Bu sorgulamadan, ölümle yüzleşen bir adamın hikâyesi doğuyor: İvan İlyiç'in Ölümü.")

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Köylü Kont", "1881 – 1909")
MUSIC("hope")
V("ploughing", "right")
L("Tolstoy cevabı, kilisenin dışında, İsa'nın öğütlerinin özünde buluyor: Kötülüğe şiddetle karşılık vermemek, sade yaşamak, başkaları için çalışmak.")
V("barefoot", "up")
L("Bir kont olmasına rağmen köylü gibi giyiniyor, tarlada çift sürüyor, kendi ayakkabılarını dikiyor. Etten tamamen vazgeçiyor. Altmış yedi yaşında bisiklete binmeyi bile öğreniyor.")
V("prokudin_study", "in", focus=(0.5, 0.5))
L("Sade insanlar için kısa öyküler yazıyor. Bunlardan biri, bugün Türkiye'de de çok sevilen İnsan Ne İle Yaşar.")
V("synod", "in", focus=(0.5, 0.4))
CAP("1901")
L("Bu fikirler Rus Ortodoks Kilisesi'ni öfkelendiriyor. 1901'de Tolstoy kiliseden aforoz ediliyor. Nobel Edebiyat Ödülü'ne defalarca aday gösteriliyor; ama hiç kazanmıyor.")
MUSIC("arrest")
V("crimea1902", "in", focus=(0.5, 0.4))
L("En büyük çatışma ise evin içinde yaşanıyor. Tolstoy eserlerinin telif haklarından vazgeçmek, servetini dağıtmak istiyor. Kalabalık bir aileyi geçindirmeye çalışan Sofya ise buna karşı çıkıyor.")
L("Kırk yılı aşkın evlilikleri, kıskançlık, kavgalar ve gizlice tutulan günlüklerle dolu bir savaşa dönüşüyor.")
MUSIC("love")
V("chekhov", "in", focus=(0.5, 0.35))
L("Bu yıllarda Tolstoy, Rusya'nın yaşayan efsanesi. Çehov ve Gorki gibi genç yazarlar onu ziyarete geliyor.")
V("gandhi_letter", "in", focus=(0.5, 0.4))
L("Uzak Güney Afrika'da ise bir avukat, onun şiddetsizlik fikirlerinden ilham alıyor ve ona mektuplar yazıyor. Bu avukatın adı Mohandas Gandi.")
V("gandhi", "in", focus=(0.5, 0.3))
L("Gandi, Güney Afrika'da kurduğu çiftliğe Tolstoy'un adını veriyor.")

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Astapovo", "1910")
MUSIC("death")
V("wife1910", "in", focus=(0.5, 0.35))
L("Ekim 1910. Tolstoy seksen iki yaşında. Evdeki gerginlik artık dayanılmaz hale gelmiş.")
FX("snow")
SFX("wind", gain=0.5)
V("granddaughter", "in", focus=(0.5, 0.35))
L("28 Ekim gecesi, Sofya'nın çalışma odasında kâğıtlarını karıştırdığını duyuyor. Ve o gece gitmeye karar veriyor.")
L("Karısına bir veda mektubu bırakıyor:")
Q("Benim yaşımdaki yaşlıların yaptığını yapıyorum: hayatımın son günlerini yalnızlık ve sessizlik içinde geçirmek için dünyevi hayattan ayrılıyorum.",
  "Lev Tolstoy · Sofya'ya veda mektubu, 1910", voice="letter", pause=1.0)
MAP()
L("Önce Optina Manastırı'na gidiyor. Sonra güneye, üçüncü sınıf bir vagonda yola devam ediyor.")
SFX("train", gain=0.6)
V("death_house", "in", focus=(0.5, 0.5))
L("Ama trende ağır hastalanıyor ve Astapovo istasyon şefinin evinde yatağa düşüyor.")
V("astapovo_house", "in", focus=(0.5, 0.5), zoom=1.3)
L("Haberi alan Sofya istasyona koşuyor; ama içeri alınmıyor. Kocasını ancak pencereden görebiliyor.")
FX("snow", on=False)
V("telegram", "in", focus=(0.5, 0.5))
SFX("bell", gain=0.6)
L("7 Kasım 1910'da Lev Tolstoy hayata gözlerini yumuyor. Son sözlerinden birinin şu olduğu anlatılır: Hakikati... çok seviyorum.")
V("funeral_carts", "right")
L("Cenazesine binlerce köylü, öğrenci ve okur katılıyor. Hiçbir dinî tören yapılmıyor.")
V("grave_lowering", "in", focus=(0.5, 0.5))
L("Yasnaya Polyana'daki ormanda, çocukken yeşil değneğin gömülü olduğuna inandığı o uçurumun kenarına gömülüyor.")
V("grave_tomb", "in", focus=(0.5, 0.5))
L("Mezarında ne bir taş var, ne bir haç. Sadece otlarla kaplı küçük bir tümsek.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("prokudin", "in", focus=(0.5, 0.3), zoom=1.3)
L("Bugün Savaş ve Barış ile Anna Karenina, gelmiş geçmiş en büyük romanlar listelerinin hep zirvesinde.")
V("nesterov", "in", focus=(0.5, 0.35))
L("Şiddetsizlik fikri ise Gandi'den Martin Luther King'e uzanan bir yolda, dünyanın kaderini değiştirdi.")
V("kramskoi", "in", focus=(0.5, 0.3), zoom=1.3)
L("Bütün insanları mutlu edecek sırrı aramakla geçen bir ömür... Belki de o sırrı, kendi kaleminden çıkan şu cümle anlatıyor:")
Q("Anladım ki insanlar kendilerini düşünmekle değil, sevgiyle yaşarlar.", "İnsan Ne İle Yaşar · 1885", pause=1.6)
END()
L("Siz Tolstoy'un hangi kitabını okudunuz? Bize yazmayı unutmayın. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "LEV TOLSTOY", "subtitle": "Hakikati Arayan Adam", "years": "1828 – 1910", "image": "kramskoi"}
END = {"name": "LEV TOLSTOY", "years": "1828 – 1910"}
NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"
PRONOUNCE_WITH_MULTILINGUAL = True  # William Türkçe yazımı Türkçe okusun
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
CROP = {}
PRONOUNCE = {}

MAP = {
    "title": "Son yolculuk · Ekim 1910",
    "footer": "Seksen iki yaşında, üçüncü sınıf bir vagonda, gizlice",
    "route": [("Yasnaya Polyana", 37.54, 54.07), ("Optina Manastırı", 35.83, 54.05, "below"),
              ("Astapovo", 39.64, 53.24)],
    "refs": [("Moskova", 37.62, 55.75)],
    "texts": [("Rusya", 40.0, 55.0)],
    "proj": {"lon0": 35.0, "lat0": 55.85, "x0": 594, "y0": 250, "scale": 230.0, "kx": 0.58},
    "grid": {"lon": (35, 40, 1), "lat": (53, 55, 1)},
    "curve": -0.10,
}

THUMB = {"image": "prokudin", "crop": (0.05, 0.03, 0.9), "line1": "LEV TOLSTOY",
         "line2": ["82 YAŞINDA", "EVDEN KAÇTI"], "tagline": "Savaş ve Barış'ın yazarının son yolculuğu"}

YOUTUBE = {
    "title": "Lev Tolstoy 82 Yaşında Neden Evden Kaçtı? | Savaş ve Barış'ın Yazarının Hayatı (Belgesel)",
    "intro": [
        "Ekim 1910'da, seksen iki yaşındaki dünyaca ünlü bir yazar gece yarısı gizlice evinden kaçtı. Birkaç gün sonra küçük "
        "bir tren istasyonunda bütün dünyanın gözü önünde ölüyordu. O adam Lev Tolstoy'du.",
        "Kumarbaz bir genç kont, Sivastopol'da savaşan bir subay, Savaş ve Barış'ın ve Anna Karenina'nın yazarı, kiliseden "
        "aforoz edilen bir mütefekkir ve Gandi'ye ilham veren adam... Tolstoy'un çalkantılı hayatının hikâyesi.",
    ],
    "opening": "Giriş: Gece yarısı kaçış, 1910",
    "closing": "Kapanış: Tolstoy'un mirası",
    "closing_cue": "finale",
    "question": "Siz Tolstoy'un hangi kitabını okudunuz? Yorumlarda yazın.",
    "hashtags": "#Tolstoy #Belgesel #SavaşVeBarış #AnnaKarenina #RusEdebiyatı #Edebiyat #Biyografi",
    "tags": ["Tolstoy", "Lev Tolstoy", "Tolstoy hayatı", "Tolstoy belgesel", "Savaş ve Barış", "Anna Karenina",
             "İvan İlyiç'in Ölümü", "İnsan Ne İle Yaşar", "Rus edebiyatı", "Astapovo", "edebiyat belgeseli",
             "biyografi", "yazarım kimdir"],
    "file": "tolstoy",
}

SHORTS = [
    {"id": "gece_kacisi", "lines": (0, 6), "hook": "82 yaşında *gece yarısı* evden kaçtı",
     "title": "Tolstoy 82 yaşında gece yarısı evden kaçtı… 🚂 | Lev Tolstoy",
     "desc": "Dünyanın en ünlü yazarlarından birinin son yolculuğu.",
     "tags": ["#Tolstoy", "#SavaşVeBarış", "#edebiyat", "#tarih"]},
    {"id": "yesil_degnek", "lines": (9, 11), "hook": "Herkesi mutlu edecek *sır* bahçeye gömülüydü",
     "title": "Tolstoy'un 'yeşil değnek' sırrı 🌿",
     "desc": "Çocukken inandığı hikâye, mezarının yerini belirledi.",
     "tags": ["#Tolstoy", "#edebiyat", "#hikaye"]},
    {"id": "gunlukler", "lines": (22, 24), "hook": "Düğünden önce ona *günlüklerini* okuttu",
     "title": "Tolstoy düğünden önce nişanlısına günlüklerini okuttu 😳",
     "desc": "Edebiyat tarihinin en fırtınalı evliliği böyle başladı.",
     "tags": ["#Tolstoy", "#aşk", "#edebiyat"]},
    {"id": "anna_karenina", "lines": (30, 33), "hook": "Anna Karenina *gerçek bir olaydan* doğdu",
     "title": "Anna Karenina gerçek bir trajediden doğdu 🚂 | Tolstoy",
     "desc": "1872'de Yasnaya Polyana yakınlarında yaşanan olay ve romanın ünlü ilk cümlesi.",
     "tags": ["#Tolstoy", "#AnnaKarenina", "#edebiyat"]},
]
