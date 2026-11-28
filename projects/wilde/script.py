# -*- coding: utf-8 -*-
"""Oscar Wilde belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py)."""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SFX("wind", gain=0.5)
SIL(0.6)
V("police_trial", "in", focus=(0.5, 0.45))
CAP("Clapham Junction, Londra · 13 Kasım 1895")
L("13 Kasım 1895. Londra'daki Clapham Junction tren istasyonu. Yağmurlu, gri bir kasım öğleden sonrası.")
L("Peronda, elleri kelepçeli, sırtında mahkûm elbisesiyle bir adam bekletiliyor.")
V("prison_cell", "in", focus=(0.5, 0.5))
L("Kalabalık onu tanıyor. Önce fısıltılar başlıyor, sonra kahkahalar. Biri yüzüne tükürüyor.")
L("Tam yarım saat boyunca orada, herkesin gözü önünde bekliyor.")
V("sarony_seated", "in", focus=(0.5, 0.3))
L("Bu adam, sadece birkaç ay önce Londra'nın en ünlü yazarıydı. İki oyunu aynı anda sahnelenirken, salonlar onun esprileriyle çınlıyordu.")
L("Peki dünyanın en parlak zekâlarından biri, nasıl olur da bir hapishane hücresine düşer?")
MUSIC("reveal")
V("sarony_albumen", "in", focus=(0.5, 0.25))
L("Bu adamın adı Oscar Wilde. Ve bu, onun hem göz kamaştıran hem de yürek burkan hikâyesi.", pause=0.6)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Dublin'den Oxford'a", "1854 – 1878")
MUSIC("childhood")
V("dublin", "right")
CAP("Dublin · 1854")
L("16 Ekim 1854. İrlanda'nın başkenti Dublin'de, sıra dışı bir ailenin ikinci oğlu dünyaya geliyor.")
V("william", "in", focus=(0.5, 0.3))
L("Babası Sir William Wilde, ünlü bir göz ve kulak cerrahı.")
V("speranza", "in", focus=(0.45, 0.35))
L("Annesi Jane ise Speranza takma adıyla ateşli şiirler yazan, İrlanda'nın bağımsızlığını savunan bir şair.")
MUSIC("grief")
V("kingstown", "left")
SFX("bell", gain=0.4)
L("Oscar on iki yaşındayken, çok sevdiği küçük kız kardeşi ölüyor. Onun bir tutam saçını, ömrünün sonuna kadar süslü bir zarfın içinde saklayacak.")
MUSIC("rise")
V("college_green", "in", focus=(0.5, 0.5))
CAP("Trinity College, Dublin · 1871")
L("Dublin'deki Trinity College'da parlak bir öğrenci oluyor. Sonra burs kazanıp İngiltere'ye, Oxford'a gidiyor.")
V("magdalen", "right")
CAP("Oxford · 1874")
L("Oxford'da, sanatın yalnızca güzellik için var olduğunu savunan estetik akımına kapılıyor. Odasını tavus kuşu tüyleri ve mavi Çin porselenleriyle donatıyor.")
L("Ve ilk ünlü esprisini yapıyor:")
Q("Mavi porselenlerime layık olmak, her geçen gün daha da zorlaşıyor.", "Oscar Wilde · Oxford", voice="narrator_slow", pause=0.8)
V("magdalen2", "in", focus=(0.5, 0.5))
L("1878'de Oxford'u en yüksek dereceyle bitiriyor ve üniversitenin şiir ödülünü kazanıyor.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Ünlü Olmanın Sanatı", "1879 – 1888")
MUSIC("festive")
V("vanity_fair", "in", focus=(0.5, 0.3))
CAP("Londra · 1879")
L("Londra'ya taşındığında henüz tek bir kitabı bile yok. Ama herkes onu tanıyor.")
L("Kadife ceketler, diz boyu pantolonlar, elinde bir zambak ya da ayçiçeği... Gittiği her davette, herkesi esprileriyle büyülüyor.")
V("harpers", "in", focus=(0.5, 0.35))
CAP("New York · 1882")
SFX("train", gain=0.5)
L("1882'de, bir yıl sürecek bir konferans turu için Amerika'ya gidiyor.")
L("Anlatılır ki New York'ta gümrük memuru, beyan edecek bir şeyi olup olmadığını sorduğunda şöyle cevap veriyor:")
Q("Dehamdan başka beyan edecek hiçbir şeyim yok.", "Oscar Wilde'a atfedilen söz", voice="narrator_slow", pause=0.8)
V("flyer", "in", focus=(0.5, 0.45))
L("Amerika'da yüz kırktan fazla konferans veriyor. Bir gümüş madeninin dibinde madencilerle viski bile içiyor. Döndüğünde, Atlantik'in iki yakasında da ünlü bir isim.")
MUSIC("love")
V("constance1887", "in", focus=(0.5, 0.3))
L("1884'te güzel ve zeki Constance Lloyd ile evleniyor. Kısa süre sonra iki oğlu oluyor: Cyril ve Vyvyan.")
V("family1892", "in", focus=(0.5, 0.4))
L("Oğullarına anlattığı masallardan unutulmaz bir kitap doğuyor: Mutlu Prens.")
L("Altın kaplı bir prens heykeli, bir kırlangıcın yardımıyla altınlarını ve mücevherlerini şehrin yoksullarına dağıtıyor. Bugün bile dünyanın en sevilen masallarından biri.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Dorian Gray'in Portresi", "1890 – 1891")
MUSIC("dark")
V("lippincott", "in", focus=(0.5, 0.4))
CAP("Temmuz 1890")
L("1890'da tek romanı yayımlanıyor: Dorian Gray'in Portresi.")
V("dorian_ill2", "in", focus=(0.5, 0.4))
L("Yakışıklı bir genç bir dilek tutuyor: kendisi değil, portresi yaşlansın. Dorian günah işledikçe, odasında saklı tablo çirkinleşiyor; ama kendisi hiç değişmiyor.")
V("dorian_ill1", "in", focus=(0.5, 0.5))
L("İngiliz basını ayağa kalkıyor. Kitabı ahlaksız, zehirli diye yerden yere vuruyorlar. Ama kitap tam da bu yüzden herkesin elinde.")
Q("Dünyada hakkında konuşulmaktan daha kötü tek bir şey vardır: hakkında konuşulmaması.", "Dorian Gray'in Portresi · 1890",
  voice="narrator_slow", pause=0.8)
