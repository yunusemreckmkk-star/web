# -*- coding: utf-8 -*-
"""Yaşar Kemal mini dizisi, Bölüm 1: Kekeme Çocuk (1915 – 1940).

Kaynak: Türkçe ve İngilizce Wikipedia (Yaşar Kemal maddesi), yazarın aktarılan kendi anlatımları.
Görseller ortak klasörden (projects/ykdizi_img); yüzü yalnızca balmumu heykeliyle (CC BY-SA) gösterilir.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SFX("wind", gain=0.5)
SIL(0.6)
V("hemite_castle", "in", focus=(0.5, 0.5))
CAP("Hemite köyü, Çukurova · 1928")
L("Çukurova'da bir akşam. Hemite köyünün küçük camisinde cemaat namaz kılıyor.")
L("Saflardan birinde yaşlı bir adam duruyor: Sadık Efendi. Yanında dört buçuk yaşındaki oğlu Kemal var.")
SFX("heartbeat", gain=0.7)
V("ceyhan_gokcedam", "in", focus=(0.5, 0.5))
L("Birden içeri biri giriyor. Bu, Sadık Efendi'nin yıllar önce ölümden kurtarıp büyüttüğü evlatlığı Yusuf.")
L("Elinde bir hançer var.")
L("Küçük Kemal, babasının namazın ortasında hançerlenişini kendi gözleriyle görüyor.")
Q("Ben babamın camide, o, namaz kılarken yanındaydım… Ardından da kekeme oldum ve on iki yaşıma kadar zor konuştum.",
  "Yaşar Kemal", voice="narrator")
MUSIC("reveal")
V("wax", "in", focus=(0.42, 0.25))
L("O kekeme çocuk büyüyünce bütün bir halkın sesi olacak.")
L("Adı Kemal Sadık Gökçeli. Dünya onu başka bir adla tanıyacak: Yaşar Kemal.")
L("Bu mini dizide, Yaşar Kemal'in destan gibi hayatını dört bölümde anlatıyoruz. Birinci bölüm: Kekeme Çocuk.", pause=0.8)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Van'dan Çukurova'ya", "1915 – 1923")
MUSIC("exile")
V("van_nomads", "right")
CAP("Van Gölü kıyısı")
L("Hikâye, Kemal doğmadan önce, Van Gölü'nün kıyısında başlıyor.")
L("Ailesi, Van'ın Muradiye ilçesine bağlı Ernis köyünde yaşayan köklü bir aile. Babası Sadık Efendi, aşiretin bey ailesinden geliyor.")
L("1915'te Birinci Dünya Savaşı sırasında Rus ordusu Van'a girince, aile her şeyini bırakıp yola çıkıyor.")
MAP()
L("Önce Diyarbakır'a, oradan da Çukurova'ya uzanan bu göç tam bir buçuk yıl sürüyor.")
V("van_castle", "in", focus=(0.5, 0.5))
L("Savaşın izleri yıllarca ailenin üzerinden silinmiyor. Kemal'in yengesi, bir elini Van'da bir top güllesine kurban vermiş.")
L("Göç yolunda Sadık Efendi ölmek üzere olan bir çocuk buluyor. Onu yanına alıyor ve kendi oğlu gibi büyütüyor. Bu çocuğun adı Yusuf.")
V("hemite_castle2", "in", focus=(0.5, 0.5))
CAP("Hemite · Osmaniye")
L("Sonunda Ceyhan Nehri'nin kıyısındaki Hemite köyüne yerleşiyorlar. Altmış hanelik bir Türkmen köyü burası.")
L("Köyde Kürtçe konuşan tek aile onlar.")
Q("Köyde bizimkilerden başka Kürtçe konuşan hiç kimse yoktu. Ben kendimi bildiğimde Kürtçe sadece bizim evin içinde konuşuluyordu.",
  "Yaşar Kemal", voice="narrator")
V("ceyhan_gokcedam2", "left")
L("Kemal 1923'te bu köyde doğuyor. Annesinin adı Nigâr.")
Q("Ben doğduğumda babam çok yaşlı, belki elli yaşın üstündeydi, anam da çok gençti. On yedi yaşında.",
  "Yaşar Kemal", voice="narrator")
L("Nüfus kâğıdında doğum yılı 1926 yazıyor. Kendisi ise köylülerin yayladan döndüğü bir sonbahar günü doğduğunu anlatacak.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Türküyle Gelen Ses", "1926 – 1936")
MUSIC("childhood")
V("kadirli_village", "right")
L("Kemal üç buçuk yaşındayken bir kurban kesimi sırasında kayan bir bıçak sağ gözüne saplanıyor. Sağ gözü bir daha hiç görmeyecek.")
L("Bir yıl sonra da babası camide öldürülüyor.")
L("Babası öldükten sonra aile bir anda köyün en yoksul ailelerinden biri oluyor. Annesi bir süre sonra Kemal'in amcası Tahir Efendi ile evleniyor.")
L("Bir zamanlar varlıklı olan aile artık yoksul. Kemal, yoksulluğun ne demek olduğunu çok küçük yaşta öğreniyor.")
L("Kemal ise kekelemeye başlıyor. Bir cümleyi bitirmek bile ona çok zor geliyor.")
MUSIC("yayla")
V("kadirli_highland", "in", focus=(0.5, 0.5))
L("Ama tuhaf bir şey oluyor.")
Q("Yalnız türkü söylerken kekemeliğim geçiyordu. Hiç kekelemiyordum. Kitap okurken de, okur yazar olduktan sonra, hiç kekelemedim.",
  "Yaşar Kemal", voice="narrator")
L("Köy köy dolaşan halk ozanlarını dinliyor. Duyduğu destanları ezberliyor ve kendisi de söylemeye başlıyor.")
L("Köroğlu'nun destanlarıyla, Karacaoğlan'ın şiirleriyle büyüyor. Yıllar sonra dilinde en çok Karacaoğlan'ın etkisinde kaldığını söyleyecek.")
L("Çıkardığı türküler, Âşık Kemal adıyla çevre köylere yayılıyor.")
Q("Bir gün köye Toroslardan iki gözden de yoksun Âşık Ali geldi. Onunla bir gece sabaha kadar çakıştık… 'Sen bu yaşta bu kadarsan sonunda Karacaoğlan gibi olacaksın' dedi.",
  "Yaşar Kemal", voice="narrator")
L("Okula başladığında, yaşlı halk şairleriyle atışabilecek kadar ustalaşmış.")
Q("Okulda, düğünlerde, bayramlarda beni hep Âşık Mecit'le atıştırırlardı. Âşık Mecit'le, Kadirli'de bir kahvede bir gece sabaha kadar atıştığımı şimdi iyice anımsıyorum.",
  "Yaşar Kemal", voice="narrator")
V("taurus_karaisali", "right")
L("Ama annesi buna karşı. Tek oğlunun bir âşık olup diyar diyar dolaşmasından, onu kaybetmekten korkuyor.")
Q("Anam âşık olacağım da diyar diyar dolaşacağım diye saza, âşıklığa düşman olmuştu. Onun tek çocuğuydum ve gözünden ayırmıyordu beni.",
  "Yaşar Kemal", voice="narrator")
L("Bir gün, babasını yıllarca koruyan bir eşkıyanın öldürüldüğü haberi geliyor. Kemal o gece sabaha kadar bir ağıt yakıyor.")
L("Annesi o ağıtı dinliyor ve çok beğeniyor. Yaşar Kemal'in deyişiyle, artık annesini de yenmiştir.")
V("taurus_tufanbeyli", "in", focus=(0.5, 0.5))
L("O yıllarda Toros dağları eşkıyalarla dolu. Kendi dayısı da bölgenin en ünlü eşkıyalarından biri.")
L("Yaşar Kemal, 1936'ya kadar bu dağlarda beş yüze yakın eşkıyanın dolaştığını anlatacak. Bu hikâyeler bir gün İnce Memed'e dönüşecek.")
L("On iki yaşına geldiğinde ise kekemeliği kendiliğinden geçiyor.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Yazının Sırrı", "1931 – 1940")
MUSIC("hope")
V("cukurova1974", "right")
L("Kemal sekiz yaşındayken köye bir çerçi geliyor. Kadınların borçlarını bir deftere yazıyor.")
L("Kemal o işaretlerin ne olduğunu soruyor. Bunun yazı olduğunu öğrenince, söylediği türküleri de böyle saklayabileceğini düşünüyor.")
L("Ama köyde okul yok. Dokuz yaşında komşu Burhanlı köyünün okuluna gidiyor ve okuma yazmayı üç ayda öğreniyor.")
Q("Ben, dedim, okumaya geldim. Olur, dedi öğretmen. Ama senin ayakkabın, kafa kâğıdın var mı? Yok. Kalem defter? O da yok…",
  "Yaşar Kemal", voice="narrator")
V("kadirli_village", "in", focus=(0.5, 0.5))
CAP("Kadirli")
L("Okumak artık onun için bir tutku. Beşinci sınıfta ilk romanını okuyor: Fransız yazar Alphonse Daudet'nin bir romanı.")
L("Ardından halk hikâyesi Kerem ile Aslı'yı okuyor.")
L("Aynı yıl büyük bir acı yaşıyor: saz derslerini aldığı sınıf arkadaşı Âşık Mecit ölüyor.")
Q("Babamın ölümünden sonra en büyük acımla karşılaştım.", "Yaşar Kemal", voice="narrator")
V("adana_ulucami", "in", focus=(0.5, 0.4))
CAP("Adana · 1930'lar")
L("İlkokulu bitirince ortaokula gitmek istiyor. Öğretmeni onun için kasabanın zenginlerinden para topluyor ama Kemal bunu kabul etmiyor.")
L("Elindeki tosunu satıp Adana'ya gidiyor. Belçikalıların kurduğu bir çırçır fabrikasında çalışıyor; kalacak yeri olmadığı için de fabrikaya yerleşiyor.")
L("Ortaokulda bir sınavı kazanıp yatılı okumaya başlıyor. Ama üç ay okula gitmeyince yatılılık hakkını kaybediyor.")
L("Son sınıfta okulu bırakıp çalışmaya başlıyor.")
MUSIC("rise")
V("camp1972", "left")
L("Çukurova'nın en ağır işlerinde çalışıyor: pamuk tarlalarında ırgatlık, harman makinelerinde işçilik, traktör sürücülüğü.")
L("Gün boyu tarlada çalışan ırgatların hikâyelerini dinliyor. Bu insanlar bir gün onun romanlarının kahramanları olacak.")
V("cotton1972", "in", focus=(0.5, 0.5))
CAP("1939")
L("1939'da, henüz on altı yaşındayken, Seyhan adlı ilk şiiri bir dergide yayımlanıyor.")
V("quixote", "in", focus=(0.5, 0.4))
L("On yedi yaşında ise hayatını değiştiren bir kitapla karşılaşıyor: Cervantes'in Don Kişot'u.")
Q("Don Kişot'u okuyunca yeni bir dünya buldum. Günlerce etkisinde kaldım.", "Yaşar Kemal", voice="narrator")
V("taurus_clouds", "right")
L("Okulu bırakan bu genç, şimdi elinde bir defterle Çukurova'nın köylerine doğru yola çıkıyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("tension")
V("taurus1973", "in", focus=(0.5, 0.5))
L("Bir sonraki bölümde: Kaybolmak üzere olan ağıtların peşinde köy köy dolaşan bir genç, sürgün bir ressamla tanışıyor ve ilk kez hapse giriyor.", pause=1.4)
END()
L("İkinci bölümü kaçırmamak için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "YAŞAR KEMAL", "subtitle": "Bölüm 1 · Kekeme Çocuk", "years": "1915 – 1940", "image": "hemite_castle2"}
END = {"name": "YAŞAR KEMAL", "years": "Bölüm 1 · Kekeme Çocuk"}
NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"
PRONOUNCE_WITH_MULTILINGUAL = True
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
CROP = {"wax": (0.38, 0.106, 0.18, 0.25), "cukurova1974": (0.0, 0.0, 0.07, 0.0)}
# the narrator reads Yaşar Kemal's quotes too: TTS-only punctuation so the multilingual voice stays in Turkish
# (the on-screen quote and subtitles keep the original wording)
PRONOUNCE = {"camide, o, namaz": "camide o namaz", "yanındaydım… Ardından": "yanındaydım, ardından",
             "buldum. Günlerce": "buldum, günlerce", "Yok. Kalem": "Yok; kalem"}

MAP = {
    "title": "1915: Bir buçuk yıl süren göç",
    "footer": "Van'dan Diyarbakır'a, oradan Çukurova'ya",
    "route": [("Van", 43.38, 38.50), ("Diyarbakır", 40.23, 37.91, "below"), ("Hemite", 36.17, 37.18, "above")],
    "refs": [("Adana", 35.32, 37.00), ("Ankara", 32.86, 39.93)],
    "texts": [("Toroslar", 33.3, 37.35)],
    "proj": {"lon0": 26.5, "lat0": 42.0, "x0": 260, "y0": 250, "scale": 105.0, "kx": 0.777},
    "grid": {"lon": (28, 44, 4), "lat": (37, 41, 2)},
    "curve": -0.12,
}

THUMB = {"image": "wax", "crop": (0.0, 0.03, 0.6), "line1": "YAŞAR KEMAL",
         "line2": ["BÖLÜM 1", "KEKEME ÇOCUK"], "tagline": "Babasının öldürülüşünü 4 yaşında gördü"}

YOUTUBE = {
    "title": "Yaşar Kemal | Bölüm 1: Kekeme Çocuk (Mini Dizi)",
    "intro": [
        "Dört buçuk yaşında babasının camide hançerlenişini gördü, yıllarca kekeledi; yalnızca türkü söylerken "
        "kekemeliği kayboluyordu. Yaşar Kemal mini dizisinin ilk bölümünde Van'dan Çukurova'ya uzanan göçü, "
        "Hemite'de geçen zor çocukluğu ve yazıyla tanışan genç Kemal'i anlatıyoruz.",
        "Bölümler: 1 Kekeme Çocuk · 2 Ağıtların Peşinde · 3 İnce Memed · 4 Ölene Kadar Aday.",
        "Not: Yaşar Kemal'in özgür lisanslı bir fotoğrafı bulunmadığından, yüzü Yılmaz Büyükerşen Balmumu Heykeller "
        "Müzesi'ndeki heykeliyle gösterilmiştir (fotoğrafta arka plandaki kitap kapakları kaldırılmıştır).",
    ],
    "opening": "Giriş: Camideki cinayet",
    "closing": "Kapanış ve bir sonraki bölüm",
    "closing_cue": "tension",
    "question": "Yaşar Kemal'in çocukluğundaki hangi an sizi en çok etkiledi? Yorumlarda yazın.",
    "hashtags": "#YaşarKemal #MiniDizi #Belgesel #İnceMemed #Çukurova #TürkEdebiyatı #Edebiyat",
    "tags": ["Yaşar Kemal", "Yaşar Kemal hayatı", "Yaşar Kemal belgesel", "Yaşar Kemal mini dizi", "İnce Memed",
             "Çukurova", "Kemal Sadık Gökçeli", "Hemite", "Türk edebiyatı", "edebiyat belgeseli", "biyografi",
             "yazarım kimdir"],
    "file": "yasarkemal_bolum1",
}

SHORTS = [
    {"id": "turku_ve_kekemelik", "lines": (21, 27), "hook": "Türkü söylerken *hiç kekelemiyordu*",
     "title": "Yaşar Kemal türkü söylerken hiç kekelemiyordu 🎶 | Mini dizi, Bölüm 1",
     "desc": "Babasının ölümünden sonra kekeme olan çocuk, sesini türkülerde buldu.",
     "tags": ["#YaşarKemal", "#edebiyat", "#türkü", "#minidizi"]},
]
