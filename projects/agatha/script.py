# -*- coding: utf-8 -*-
"""Agatha Christie belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py)."""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SFX("wind", gain=0.7)
SIL(0.8)
V("newlands", "pan", mode="pan")
CAP("Surrey, İngiltere · 4 Aralık 1926")
L("4 Aralık 1926. İngiltere'nin güneyinde, ıssız bir tepenin kenarında terk edilmiş bir araba bulunuyor.")
L("İçinde bir kürk manto, bir valiz ve bir ehliyet var. Ama arabanın sahibi ortada yok.")
V("young", "in", focus=(0.5, 0.3))
L("Ehliyetin üzerindeki isim: Agatha Christie. İngiltere'nin yükselen polisiye yazarı.")
SFX("clock", gain=0.6)
L("Sonraki günlerde ülke tarihinin en büyük kayıp aramalarından biri başlıyor. Binden fazla polis, binlerce gönüllü... Uçaklar bile havalanıyor.")
V("detective_mag", "in", focus=(0.5, 0.4))
L("Sherlock Holmes'un yaratıcısı Arthur Conan Doyle, onun bir eldivenini alıp bir medyuma götürüyor.")
L("Gazeteler her gün manşet atıyor: Kocası mı öldürdü? Kendini mi öldürdü? Yoksa bu, yeni bir romanın reklamı mı?")
V("hydro", "in", focus=(0.5, 0.2))
L("Ve tam on bir gün sonra, onu yüzlerce kilometre uzakta, bir otelde buluyorlar. Hem de başka bir isimle.")
MUSIC("reveal")
V("dame1964", "in", focus=(0.5, 0.3))
L("Ne olduğunu hayatı boyunca hiç anlatmadı. Bu, kendi hayatındaki en büyük gizemdi.")
L("İşte dünyanın en çok okunan polisiye yazarı Agatha Christie'nin hikâyesi.", pause=0.6)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Torquay'de Bir Çocukluk", "1890 – 1914")
MUSIC("childhood")
V("torquay1", "right")
CAP("Torquay · 1890")
L("15 Eylül 1890. İngiltere'nin güneybatısında, deniz kenarındaki Torquay kasabasında bir kız çocuğu dünyaya geliyor.")
V("child_father", "in", focus=(0.5, 0.35))
L("Babası Frederick Miller, varlıklı bir Amerikalı. Annesi Clara ise hayal gücü geniş, sıra dışı bir kadın.")
V("child2", "in", focus=(0.45, 0.4))
L("Agatha hiç okula gitmiyor. Annesi, çocukların sekiz yaşından önce okumaması gerektiğine inanıyor. Ama küçük Agatha, beş yaşında okumayı kendi kendine öğreniyor.")
L("Yalnız bir çocuk. Saatlerce hayali arkadaşlarıyla oynuyor, kafasında hikâyeler kuruyor.")
MUSIC("grief")
V("torquay2", "left")
SFX("bell", gain=0.4)
L("On bir yaşındayken babası ölüyor. Aile maddi sıkıntıya düşüyor.")
V("young", "in", focus=(0.5, 0.3))
L("Gençliğinde Paris'te şan ve piyano eğitimi alıyor. Hayali opera sanatçısı olmak. Ama sahne korkusu buna izin vermiyor.")
MUSIC("love")
V("play1912", "in", focus=(0.5, 0.4))
L("1912'de bir dansta, yakışıklı bir pilotla tanışıyor: Archie Christie.")
L("Birinci Dünya Savaşı patlarken, 1914'ün Noel arifesinde evleniyorlar.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Zehirler ve Bir Belçikalı", "1914 – 1920")
MUSIC("dark")
V("nurse", "in", focus=(0.5, 0.3))
CAP("Torquay · 1915")
L("Archie cephedeyken, Agatha kasabadaki hastanede gönüllü hemşire olarak çalışıyor. Sonra hastanenin eczanesine geçiyor.")
V("poison1", "in", focus=(0.5, 0.5))
L("İlaçları hazırlarken zehirleri yakından tanıyor: arsenik, striknin, morfin... Bu bilgi, yıllar boyunca romanlarında karşımıza çıkacak.")
V("nuxvomica", "in", focus=(0.5, 0.5))
L("Bir gün ablası ona meydan okuyor: İyi bir polisiye roman yazamazsın.")
MUSIC("rise")
V("torquay1", "in", focus=(0.6, 0.5), zoom=1.35)
L("Agatha bu meydan okumayı kabul ediyor. Torquay'de o sıralar savaştan kaçmış Belçikalı mülteciler yaşıyor. Ve aklına bir dedektif geliyor:")
V("styles_ill", "in", focus=(0.5, 0.45))
L("Kısa boylu, yumurta kafalı, bıyıklarına özenle şekil veren, kibirli ama dâhi bir Belçikalı. Gücünü, küçük gri hücrelerinden alıyor.")
L("Adı: Hercule Poirot.")
L("İşin ilginç yanı, Agatha zamanla Poirot'dan bıkacak; onu kendini beğenmiş, yorucu bir adam olarak anacak. Ama okurlar onu öyle sevecek ki, yazarı ondan asla kurtulamayacak.")
V("styles_cover", "in", focus=(0.5, 0.4))
L("İlk romanı Styles'taki Esrarengiz Olay, yayınevlerinden tek tek geri çevriliyor. Ancak 1920'de, tam dört yıl sonra yayımlanıyor.")
V("styles_plan", "in", focus=(0.5, 0.5))
L("Bir eczacılık dergisi bile, kitaptaki zehirlenmenin ne kadar doğru anlatıldığını övüyor.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "On Bir Gün", "1926 – 1928")
MUSIC("arrest")
V("tour1922", "in", focus=(0.5, 0.4))
L("1926 yılı, Agatha'nın hem zirvesi hem de dibi oluyor.")
V("detective_mag", "in", focus=(0.5, 0.3), zoom=1.3)
L("Roger Ackroyd Cinayeti yayımlanıyor. Romanın sonu öyle şaşırtıcı ki, bazı eleştirmenler okuru kandırdığını, kurallara aykırı olduğunu söylüyor.")
L("Sonunu söylemeyeceğiz. Ama bu tartışma, Agatha'yı bir anda ünlü yapıyor.")
MUSIC("grief")
V("rosalind", "in", focus=(0.5, 0.35))
L("Aynı yıl, çok sevdiği annesi ölüyor. Agatha yıkılıyor. Ve birkaç ay sonra Archie, başka bir kadına âşık olduğunu ve boşanmak istediğini söylüyor. Kadının adı: Nancy Neele.")
MUSIC("tension")
FX("snow")
SFX("wind", gain=0.6)
V("newlands", "pan", mode="pan")
CAP("3 Aralık 1926 · Gece")
L("3 Aralık gecesi, Agatha kızını yatırıyor, arabasına binip evden çıkıyor. Ve kayboluyor.")
SFX("clock", gain=0.7)
L("Polis, Archie'den şüpheleniyor. Göletler taranıyor, ormanlar didik didik aranıyor. Gazeteler, ipucu verene ödül vadediyor.")
FX("snow", on=False)
MUSIC("reveal")
V("harrogate_stray", "in", focus=(0.5, 0.5))
CAP("Harrogate · 14 Aralık 1926")
L("On bir gün sonra, kuzeydeki kaplıca kasabası Harrogate'te, bir otelin müzisyenleri tanınmış bir yüz fark ediyor.")
V("oldswan", "in", focus=(0.5, 0.5))
L("Agatha, Swan Hydropathic Oteli'nde kalıyor. Otele kaydolurken kullandığı isim ise herkesi şaşkına çeviriyor:")
L("Teresa Neele. Yani, kocasının sevgilisinin soyadı.", pause=0.6)
V("hydro", "in", focus=(0.5, 0.3), zoom=1.3)
L("Doktorlar hafıza kaybı diyor. Kimileri bunun bir reklam numarası, kimileri de kocasından intikam olduğunu düşünüyor.")
L("Agatha, otobiyografisinde bile bu on bir güne tek satır ayırmıyor. 1928'de Archie ile boşanıyorlar.")

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "Doğu Ekspresi", "1928 – 1934")
MUSIC("adventure")
V("orient1927", "up")
SFX("train", gain=0.8)
L("Hayatını yeniden kurmak isteyen Agatha, 1928 sonbaharında tek başına bir trene biniyor: Doğu Ekspresi.")
MAP()
L("Londra'dan Paris'e, oradan İstanbul'a, ve sonra Bağdat'a uzanan uzun bir yolculuk.")
V("pera", "in", focus=(0.5, 0.45))
CAP("İstanbul · Pera Palas")
L("İstanbul'da Pera Palas Oteli'nde kalıyor. Efsaneye göre, yıllar sonra en ünlü romanlarından birini burada, 411 numaralı odada yazacaktı. Bugün o oda, onun adıyla korunuyor.")
V("expedition1928", "in", focus=(0.5, 0.5))
CAP("Ur, Irak · 1930")
L("Irak'ta, antik Ur kentinin kazısını ziyaret ediyor. Ve 1930'daki ikinci ziyaretinde, genç bir arkeologla tanışıyor: Max Mallowan.")
V("mallowan1950", "in", focus=(0.5, 0.35))
L("Max, ondan on dört yaş küçük. Ama aynı yıl evleniyorlar. Bu evlilik, ömrünün sonuna kadar sürecek.")
V("ivory1", "in", focus=(0.5, 0.5))
L("Agatha, yıllarca kocasıyla birlikte Suriye ve Irak çöllerindeki kazılara katılıyor. Hatta binlerce yıllık fildişi eserleri, kendi yüz kremiyle temizliyor.")
V("orient1888", "up")
SFX("train", gain=0.6)
L("1929'da gerçek bir Doğu Ekspresi, Çerkezköy yakınlarında kara saplanıp günlerce mahsur kalıyor.")
V("orient_cairo", "in", focus=(0.5, 0.45))
L("Agatha bu olaydan ilham alıyor. Romandaki kaçırılan çocuk hikâyesini ise, 1932'de Amerika'yı sarsan Lindbergh bebeği davasından alıyor.")
L("Ve 1934'te en ünlü romanlarından biri yayımlanıyor: Doğu Ekspresinde Cinayet.")
V("pera1941", "in", focus=(0.5, 0.5))
L("Hikâye İstanbul'da da bitmiyor. 1979'da bir medyum, Pera Palas'taki o odada, döşeme tahtalarının altında gizli bir anahtar bulduğunu iddia ediyor. Gizem, yazarın ölümünden sonra bile sürüyor.")

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Ve Sonra Hiç Kimse", "1930 – 1945")
MUSIC("dark")
V("young", "in", focus=(0.5, 0.25), zoom=1.3)
L("Bu arada ikinci büyük dedektifi de doğuyor: Miss Marple. İnsan doğasını herkesten iyi tanıyan, köyünden pek ayrılmayan yaşlı bir hanım.")
V("baghdad", "right")
L("Nil'de Ölüm, Mezopotamya Cinayeti... Gezdiği her yer, bir romanın sahnesine dönüşüyor.")
V("styles_ill", "in", focus=(0.5, 0.35), zoom=1.3)
L("Romanlarını çoğu zaman küvette, elma yiyerek kurguluyor. Bazı yıllar üç kitap birden yazıyor. En sevdiği cinayet silahı ise hep aynı: zehir.")
V("poison2", "in", focus=(0.5, 0.5))
L("Mary Westmacott takma adıyla aşk romanları da yazıyor. Bu sırrı neredeyse yirmi yıl boyunca kimse çözemiyor.")
V("rosalind", "in", focus=(0.5, 0.3), zoom=1.25)
L("1939'da ise belki de en büyük başyapıtı geliyor: Ve Sonra Hiç Kimse Kalmadı.")
L("Bir adaya davet edilen on yabancı, bir tekerlemeye göre birer birer ölüyor. Bu roman, tarihin en çok satan polisiyesi oluyor: yüz milyonu aşkın kopya.")
MUSIC("arrest")
V("holland_house", "in", focus=(0.5, 0.5))
CAP("Londra · 1940")
SFX("cannon", gain=0.6)
L("İkinci Dünya Savaşı'nda Londra bombalanırken, Agatha yine bir hastane eczanesinde çalışıyor.")
V("blitz_art", "in", focus=(0.5, 0.4))
L("Ölürse ailesinin geçimsiz kalmasından korkarak iki roman yazıp bir banka kasasına kilitliyor: Poirot'nun ve Miss Marple'ın son vakaları. Bu romanlar, ancak ölümünden sonra yayımlanacak.")

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Fare Kapanı", "1952 – 1971")
MUSIC("triumph")
V("theatre", "up")
CAP("Londra · 25 Kasım 1952")
L("25 Kasım 1952. Londra'da yeni bir tiyatro oyunu sahneleniyor: Fare Kapanı.")
SFX("applause", gain=0.7)
V("jessel1953", "in", focus=(0.6, 0.35))
L("Agatha, oyunun en fazla birkaç ay oynayacağını düşünüyor. Yanılıyor.")
V("mousetrap70", "in", focus=(0.5, 0.45))
L("Fare Kapanı, yetmiş yılı aşkın süredir sahneleniyor. Dünyanın en uzun süre oynanan tiyatro oyunu.")
L("Her gösterinin sonunda seyirciden tek bir şey isteniyor: Katilin kim olduğunu kimseye söylemeyin.")
V("acropolis", "in", focus=(0.5, 0.35))
L("Agatha, oyunun bütün telif gelirini, doğum günü hediyesi olarak torunu Mathew Prichard'a veriyor.")
V("schiphol", "in", focus=(0.5, 0.4))
L("1971'de Kraliçe İkinci Elizabeth, ona İngiltere'nin en yüksek onurlarından birini veriyor. Artık o, Dame Agatha Christie.")

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Perde", "1975 – 1976")
MUSIC("death")
V("ljubljana", "in", focus=(0.5, 0.35))
L("1975'te, yıllardır kasada bekleyen roman yayımlanıyor: Perde. Hercule Poirot'nun son vakası. Ve ölümü.")
L("Poirot öldüğünde, New York Times onun için ön sayfada bir ölüm ilanı yayımlıyor. Bunu yaşayan tek kurgusal karakter o.")
L("Son romanlarında ise bir değişiklik vardı. Yıllar sonra araştırmacılar, bu kitaplarda kelime dağarcığının belirgin biçimde daraldığını buldu; Agatha'nın hayatının sonunda Alzheimer hastalığıyla mücadele ediyor olabileceğini öne sürdü.")
V("grave", "up")
SFX("bell", gain=0.6)
L("Birkaç ay sonra, 12 Ocak 1976'da, Agatha Christie seksen beş yaşında hayata gözlerini yumuyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("dame1964", "in", focus=(0.5, 0.3), zoom=1.3)
L("Bugün kitapları iki milyardan fazla satmış durumda. Guinness Rekorlar Kitabı'na göre o, tüm zamanların en çok satan romancısı.")
L("Ve dünyada eserleri en çok çevrilen yazar.")
V("ivory2", "in", focus=(0.5, 0.5))
L("Kitapları gerçek hayatları bile kurtardı. 1977'de Londra'da bir hemşire, onun Soluk At romanını okuduğu için, küçük bir hastadaki talyum zehirlenmesini fark etti ve çocuğun hayatını kurtardı.")
V("child2", "in", focus=(0.45, 0.4), zoom=1.3)
L("Otobiyografisinde ise hayata dair şunları yazmıştı:")
Q("Yaşamayı seviyorum. Bazen çılgınca, umutsuzca mutsuz oldum; ama tüm bunların içinde bile, sadece hayatta olmanın muhteşem bir şey olduğunu biliyorum.",
  "Agatha Christie · Otobiyografi", voice="anna", pause=1.4)
END()
L("Sizin en sevdiğiniz Agatha Christie romanı hangisi? Yorumlarda yazın. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "AGATHA CHRISTIE", "subtitle": "Polisiyenin Kraliçesi", "years": "1890 – 1976", "image": "dame1964"}
END = {"name": "AGATHA CHRISTIE", "years": "1890 – 1976"}
BURN_SUBS = True           # altyazı videoya gömülü
PAUSE_SCALE = 0.42         # cümleler arası boşluk kısa
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
NARRATOR_RATE = "+6%"      # akıcı, yavaş olmayan anlatım
CROP = {}

# Yabancı isimler kendi dillerindeki gibi okunsun (ekranda ve altyazıda özgün yazım kalır)
PRONOUNCE = {
    "Agatha Christie": "Egıta Kristi",
    "Agatha": "Egıta",
    "Christie": "Kristi",
    "Archie": "Arçi",
    "Torquay": "Torki",
    "Frederick Miller": "Fredrik Milır",
    "Clara": "Klera",
    "Sherlock Holmes": "Şerlok Holms",
    "Arthur Conan Doyle": "Artır Konın Doyl",
    "Hercule Poirot": "Herkül Puaro",
    "Poirot": "Puaro",
    "Miss Marple": "Mis Marpıl",
    "Marple": "Marpıl",
    "Styles": "Stayls",
    "Roger Ackroyd": "Rocır Ekroyd",
    "Nancy Neele": "Nensi Nil",
    "Teresa Neele": "Tıriza Nil",
    "Neele": "Nil",
    "Harrogate": "Herıgıt",
    "Swan Hydropathic": "Suon Haydropetik",
    "Max Mallowan": "Meks Melovın",
    "Mallowan": "Melovın",
    "Mathew Prichard": "Metyu Priçırd",
    "Elizabeth": "Elizabet",
    "Dame": "Deym",
    "New York Times": "Nyu York Tayms",
    "Guinness": "Ginıs",
    "Surrey": "Sarri",
    "Lindbergh": "Lindberg",
    "Mary Westmacott": "Meri Vestmıkot",
    "Alzheimer": "Alzaymır",
}

MAP = {
    "title": "Doğu Ekspresi ile Bağdat'a · 1928",
    "footer": "Londra'dan Bağdat'a trenle yaklaşık bir haftalık yolculuk",
    "route": [("Londra", -0.13, 51.5), ("Paris", 2.35, 48.86, "below"), ("Venedik", 12.33, 45.44, "below"),
              ("Belgrad", 20.46, 44.8), ("İstanbul", 28.97, 41.01, "below"), ("Halep", 37.16, 36.2),
              ("Bağdat", 44.36, 33.31, "below")],
    "texts": [("Karadeniz", 34.0, 43.6), ("Akdeniz", 19.0, 35.5)],
    "proj": {"lon0": -2.0, "lat0": 53.0, "x0": 470, "y0": 270, "scale": 26.0, "kx": 0.75},
    "grid": {"lon": (0, 45, 10), "lat": (32, 52, 5)},
    "curve": -0.06,
}

THUMB = {"image": "dame1964", "crop": (0.05, 0.03, 0.9), "line1": "AGATHA CHRISTIE",
         "line2": ["11 GÜN", "KAYBOLDU"], "tagline": "Polisiyenin kraliçesinin kendi gizemi"}

YOUTUBE = {
    "title": "Agatha Christie 11 Gün Boyunca Nereye Kayboldu? | Polisiyenin Kraliçesinin Hayatı (Belgesel)",
    "intro": [
        "Aralık 1926'da terk edilmiş bir araba bulundu; sahibi, İngiltere'nin yükselen polisiye yazarı Agatha Christie'ydi. "
        "Binlerce kişi onu aradı. On bir gün sonra başka bir isimle bir otelde bulundu ve ne olduğunu hiç anlatmadı.",
        "Torquay'de okula hiç gitmeyen bir kızdan, Hercule Poirot'yu yaratan savaş hemşiresine; Doğu Ekspresi, İstanbul'daki "
        "Pera Palas, Irak çöllerindeki kazılar ve 70 yıldır sahnelenen Fare Kapanı... Dünyanın en çok okunan polisiye yazarının hikâyesi.",
    ],
    "opening": "Giriş: Kayıp yazar, 1926",
    "closing": "Kapanış: Agatha Christie'nin mirası",
    "closing_cue": "finale",
    "question": "Sizin en sevdiğiniz Agatha Christie romanı hangisi? Yorumlarda yazın.",
    "hashtags": "#AgathaChristie #Belgesel #HerculePoirot #Polisiye #DoğuEkspresindeCinayet #Edebiyat #Biyografi",
    "tags": ["Agatha Christie", "Agatha Christie hayatı", "Agatha Christie belgesel", "Agatha Christie kayboldu",
             "Hercule Poirot", "Miss Marple", "Doğu Ekspresinde Cinayet", "Ve Sonra Hiç Kimse Kalmadı", "Fare Kapanı",
             "Pera Palas", "polisiye", "edebiyat belgeseli", "biyografi", "yazarım kimdir"],
    "file": "agatha",
}

SHORTS = [
    {"id": "teresa_neele", "lines": (30, 35), "hook": "Otele *kocasının sevgilisinin* adıyla kaydoldu",
     "title": "Agatha Christie 11 gün kayboldu ve otele bu isimle kaydoldu 😳",
     "desc": "1926'da İngiltere'yi ayağa kaldıran kayboluşun en şaşırtıcı detayı.",
     "tags": ["#AgathaChristie", "#gizem", "#polisiye", "#edebiyat"]},
    {"id": "pera_palas_411", "lines": (39, 39), "hook": "İstanbul'daki *411 numaralı* oda",
     "title": "Agatha Christie'nin İstanbul'daki gizemli odası: Pera Palas 411 🗝️",
     "desc": "Doğu Ekspresinde Cinayet'in efsanesi İstanbul'da başlıyor.",
     "tags": ["#AgathaChristie", "#PeraPalas", "#İstanbul", "#DoğuEkspresi"]},
    {"id": "dogu_ekspresi", "lines": (43, 46), "hook": "Gerçek Doğu Ekspresi *Çerkezköy'de* mahsur kaldı",
     "title": "Doğu Ekspresinde Cinayet gerçek bir olaydan doğdu 🚂❄️",
     "desc": "1929'da kara saplanan tren ve Pera Palas'taki gizli anahtar.",
     "tags": ["#AgathaChristie", "#DoğuEkspresindeCinayet", "#Çerkezköy", "#edebiyat"]},
    {"id": "fare_kapani", "lines": (55, 59), "hook": "70 yıldır *bitmeyen* oyun",
     "title": "Agatha Christie 'birkaç ay oynar' dedi… 70 yıldır sahnede 🎭",
     "desc": "Dünyanın en uzun süre oynanan tiyatro oyunu: Fare Kapanı.",
     "tags": ["#AgathaChristie", "#FareKapanı", "#tiyatro", "#edebiyat"]},
]

NARRATOR_VOICE = "tr-TR-AhmetNeural"  # bu video Ahmet ile üretildi
