# -*- coding: utf-8 -*-
"""Sabahattin Ali mini dizisi, Bölüm 1: Yalnız Çocuk (1907 – 1930).

Kaynak: Türkçe Vikipedi (Sabahattin Ali, seçkin madde; Korkmaz 1997, Bezirci 1987'ye dayanır), İngilizce Vikipedi
(Sabahattin Ali, Madonna in a Fur Coat), romanın 1943 tarihli ilk baskısı (Remzi Kitabevi; Wikimedia Commons'ta
kamu malı tarama). Görseller ortak klasörden (projects/sadizi_img).
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SFX("wind", gain=0.5)
SIL(0.6)
V("istranca", "in", focus=(0.5, 0.55))
CAP("Kırklareli · Haziran 1948")
L("Haziran 1948. Kırklareli'nde, Bulgaristan sınırına yakın bir yerde bir çoban, çalıların arasında bir ceset buluyor.")
L("Kimliği uzun süre belirsiz kalacak. Oysa bu adam, Türkçenin en sevilen yazarlarından biri.")
SFX("heartbeat", gain=0.6)
V("kmm_cover", "in", focus=(0.5, 0.4))
L("Ölümünden beş yıl önce küçük bir roman yayımlamıştı: Kürk Mantolu Madonna.")
L("O yıllarda eleştirmenler onu sıradan bir aşk hikâyesi diye küçümsedi. Bugün ise Türkiye'de en çok okunan kitapların başında geliyor.")
Q("Şimdiye kadar tesadüf ettiğim insanlardan bir tanesi benim üzerimde belki en büyük tesiri yapmıştır.",
  "Kürk Mantolu Madonna · 1943", voice="narrator")
MUSIC("reveal")
V("portrait", "in", focus=(0.38, 0.32))
L("Bu cümleyi yazan adam, şiirleri ve yazıları yüzünden defalarca yargılandı, defalarca hapse girdi.")
L("Adı Sabahattin Ali.")
L("Bu mini dizide, Sabahattin Ali'nin kısa ve fırtınalı hayatını dört bölümde anlatıyoruz. Birinci bölüm: Yalnız Çocuk.",
  pause=0.8)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Eğridere'den Edremit'e", "1907 – 1921")
MUSIC("childhood")
V("ardino_town", "right")
CAP("Eğridere · bugün Ardino, Bulgaristan")
L("Hikâye, Rodop Dağları'nın arasındaki küçük bir kasabada başlıyor: Eğridere.")
L("Sabahattin, 25 Şubat 1907'de burada doğuyor. Kasaba o yıllarda Osmanlı topraklarında. Bugün ise Bulgaristan'da ve adı Ardino.")
V("ardino8", "in", focus=(0.62, 0.45))
L("Babası Ali Selahattin Bey, Eğridere'de görev yapan bir subay. Annesi Hüsniye Hanım ondan on altı yaş küçük; on altı yaşında evlenmiş.")
L("Babası, oğullarına dönemin iki ünlü aydınının adını veriyor. İlk oğlunun adı Prens Sabahaddin'den geliyor. Dört yıl sonra doğan ikincisine ise şair Tevfik Fikret'in adını koyuyor: Fikret.")
L("Babasının görevleri yüzünden aile sürekli yer değiştiriyor.")
MAP()
L("Önce İstanbul, sonra Çanakkale, İzmir ve Edremit.")
V("canakkale_town", "right")
CAP("Çanakkale")
L("Sabahattin yedi yaşında İstanbul'da, Üsküdar'da okula başlıyor. Ama çok geçmeden Birinci Dünya Savaşı patlıyor.")
L("Babası Çanakkale'ye, sıkıyönetim mahkemesinin başına gönderiliyor. Aile dört yıl kadar orada kalıyor. Seferberlikte öğretmensiz kalan okul bir süre kapanıyor.")
V("smyrna1919", "in", focus=(0.5, 0.45))
CAP("İzmir · 15 Mayıs 1919")
L("Savaştan sonra babası biriktirdiği parayla İzmir'de tiyatro ya da gazino işine girmek istiyor. Ama İzmir işgal edilince bu hayal de suya düşüyor.")
V("kazdaglari", "right")
CAP("Edremit")
L("Aile, annesinin babasının yanına, Edremit'e sığınıyor. 1920'de bir kız kardeşi dünyaya geliyor: Süheyla.")
L("Edremit'in zeytinlikleri ve kasaba hayatı, yıllar sonra ilk romanı Kuyucaklı Yusuf'un dünyası olacak. Kürk Mantolu Madonna'nın Raif Efendi'si de hemen yakındaki Havran'dan.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Kitaplara Kapanan Çocuk", "1918 – 1927")
MUSIC("grief")
V("altinoluk", "right")
L("Edremit'te ilkokula gidiyor. Çocukluk arkadaşı Ali Demirel, onu yıllar sonra içine kapanık bir çocuk olarak hatırlayacak.")
L("Arkadaşlarının oyunlarına katılmıyor. Okuldan çıkınca ya eve gidip kitap okuyor ya da resim çiziyor.")
L("Evde de huzur yok. Annesi ağır ruhsal sorunlar yaşıyor ve defalarca intihara kalkışıyor.")
L("Arkadaşının anlattığına göre çok sinirli bir kadın. Küçük oğlu Fikret'e ise daha fazla yakınlık gösteriyor.")
L("Yine de Sabahattin okulda başarılı. 1921'de ilkokulu bitiriyor ve bir yıl İstanbul'da dayısının yanında kalıyor.")
V("balikesir", "in", focus=(0.5, 0.5))
CAP("Balıkesir")
L("Ardından Balıkesir'deki öğretmen okuluna, Muallim Mektebi'ne yazılıyor.")
L("Burada yazıyla tanışıyor. Şiirler ve hikâyeler yazıyor, arkadaşlarıyla bir okul gazetesi çıkarıyor, günlük tutmaya başlıyor. Okulun ikinci yılında yazılarını gazete ve dergilere göndermeye başlıyor.")
L("Okulun sıkı disiplininden bunalıyor. Fırsat buldukça okuldan kaçıp sinemaya, tiyatroya gidiyor.")
L("Müdür bunu öğrenince onu ailesinin yanına göndermekle tehdit ediyor. Genç Sabahattin intihara kalkışıyor; arkadaşları ve öğretmenleri onu son anda kurtarıyor.")
L("Yıllar sonra bu girişimi kendisi bir blöf olarak anlatacak.")
V("galata_bridge", "up", focus=(0.5, 0.5))
CAP("İstanbul")
L("Müdürün de yardımıyla İstanbul'daki öğretmen okuluna nakil oluyor.")
L("Edebiyat öğretmeni Ali Canip Yöntem onu yüreklendiriyor. Şiirleri ve hikâyeleri Çağlayan ve Akbaba gibi dergilerde çıkmaya başlıyor.")
L("21 Ağustos 1927'de öğretmenlik diplomasını alıyor. Yirmi yaşında.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Yozgat'tan Berlin'e", "1927 – 1930")
MUSIC("exile")
V("yozgat", "in", focus=(0.5, 0.5))
CAP("Yozgat")
L("İlk görev yeri Yozgat. Dayısı burada hastane başhekimi olmuş ve yeğenini de yanına almak istemiş.")
L("Sabahattin, Cumhuriyet İlkokulu'nda öğretmenlik yapıyor. Ama yazdıklarını okuyacak, onu anlayacak kimseyi bulamıyor.")
L("İstanbul'daki arkadaşı Nahit Hanım'a yazdığı mektuplarda yalnızlığından yakınıyor.")
L("Nahit Hanım'a âşık. Ama bu aşk hiç karşılık bulmayacak. Yozgat'ta yazdığı şiirlerin çoğu ona; 1928'de yayımlanan Bir Macera adlı şiirini de ona ithaf ediyor.")
V("potsdamer_platz", "in", focus=(0.5, 0.5))
CAP("Berlin · 1920'ler")
L("Bir yıl sonra hayatı birden değişiyor. Genç Cumhuriyet, Kasım 1928'de onu eğitim için Almanya'ya gönderiyor.")
L("Berlin'de on beş gün kaldıktan sonra Potsdam'a yerleşiyor. Yaşlı bir kadının evinde pansiyoner oluyor.")
V("potsdam1930", "in", focus=(0.5, 0.45))
CAP("Potsdam · 1930")
L("Almanya'ya giden öğrenci grubundan Melahat Togar'ın anlattığına göre, Almancayı henüz tam öğrenmeden bu dilde kitaplar okumaya başlıyor. Turgenyev'i, Gorki'yi, Poe'yu, Maupassant'ı, Kleist'i ve Thomas Mann'ı bu dilde tanıyor.")
L("Yılbaşında Nahit Hanım'a hediye olarak şiirlerini gönderiyor. Cevap gelmiyor.")
V("wannsee", "right")
L("Almanya'da başka bir kadına ilgi duyuyor. Mektuplarında ondan Fräulein Puder diye söz ediyor.")
L("Yıllar sonra yazacağı romanın kahramanının adı da Maria Puder olacak.")
L("Kızı Filiz Ali ise babasının mektuplarında, Berlin'de tanıdığı Maria adında bir kadından söz ettiğini anlatacak. Uzun yürüyüşlere çıkıyor, bazen el ele tutuşuyorlardı.")
L("Yıllar sonra romanında, Berlin'de yalnız bir genç olan Raif'e şu cümleyi yazdıracak:")
Q("Beni kemiren sadece büyük bir yalnızlık hissi idi.", "Kürk Mantolu Madonna · 1943", voice="narrator")
V("unter_den_linden", "left")
L("Almanya'da dört yıl kalması planlanmış. Ama ikinci yılını bitiremeden, 1930 Mart'ında Türkiye'ye dönüyor.")
L("Neden döndüğü bugün bile tartışmalı. Arkadaşı Nihal Atsız'a anlattığına göre, Türkleri aşağılayan bir Alman öğrenciyi dövmüştü. Başka bir iddiaya göre ise komünizm propagandası yapmıştı.")
L("O gün yakın arkadaş olan bu iki adam, yıllar sonra mahkemede karşı karşıya gelecek.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("tension")
V("sinop_prison", "in", focus=(0.5, 0.55))
L("Bir sonraki bölümde: Öğretmen olarak Anadolu'ya dönen Sabahattin, bir şiir yüzünden tutuklanıyor ve Sinop Cezaevi'nde Türkçenin en bilinen hapishane şiirlerinden birini yazıyor.",
  pause=1.4)
END()
L("İkinci bölümü kaçırmamak için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "SABAHATTİN ALİ", "subtitle": "Bölüm 1 · Yalnız Çocuk", "years": "1907 – 1930", "image": "ardino_town"}
END = {"name": "SABAHATTİN ALİ", "years": "Bölüm 1 · Yalnız Çocuk"}
NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"
PRONOUNCE_WITH_MULTILINGUAL = True
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
CROP = {"canakkale_town": (0.075, 0.44, 0.012, 0.197)}
# TTS-only spellings; the on-screen quote and subtitles keep the original wording
# TTS-only punctuation where the multilingual voice slipped into English or French (subtitles keep the text)
PRONOUNCE = {"Fräulein": "Froylayn", "katılmıyor. Okuldan": "katılmıyor; okuldan", "bunalıyor. Fırsat": "bunalıyor; fırsat",
             "yüreklendiriyor. Şiirleri": "yüreklendiriyor; şiirleri", "âşık. Ama": "âşık; ama", "Maupassant'ı": "Mopasan'ı"}

MAP = {
    "title": "Bir çocukluk, beş şehir",
    "footer": "Eğridere'den İstanbul'a, oradan Çanakkale, İzmir ve Edremit'e",
    "route": [("Eğridere", 25.13, 41.58), ("İstanbul", 28.98, 41.01), ("Çanakkale", 26.41, 40.15, "below"),
              ("İzmir", 27.14, 38.42, "below"), ("Edremit", 27.02, 39.59)],
    "refs": [("Balıkesir", 27.88, 39.65), ("Edirne", 26.56, 41.68)],
    "texts": [("Ege Denizi", 25.6, 39.2), ("Marmara", 28.0, 40.75)],
    "proj": {"lon0": 27.0, "lat0": 42.0, "x0": 960, "y0": 255, "scale": 150.0, "kx": 0.766},
    "grid": {"lon": (24, 30, 2), "lat": (38, 42, 1)},
    "curve": -0.12,
}

THUMB = {"image": "portrait", "crop": (0.0, 0.0, 0.62), "line1": "SABAHATTİN ALİ",
         "line2": ["BÖLÜM 1", "YALNIZ ÇOCUK"], "tagline": "Kürk Mantolu Madonna'nın yazarı kimdi?"}

YOUTUBE = {
    "title": "Sabahattin Ali | Bölüm 1: Yalnız Çocuk",
    "intro": [
        "Rodop Dağları'nda küçük bir kasabada doğdu, savaşlar ve göçlerle geçen bir çocukluğun ardından kitaplara "
        "kapandı. Sabahattin Ali mini dizisinin ilk bölümünde Eğridere'den Edremit'e uzanan çocukluğunu, öğretmen "
        "okulundaki yıllarını, Yozgat'taki yalnızlığını ve Kürk Mantolu Madonna'nın izlerini taşıyan Almanya günlerini "
        "anlatıyoruz.",
        "Bölümler: 1 Yalnız Çocuk · 2 Aldırma Gönül · 3 Kürk Mantolu Madonna · 4 Kırık Gözlük.",
        "Romandan alınan cümle, Kürk Mantolu Madonna'nın 1943 tarihli ilk baskısından (Remzi Kitabevi) aktarılmıştır.",
    ],
    "opening": "Giriş: Sınırdaki ceset",
    "closing": "Kapanış ve bir sonraki bölüm",
    "closing_cue": "tension",
    "question": "Sabahattin Ali'nin ilk okuduğunuz kitabı hangisiydi? Yorumlarda yazın.",
    "hashtags": "#SabahattinAli #KürkMantoluMadonna #Belgesel #MiniDizi #TürkEdebiyatı #Edebiyat",
    "tags": ["Sabahattin Ali", "Sabahattin Ali hayatı", "Sabahattin Ali belgesel", "Sabahattin Ali mini dizi",
             "Kürk Mantolu Madonna", "Eğridere", "Ardino", "Maria Puder", "Türk edebiyatı", "edebiyat belgeseli",
             "biyografi", "yazarım kimdir"],
    "file": "sabahattinali_bolum1",
}

SHORTS = [
    {"id": "fraulein_puder", "lines": (39, 44), "hook": "Maria Puder *gerçek miydi?*",
     "title": "Kürk Mantolu Madonna'daki Maria Puder gerçek miydi? 🧥 | Sabahattin Ali, Bölüm 1",
     "desc": "Sabahattin Ali'nin Almanya yılları ve romanın kahramanının izleri.",
     "tags": ["#SabahattinAli", "#KürkMantoluMadonna", "#edebiyat", "#minidizi"]},
]
