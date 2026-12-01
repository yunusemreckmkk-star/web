# -*- coding: utf-8 -*-
"""Yaşar Kemal mini dizisi, Bölüm 2: Ağıtların Peşinde (1940 – 1951).

Kaynak: Türkçe ve İngilizce Wikipedia (Yaşar Kemal maddesi), yazarın aktarılan kendi anlatımları.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SIL(0.5)
V("kadirli_village", "in", focus=(0.6, 0.5), zoom=1.2)
CAP("Kadirli · 1950")
L("1950 yılı, Kadirli. Çarşının bir köşesinde, köylüler için dilekçe yazan genç bir arzuhalci var.")
L("Okuma yazma bilmeyen köylülerin derdini dinliyor, onlar adına mahkemeye, kaymakamlığa dilekçe yazıyor.")
SFX("knock", gain=0.6)
L("Bir gün kapısına jandarmalar geliyor. Suçlama ağır: komünizm propagandası.")
SFX("chains", gain=0.5)
V("kozan_castle", "in", focus=(0.5, 0.5))
CAP("Kozan")
L("Henüz yirmili yaşlarındaki bu genç, Kozan Cezaevi'nde tam bir yıl kalacak.")
L("Kozan, tepesindeki kalesiyle yüzyıllar önce Kilikya Ermeni Krallığı'nın başkenti olan eski Sis kenti.")
L("Ama bu hikâyenin başına dönmek için on yıl geriye gitmemiz gerekiyor.")
MUSIC("reveal")
V("wax", "in", focus=(0.42, 0.25))
L("Önceki bölümde, babasının öldürülüşünü gören kekeme bir çocuğun türkülerle nasıl sesini bulduğunu anlattık.")
L("Şimdi o çocuk büyüyor. İkinci bölüm: Ağıtların Peşinde.", pause=0.8)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Ağıtlar", "1940 – 1943")
MUSIC("yayla")
V("taurus_tufanbeyli", "right")
CAP("Toroslar · 1940")
L("1940 ve 1941 yıllarında genç Kemal, Çukurova'nın ve Toros dağlarının köylerini tek tek dolaşıyor.")
L("Ağıt, Anadolu'da bir ölünün ardından, çoğunlukla kadınların doğaçlama söylediği yas şiiri.")
L("Kemal, kadınların ölülerinin ardından yaktığı bu ağıtları dinliyor ve deftere yazıyor.")
V("nomads_taurus", "in", focus=(0.5, 0.5))
L("Bu ağıtlar, kuşaktan kuşağa ağızdan ağıza aktarılmış, hiçbir yerde yazılı olmayan şiirler.")
L("Daha on altı yaşındayken başladığı bu derlemeler, unutulmaya yüz tutmuş bir hazineyi kurtarıyor.")
V("signature", "in", mode="framed")
CAP("Adana · 1943")
L("1943'te bu ağıtlar Adana Halkevi tarafından kitap olarak basılıyor. Kitabın adı sade: Ağıtlar.")
L("Bu, Kemal Sadık Gökçeli'nin ilk kitabı.")
L("Şiirlerini de aynı adla Türksözü, Yeni Adana ve Vakit gazetelerinde, Varlık ve Ülkü gibi dergilerde yayımlıyor.")
L("Halk şiiri tarzındaki ilk şiirlerinde ise Âşık Kemal mahlasını kullanıyor.")
L("Halk edebiyatına olan bu sevgisi hiç bitmeyecek. Yıllar sonra Sabahattin Eyüboğlu ile birlikte bir halk edebiyatı antolojisi hazırlayacak.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Irgat Kâtibi", "1941 – 1944")
MUSIC("hope")
V("cotton1972", "right")
L("Bu yıllarda geçimini sağlamak için akla gelebilecek her işte çalışıyor.")
L("1950'ye kadar kırka yakın işte çalışacak.")
L("1941'de Kuzucuoğlu Pamuk Üretme Çiftliği'nde ırgat kâtibi oluyor. Tarlada çalışan işçilerin hesabını tutuyor.")
L("Bir süre Kadirli'nin Bahçe köyünde öğretmen vekilliği yapıyor. Zirai Mücadele'de ırgatbaşı oluyor.")
V("ceyhan1984", "in", focus=(0.5, 0.5))
L("Bir dönem zengin çiftçilerin yanında çalışıyor. Görünüşteki görevi, nehrin suyunu yoksul köylülerden korumak.")
L("Ama anlatılanlara göre o, yoksul köylülere suyu geceleri gizlice nasıl alacaklarını öğretiyor.")
V("adana_taskopru", "in", focus=(0.5, 0.5))
CAP("Adana Halkevi · 1942")
L("1942'de Adana Halkevi'nin Ramazanoğlu kütüphanesinde memur olarak çalışmaya başlıyor.")
L("Balzac, Dostoyevski, Gogol ve Çehov gibi büyük yazarlardan etkileniyor.")
L("Alexandre Dumas'nın Kamelyalı Kadın'ını defalarca okuyor. Romanlarının sürükleyici olmasını bir ilke haline getirdiğini söyleyecek.")
MUSIC("rise")
V("abidin", "in", focus=(0.5, 0.3))
CAP("Abidin Dino")
L("Adana'da hayatını değiştirecek insanlarla tanışıyor. Bunlardan biri, sürgünle Adana'ya gönderilmiş ressam Abidin Dino.")
L("Abidin Dino ile şiir ve resim konuşuyor. Ondan aldığı Sait Faik'in Medarı Maişet Motoru'na hayran kalıyor.")
V("abidin_guzin", "in", focus=(0.5, 0.35))
L("Abidin Dino'nun ağabeyi Arif Dino ise ona yol gösteren bir usta oluyor. On yedi yıl boyunca onunla roman, sanat ve sosyalizm tartışıyor.")
L("Adana'da çıkan Çığ dergisinin çevresinde, halk edebiyatı bilgini Pertev Naili Boratav ve eleştirmen Nurullah Ataç gibi ünlü isimlerle de tanışıyor.")
L("Dilini canlı tutmak için, yazmaya başlamadan önce Nâzım Hikmet'i okuduğunu da anlatacak.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Arzuhalci", "1944 – 1951")
MUSIC("adventure")
V("kayseri", "in", focus=(0.5, 0.5))
CAP("Kayseri")
L("Askerliğini Kayseri'de yapıyor. İlk öyküsü Pis Hikâye'yi orada yazıyor.")
L("Öyküyü Varlık dergisine gönderiyor ama siyasi nedenlerle yayımlanmıyor.")
L("Ardından gönderdiği Bebek ve Dükkâncı öyküleri de aynı engele takılıyor.")
L("Bebek, yurt dışında yayımlanan ilk eseri olacak. Önce Fransızcaya, sonra pek çok dile çevrilecek.")
MUSIC("hope")
V("kadirli_village", "right")
CAP("Kadirli")
L("Askerlikten dönünce Kadirli'de bir arzuhalci tezgâhı açıyor.")
L("1947'de bir romana başlıyor ama yarım bırakıyor. Bu yarım kalan roman, yıllar sonra İnce Memed olacak.")
Q("Ben etle kemik nasıl birbirinden ayrılmazsa, sanatımın halktan ayrılmamasını isterim.", "Yaşar Kemal", voice="author")
V("anavarza_gate", "in", focus=(0.5, 0.5))
L("On yedi yaşından beri sosyalist düşüncenin içinde. Bu düşünceler onu yetkililerin hedefi haline getiriyor.")
L("O yıllarda Çukurova'da toprak ağaları çok güçlü, köylüler ise yoksul ve çaresiz.")
MUSIC("arrest")
SFX("chains", gain=0.5)
V("kozan_castle", "right")
CAP("Kozan Cezaevi · 1950")
L("1950'de komünizm propagandası suçlamasıyla tutuklanıyor ve Kozan Cezaevi'ne gönderiliyor.")
L("Kozan'daki ağır ceza mahkemesinde Bebek öyküsü okunuyor. Yaşar Kemal'in anlatımına göre, salondakiler öyküyü büyük bir sevgiyle dinliyor.")
L("Cezaevinde tanıştığı bir çocuğun hikâyesi ise yıllar sonra yazacağı Yılanı Öldürseler romanına ilham verecek.")
L("Bir yıl sonra, 1951'de serbest bırakılıyor.")
L("1951'in ocak ayında bir roman bitiriyor: Hüyükteki Nar Ağacı. Bu roman ancak otuz bir yıl sonra, 1982'de yayımlanacak.")
V("misis_bridge", "in", focus=(0.5, 0.5))
L("İstanbul'a gitmeden önce Kadirli'de yazdığı son eser bu. Roman, traktörün gelişiyle hayatı altüst olan Çukurova köylülerini anlatıyor.")
MUSIC("adventure")
V("topkapi", "up", focus=(0.5, 0.35))
CAP("İstanbul · 1951")
L("Serbest kaldıktan sonra İstanbul'un yolunu tutuyor ve Sirkeci'deki Türk Oteli'ne yerleşiyor.")
L("Yeni Cami ve adliye çevresinde arzuhalcilik yapacak bir yer arıyor. Ama parası kısa sürede bitiyor.")
L("Topkapı Sarayı'nın büyük kapısını kendine mekân ediniyor. Aç kalmamak için balık tutuyor, artanını satıyor.")
V("galata1950", "right")
L("Mayıs ayında, yıllardır ona yol gösteren Arif Dino'nun da İstanbul'a geldiğini öğreniyor.")
L("Lebon Pastanesi'nde buluşuyorlar. Birlikte Cumhuriyet gazetesinin sahibi Nadir Nadi'ye gideceklerdi. Ama Kemal görüşmeye kendisi gitmiyor; Bebek öyküsünü Arif Dino'ya veriyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("tension")
V("karakoy", "in", focus=(0.5, 0.6))
L("Bir sonraki bölümde: İstanbul'a gelen genç Kemal, yeni bir isim alıyor, hayatının aşkını buluyor ve Türk edebiyatının en ünlü eşkıyasını yaratıyor: İnce Memed.", pause=1.4)
END()
L("Üçüncü bölümü kaçırmamak için kanala abone olun. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "YAŞAR KEMAL", "subtitle": "Bölüm 2 · Ağıtların Peşinde", "years": "1940 – 1951", "image": "taurus_tufanbeyli"}
END = {"name": "YAŞAR KEMAL", "years": "Bölüm 2 · Ağıtların Peşinde"}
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
         "line2": ["BÖLÜM 2", "AĞITLARIN PEŞİNDE"], "tagline": "Mini dizi · Arzuhalcilikten Kozan Cezaevi'ne"}

YOUTUBE = {
    "title": "Yaşar Kemal | Bölüm 2: Ağıtların Peşinde (Mini Dizi)",
    "intro": [
        "Köy köy dolaşıp kaybolmak üzere olan ağıtları derledi, pamuk tarlalarında ırgat kâtipliği yaptı, "
        "Kadirli'de köylüler için dilekçe yazdı ve 1950'de Kozan Cezaevi'ne girdi. Çıkınca İstanbul'a geldi; parası bitince "
        "Topkapı Sarayı'nın kapısını kendine mekân edindi. Yaşar Kemal mini dizisinin "
        "ikinci bölümünde, Kemal Sadık Gökçeli'nin yazar olma yolculuğunu anlatıyoruz.",
        "Bölümler: 1 Kekeme Çocuk · 2 Ağıtların Peşinde · 3 İnce Memed · 4 Ölene Kadar Aday.",
        "Not: Yaşar Kemal'in özgür lisanslı bir fotoğrafı bulunmadığından, yüzü Yılmaz Büyükerşen Balmumu Heykeller "
        "Müzesi'ndeki heykeliyle gösterilmiştir (fotoğrafta arka plandaki kitap kapakları kaldırılmıştır).",
    ],
    "opening": "Giriş: Kadirli'deki arzuhalci",
    "closing": "Kapanış ve bir sonraki bölüm",
    "closing_cue": "tension",
    "question": "Siz Yaşar Kemal'in Ağıtlar kitabını biliyor muydunuz? Yorumlarda yazın.",
    "hashtags": "#YaşarKemal #MiniDizi #Belgesel #Çukurova #AbidinDino #TürkEdebiyatı #Edebiyat",
    "tags": ["Yaşar Kemal", "Yaşar Kemal hayatı", "Yaşar Kemal mini dizi", "Ağıtlar", "Abidin Dino", "Arif Dino",
             "Kadirli", "Kozan", "Çukurova", "Türk edebiyatı", "edebiyat belgeseli", "biyografi", "yazarım kimdir"],
    "file": "yasarkemal_bolum2",
}

SHORTS = [
    {"id": "gece_suyu", "lines": (18, 23), "hook": "Suyu koruyacaktı, yoksullara *geceleri* almayı öğretti",
     "title": "Suyu korusun diye tuttular, o yoksullara gizlice almayı öğretti 💧 | Yaşar Kemal, Bölüm 2",
     "desc": "Zengin çiftçiler onu nehrin suyunu korusun diye tuttu; anlatılanlara göre o, yoksul köylülere suyu geceleri almayı öğretti.",
     "tags": ["#YaşarKemal", "#Çukurova", "#edebiyat", "#minidizi"]},
]