V("dorian1891", "in", focus=(0.5, 0.4))
L("Wilde ise kitabın önsözünde onlara şöyle cevap veriyor:")
Q("Ahlaklı ya da ahlaksız kitap diye bir şey yoktur. Kitaplar ya iyi yazılmıştır ya da kötü. Hepsi bu.",
  "Dorian Gray'in Portresi · 1891", pause=1.0)
MUSIC("love")
V("wilde_douglas", "in", focus=(0.5, 0.35))
CAP("1891")
L("1891'de, kendisinden on altı yaş küçük, genç ve yakışıklı bir şairle tanışıyor: Lord Alfred Douglas. Yakınları ona Bosie diyor.")
V("douglas1894", "in", focus=(0.5, 0.4))
L("Aralarında tutkulu bir ilişki başlıyor. Ama o dönemin İngiltere'sinde, iki erkek arasındaki ilişki suç sayılıyor.")

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "Zirve", "1891 – 1895")
MUSIC("triumph")
V("beardsley_peacock", "in", focus=(0.5, 0.4))
L("Wilde artık tiyatroya yöneliyor. Fransızca yazdığı Salome'nin İngiltere'de sahnelenmesi yasaklanıyor; ama kitabı, genç ressam Aubrey Beardsley'nin çizimleriyle efsaneleşiyor.")
V("sarony_04", "in", focus=(0.5, 0.2))
L("Sonra komedileri art arda geliyor: Lady Windermere'in Yelpazesi, Önemsiz Bir Kadın, İdeal Koca... Londra kahkahalarla çalkalanıyor.")
L("Oyunlarındaki bir cümle, bugün hâlâ dillerde:")
Q("Baştan çıkarılmak dışında her şeye karşı koyabilirim.", "Lady Windermere'in Yelpazesi · 1892", voice="narrator_slow", pause=0.8)
V("law_courts", "right")
CAP("Londra · 14 Şubat 1895")
L("Ve 14 Şubat 1895'te, belki de en büyük başyapıtı sahneleniyor: Ciddi Olmanın Önemi.")
SFX("applause", gain=0.7)
V("sarony_14", "in", focus=(0.5, 0.25))
L("Seyirciler gülmekten kırılıyor. Wilde, kırk yaşında, hayatının zirvesinde.")

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Bir Kartvizit", "1895")
MUSIC("arrest")
V("douglas1894", "in", focus=(0.5, 0.35), zoom=1.3)
L("Ama perde arkasında bir fırtına kopmak üzere. Bosie'nin babası, Queensberry Markisi: boks kurallarına adını veren, öfkeli ve saldırgan bir aristokrat.")
L("Oğlunun Wilde ile ilişkisine çılgınca karşı çıkıyor. Prömiyer gecesi sahneye çürük sebzelerden bir buket fırlatmak istiyor; ama içeri alınmıyor.")
V("card", "in", focus=(0.5, 0.5))
CAP("18 Şubat 1895")
L("Dört gün sonra, Wilde'ın kulübüne bir kartvizit bırakıyor. Üzerinde, aceleyle ve yanlış yazılmış ağır bir suçlama var.")
V("card_na", "in", focus=(0.5, 0.5))
L("Bosie'nin de kışkırtmasıyla Wilde, hayatının en büyük hatasını yapıyor: Markiyi iftira suçlamasıyla mahkemeye veriyor.")
V("carson", "in", focus=(0.5, 0.3))
L("Ama markinin avukatı Edward Carson, Wilde'ın Dublin'deki eski okul arkadaşı. Ve onu mahkemede acımasızca sorguluyor.")
V("police_case", "in", focus=(0.5, 0.5))
L("Dava Wilde'ın aleyhine dönüyor. Wilde davayı geri çekiyor; ama artık çok geç. Aynı gün kendisi tutuklanıyor.")
V("police_trial", "in", focus=(0.5, 0.5), zoom=1.3)
L("İlk davada jüri karar veremiyor. İkinci davada suçlu bulunuyor ve 25 Mayıs 1895'te iki yıl ağır hapis cezasına çarptırılıyor.")
L("Adı tiyatro afişlerinden bir gecede siliniyor.")

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Reading Zindanı", "1895 – 1897")
MUSIC("dark")
V("prison_cell", "up")
CAP("Reading Hapishanesi · 1895")
SFX("chains", gain=0.5)
L("Hapishanede günde saatlerce ayak değirmeninde yürütülüyor, parmakları kanayana kadar eski halatları söküyor.")
L("Artık bir adı yok. O sadece bir numara: C.3.3.")
V("prison_record", "in", focus=(0.5, 0.5))
L("Bir gün hapishane kilisesinde düşüp kulağını yaralıyor. Bu yara, yıllar sonra ölümüne yol açacak.")
MUSIC("grief")
V("speranza", "in", focus=(0.45, 0.3), zoom=1.3)
SFX("bell", gain=0.5)
L("1896'da annesi ölüyor. Haberi ona, hapishaneye kadar gelen karısı Constance veriyor.")
V("constance1896", "in", focus=(0.5, 0.3))
L("Constance ve oğulları soyadlarını değiştirmek zorunda kalıyor. Wilde, çocuklarını bir daha hiç göremeyecek.")
V("sphinx", "in", focus=(0.5, 0.4))
L("Hücresinde Bosie'ye uzun bir mektup yazıyor. Acının, pişmanlığın ve affın mektubu: De Profundis. Yani, derinliklerden.")

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Sebastian Melmoth", "1897 – 1900")
MUSIC("exile")
V("melmoth", "in", focus=(0.5, 0.5))
CAP("Fransa · 1897")
L("19 Mayıs 1897'de serbest bırakılıyor. Hemen İngiltere'yi terk ediyor ve bir daha asla geri dönmüyor.")
L("Fransa'da sahte bir isimle yaşıyor: Sebastian Melmoth.")
MAP()
L("Dublin'de başlayan yolculuk, artık sürgünde devam ediyor.")
V("ballad", "in", focus=(0.5, 0.4))
L("1898'de hapishane yıllarını anlattığı uzun bir şiir yayımlıyor. Kapağında adı yok, yalnızca hücre numarası var: C.3.3. Şiirin adı: Reading Zindanı Baladı.")
Q("Ve herkes öldürür sevdiği şeyi.", "Reading Zindanı Baladı · 1898", pause=1.0)
V("constance1887", "in", focus=(0.5, 0.3), zoom=1.3)
L("Aynı yıl Constance, bir ameliyatın ardından hayatını kaybediyor.")
V("eiffel1900", "up")
CAP("Paris · 1900")
L("Wilde, Paris'te ucuz bir otel odasında, yoksulluk içinde yaşıyor. Ama esprilerini hiç kaybetmiyor.")
V("paris1900", "in", focus=(0.5, 0.5))
L("Anlatılır ki son günlerinde, odasındaki çirkin duvar kâğıdı için şöyle diyor: Ya bu duvar kâğıdı gidecek, ya da ben.")
V("deathbed", "in", focus=(0.5, 0.5))
SFX("bell", gain=0.6)
L("Sadık dostu Robert Ross, son günlerinde başucundan ayrılmıyor. 30 Kasım 1900'de Oscar Wilde, kırk altı yaşında hayata gözlerini yumuyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("lautrec", "in", focus=(0.5, 0.5))
L("Ölümünden sonra kitapları yeniden basıldı, oyunları yeniden sahnelendi. Bugün dünyanın her yerinde okunuyor ve oynanıyor.")
V("perelachaise", "in", focus=(0.5, 0.5))
L("Paris'teki Père Lachaise mezarlığında yatıyor. Robert Ross'un külleri de yıllar sonra onun yanına konuldu. Mezarı ise yıllarca hayranlarının ruj izli öpücükleriyle kaplandı.")
V("wilde_douglas", "in", focus=(0.5, 0.35), zoom=1.3)
L("Ve 2017'de İngiltere, eşcinsellik nedeniyle mahkûm edilen binlerce erkeği resmen affettiğinde, Oscar Wilde da onların arasındaydı.")
V("sarony_albumen", "in", focus=(0.5, 0.25), zoom=1.3)
L("En karanlık anlarında bile zekâsını ve umudunu kaybetmeyen bu adam, bize belki de en güzel cümlesini bıraktı:")
Q("Hepimiz çamurun içindeyiz; ama bazılarımız yıldızlara bakıyor.", "Lady Windermere'in Yelpazesi · 1892", pause=1.6)
END()
L("Sizin en sevdiğiniz Oscar Wilde sözü hangisi? Yorumlarda yazın. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "OSCAR WILDE", "subtitle": "Yıldızlara Bakan Adam", "years": "1854 – 1900", "image": "sarony_albumen"}
END = {"name": "OSCAR WILDE", "years": "1854 – 1900"}
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
NARRATOR_RATE = "+6%"
CROP = {"speranza": (0.0, 0.0, 0.42, 0.0), "douglas1894": (0.0, 0.05, 0.45, 0.02), "deathbed": (0.0, 0.0, 0.0, 0.12)}

# Yabancı isimler kendi dillerindeki gibi okunsun (ekranda ve altyazıda özgün yazım kalır)
PRONOUNCE = {
    "Oscar Wilde": "Oskır Vayld",
    "Wilde": "Vayld",
    "Oscar": "Oskır",
    "Sir William": "Sör Vilyım",
    "Jane": "Ceyn",
    "Clapham Junction": "Klepım Cankşın",
    "Dublin": "Dablin",
    "Trinity College": "Triniti Kolic",
    "Oxford": "Oksfırd",
    "New York": "Nyu York",
    "Constance Lloyd": "Konstıns Loyd",
    "Constance": "Konstıns",
    "Cyril": "Sirıl",
    "Vyvyan": "Viviın",
    "Dorian Gray": "Doriın Grey",
    "Dorian": "Doriın",
    "Lord Alfred Douglas": "Lord Elfrıd Daglıs",
    "Bosie": "Bozi",
    "Aubrey Beardsley": "Obri Birdzli",
    "Lady Windermere": "Leydi Vindırmir",
    "Queensberry": "Kuinzbıri",
    "Edward Carson": "Edvırd Karsın",
    "Reading": "Reding",
    "C.3.3.": "Si, üç, üç.",
    "Sebastian Melmoth": "Sıbestiın Melmıt",
    "Père Lachaise": "Per Laşez",
    "Robert Ross": "Robırt Ros",
}

MAP = {
    "title": "Dublin'den Paris'e · 1854 – 1900",
    "footer": "1897'de İngiltere'den ayrıldı ve bir daha hiç dönmedi",
    "route": [("Dublin", -6.26, 53.35), ("Oxford", -1.26, 51.75), ("Londra", -0.13, 51.51, "below"),
              ("Dieppe", 1.08, 49.92), ("Paris", 2.35, 48.86, "below")],
    "texts": [("İrlanda", -7.4, 52.4), ("İngiltere", -2.2, 52.9), ("Fransa", 3.6, 48.25), ("Manş Denizi", -1.8, 50.1)],
    "proj": {"lon0": -9.0, "lat0": 54.6, "x0": 560, "y0": 270, "scale": 92.0, "kx": 0.62},
    "grid": {"lon": (-8, 4, 2), "lat": (48, 54, 1)},
    "curve": -0.08,
}

THUMB = {"image": "sarony_albumen", "crop": (0.08, 0.04, 0.84), "line1": "OSCAR WILDE",
         "line2": ["ZİRVEDEN", "HAPİSHANEYE"], "tagline": "Dorian Gray'in yazarının trajedisi"}

YOUTUBE = {
    "title": "Oscar Wilde: Londra'nın En Ünlü Yazarı Neden Hapse Girdi? | Dorian Gray'in Yazarı (Belgesel)",
    "intro": [
        "1895'te Londra'nın en ünlü yazarıydı; iki oyunu aynı anda sahnedeydi. Birkaç ay sonra kelepçeli ve mahkûm "
        "elbisesiyle bir tren istasyonunda halkın alayına maruz kaldı. O adam Oscar Wilde'dı.",
        "Dublin'den Oxford'a, Amerika turundan Dorian Gray'in Portresi'ne; Ciddi Olmanın Önemi'nin zaferi, Queensberry "
        "Markisi'nin kartviziti, Reading Zindanı ve Paris'teki sürgün... Dünyanın en esprili yazarının trajik hikâyesi.",
    ],
    "opening": "Giriş: Clapham Junction, 1895",
    "closing": "Kapanış: Oscar Wilde'ın mirası",
    "closing_cue": "finale",
    "question": "Sizin en sevdiğiniz Oscar Wilde sözü hangisi? Yorumlarda yazın.",
    "hashtags": "#OscarWilde #Belgesel #DorianGray #DorianGrayinPortresi #Edebiyat #Biyografi #İngilizEdebiyatı",
    "tags": ["Oscar Wilde", "Oscar Wilde hayatı", "Oscar Wilde belgesel", "Dorian Gray'in Portresi", "Mutlu Prens",
             "Ciddi Olmanın Önemi", "Reading Zindanı Baladı", "De Profundis", "Oscar Wilde sözleri",
             "İngiliz edebiyatı", "edebiyat belgeseli", "biyografi", "yazarım kimdir"],
    "file": "wilde",
}

SHORTS = [
    {"id": "clapham", "lines": (0, 5), "hook": "Londra'nın en ünlü yazarı *peronda* aşağılandı",
     "title": "Londra'nın en ünlü yazarı tren peronunda aşağılandı… 😢 | Oscar Wilde",
     "desc": "1895'te iki oyunu aynı anda sahnelenen Oscar Wilde, birkaç ay sonra kelepçeli bir mahkûmdu.",
     "tags": ["#OscarWilde", "#edebiyat", "#tarih"]},
    {"id": "dehamdan_baska", "lines": (19, 21), "hook": "Gümrükte verdiği *efsane* cevap",
     "title": "Gümrükte verdiği efsane cevap 😎 | Oscar Wilde",
     "desc": "1882'de Amerika'ya gelen Oscar Wilde'a atfedilen meşhur söz.",
     "tags": ["#OscarWilde", "#edebiyat", "#söz"]},
    {"id": "kartvizit", "lines": (41, 46), "hook": "Onu hapse götüren *bir kartvizit*",
     "title": "Oscar Wilde'ı hapse götüren kartvizit 🃏",
     "desc": "Queensberry Markisi'nin bıraktığı kart ve Wilde'ın hayatının en büyük hatası.",
     "tags": ["#OscarWilde", "#DorianGray", "#tarih"]},
    {"id": "herkes_oldurur", "lines": (53, 57), "hook": "Hücre numarasıyla imzaladığı şiir: *C.3.3.*",
     "title": "'Herkes öldürür sevdiği şeyi' dizesinin hikâyesi 🖤 | Oscar Wilde",
     "desc": "Reading Zindanı Baladı, kapağında yazarın adı olmadan, hücre numarasıyla yayımlandı.",
     "tags": ["#OscarWilde", "#şiir", "#edebiyat"]},
]

NARRATOR_VOICE = "tr-TR-AhmetNeural"  # bu video Ahmet ile üretildi
