# -*- coding: utf-8 -*-
"""Sabahattin Ali mini dizisi, Bölüm 4: Kırık Gözlük (1944 – 1948).

Kaynak: Türkçe Vikipedi (Sabahattin Ali, Irkçılık-Turancılık Davası, Markopaşa maddeleri; Korkmaz 1997,
Çukurkavaklı 2012, Erer 1985), İngilizce Vikipedi (Sabahattin Ali). Aziz Nesin'in tanıklığı: Birlikte Yaşadıklarım
Birlikte Öldüklerim (Türkçe Vikipedi'deki alıntı). Aliye Ali'nin sözü: Korkmaz 1997.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SFX("wind", gain=0.45)
SIL(0.6)
V("istranca2", "in", focus=(0.5, 0.5))
CAP("1948")
L("1948. Bir savcı, yazar Aziz Nesin'i tanık olarak odasına çağırıyor.")
L("Masanın altındaki beyaz bir torbadan eşyaları birer birer çıkarıyor. Bir pantolon. İkiye kırılmış bir pipo. Yeşil mürekkeple yazılmış bir not defteri.")
L("Aziz Nesin önce hiçbirini tanımıyormuş gibi yapıyor. Baskı yıllarıdır; doğruyu söylemenin başına ne açacağını bilmiyor.")
V("portrait", "in", focus=(0.32, 0.25))
SFX("heartbeat", gain=0.6)
L("Sonra savcı torbadan kırık gözlük camları çıkarıyor. Çerçevesiz, gümüş saplı bir gözlüğün camları.")
Q("Savcının elindeki kırık gözlük camlarına baktım, gözlerim doldu.",
  "Aziz Nesin · Birlikte Yaşadıklarım Birlikte Öldüklerim", voice="narrator")
MUSIC("death")
V("istranca", "in", focus=(0.5, 0.55))
L("Bulgaristan sınırında, çalıların arasında bir ceset bulunmuştu. Eşyalar onun üstünden çıkmıştı.")
L("Hepsi, Aziz Nesin'in yakın arkadaşı Sabahattin Ali'nindi.")
L("Önceki bölümde Kürk Mantolu Madonna'nın doğuşunu anlattık. Son bölüm: Kırık Gözlük.", pause=0.8)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Vatan Haini", "1944 – 1945")
MUSIC("arrest")
V("atsiz", "in", focus=(0.5, 0.3))
L("1944 baharı. Nihal Atsız, Orhun dergisinde Başbakan Şükrü Saracoğlu'na iki açık mektup yayımlıyor.")
L("Devletin kadrolarına komünistlerin yerleştirildiğini öne sürüyor. Hedef aldığı isimlerden biri de eski arkadaşı Sabahattin Ali.")
L("Onu herkesçe bilinen bir komünist olmakla, Atatürk'e ve İnönü'ye hakaret etmekle suçluyor ve vatan haini diye niteliyor.")
L("Bunun üzerine Sabahattin Ali, Atsız'a hakaret davası açıyor.")
V("atsiz_trial", "in", focus=(0.5, 0.45))
L("İlk duruşma 26 Nisan 1944'te Ankara'da görülüyor. Salon dinleyicilerle dolu. Sabahattin Ali mahkemeye avukatsız geliyor.")
CAP("Atsız mahkemeye giderken · 3 Mayıs 1944")
L("Dava 3 Mayıs'a erteleniyor. O gün Atsız'ı destekleyen öğrenciler komünizm aleyhine gösteriler yapıyor. Salona giremeyenler İstiklal Marşı söyleyerek Ulus Meydanı'na yürüyor.")
V("ulus1930s", "right")
CAP("Ulus, Ankara")
L("Yüz altmış beş üniversiteli gözaltına alınıyor. Ardından Atsız ve arkadaşları, Irkçılık-Turancılık davasında yargılanacak.")
L("Hakaret davasında ise Atsız altı ay hapis cezası alıyor. Ama ceza indirilip erteleniyor.")
V("musiki", "in", focus=(0.5, 0.5))
L("Bu günlerde konservatuvarda Cumhurbaşkanı İsmet İnönü ile karşılaşıyor. Aralarında kısa bir konuşma geçiyor.")
Q("Nasılsın? Sağ olun, iyiyim paşam. Daha iyi olacaksın.", "İsmet İnönü ile Sabahattin Ali", voice="narrator",
  show="— Nasılsın? / — Sağ olun, iyiyim paşam. / — Daha iyi olacaksın.")
V("radio_house", "right")
CAP("Ankara · 1940'lar")
L("Ama işler daha iyiye gitmiyor. Üçüncü kez askere çağrılıyor. Dönünce bakanlık emrine alınıyor ve konservatuvardan ayrılıyor.")
L("4 Aralık 1945'te İstanbul'da komünizm karşıtı gösteriler patlıyor. Sabahattin Ali'nin de içinde olduğu bazı kurumlar saldırıya uğruyor.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Markopaşa", "1946 – 1947")
MUSIC("rise")
V("galata_bridge", "up", focus=(0.5, 0.5))
CAP("İstanbul")
L("1946'da ailesini Ankara'da bırakıp İstanbul'a geliyor. Artık siyasetle daha yakından ilgilenmek istiyor.")
# markopasa1/2: typographic cards made by make_cards.py (no photo of the paper available)
V("markopasa1", "pan")
L("Aziz Nesin'le birlikte haftalık bir mizah gazetesi çıkarıyorlar: Markopaşa. İlk sayı 25 Kasım 1946'da çıkıyor.")
L("Gazetenin adı, Aziz Nesin'in daha önce Gerçek gazetesinde yazdığı Markopaşa'ya Şikâyet köşesinden geliyor.")
L("Kadroda Rıfat Ilgaz ve Esat Adil de var. Karikatürleri Mim Uykusuz çiziyor. Başyazar ise Sabahattin Ali.")
V("ulus_night", "in", focus=(0.5, 0.5))
L("Gazete, dönemin iktidarını sert bir dille eleştiriyor. Tirajı altmış yetmiş bine ulaşıyor. O yıllarda en çok satan gazetelerin tirajı bile elli bini geçmiyor.")
V("markopasa2", "pan")
L("Sayılar toplatılıyor, yazarlara dava üstüne dava açılıyor. Gazete bir ara şu notla çıkıyor: Yazarları hapishanede olmadığı zamanlar çıkar.")
L("Kapatıldıkça yeni adlarla yeniden çıkıyor: Merhumpaşa, Malumpaşa, Ali Baba…")
V("pasakapisi", "left")
CAP("Paşakapısı Cezaevi, Üsküdar")
L("Davaya konu olan yazıların çoğu aslında Aziz Nesin'in ve Rıfat Ilgaz'ın. Ama gazetenin sorumlusu olduğu için hapse giren Sabahattin Ali oluyor.")
L("Paşakapısı Cezaevi'nde yattıktan sonra 10 Eylül 1947'de tahliye ediliyor.")
V("sultanahmet_prison", "up", focus=(0.5, 0.5))
CAP("Sultanahmet Cezaevi")
L("Çok geçmeden Sırça Köşk adlı öyküsü Bakanlar Kurulu kararıyla toplatılıyor. Kendisi de bu kez Sultanahmet Cezaevi'ne gönderiliyor.")
L("31 Aralık 1947'de serbest kalıyor. Gazeteleri kapatılmış, parası tükenmiş.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Son Yolculuk", "1948")
MUSIC("dark")
V("couple", "in", focus=(0.62, 0.4))
L("Yeni bir iş deniyor. Adalet Cimcoz'un yardımıyla bir kamyon alıp nakliyecilik yapmaya karar veriyor.")
L("Eşi Aliye Hanım, o günleri yıllar sonra şöyle anlatacak:")
Q("1947'de Markopaşa'nın çıkmasıyla hayatımız bozuldu. Yurt dışına gitmek istiyordu: İngiltere veya Fransa'ya falan.",
  "Aliye Ali", voice="narrator")
L("Ama ona pasaport verilmiyor. Önce Suriye sınırından kaçmayı deniyor; başaramıyor.")
V("portrait", "in", focus=(0.38, 0.3))
L("Mart 1948'in sonlarında, evinde kaldığı Mehmet Ali Cimcoz'la sabaha karşı beş sularında vedalaşıyor.")
Q("Edirne'ye peynir götüreceğim.", "Sabahattin Ali · Mart 1948", voice="narrator")
L("Asıl amacını söylemiyor; Cimcoz'un gizli servisle bağlantılı olduğundan şüpheleniyor. Gerçek hedefi, Bulgaristan sınırını geçip Avrupa'ya ulaşmak.")
MAP()
L("Paşakapısı Cezaevi'nden tanıdığı Berber Hasan, onu kendisine yol gösterecek adamla tanıştırıyor: Ali Ertekin. Silah çaldığı için ordudan atılmış eski bir subay.")
V("duzorman", "right")
CAP("Kırklareli")
L("Bir kamyonla Kırklareli'ne doğru yola çıkıyorlar. Bir yerde şoförü bırakıp ikisi devam ediyor.")
SFX("heartbeat", gain=0.5)
L("Ve sınıra yakın bir yerde, Sabahattin Ali kitap okurken, Ertekin elindeki sopayla başına defalarca vurarak onu öldürüyor.")
L("Tarih büyük ihtimalle 1 ya da 2 Nisan 1948. Sabahattin Ali kırk bir yaşında.")
V("uskup", "in", focus=(0.5, 0.5))
L("Cesedini iki buçuk ay sonra, Sazara köyü yakınlarında bir çoban buluyor.")
L("Bir süre sonra Ertekin, Bulgaristan'a insan kaçıran bir şebekeyle birlikte yakalanıyor ve cinayeti itiraf ediyor. Gerekçe olarak, Sabahattin Ali'nin millî hislerini tahrik ettiğini söylüyor.")
V("istranca2", "right")
L("İdamla yargılanıyor. Ama yalnızca dört yıl hapis cezası alıyor ve kısa süre sonra serbest kalıyor.")
L("Ertekin'in gizli servisle bağlantılı olduğu hep iddia edildi. Sabahattin Ali'nin nasıl ve kimin eliyle öldüğü bugün hâlâ tartışılıyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("memorial_rock", "in", focus=(0.45, 0.4))
L("Öldürüldüğü yerde bugün temsili bir mezar taşı duruyor. Zaman zaman orada anmalar yapılıyor.")
V("ardino_bust", "up", focus=(0.5, 0.4))
CAP("Ardino · Eğridere")
L("Doğduğu kasabada, bugünkü Ardino'da ise bir büstü var.")
V("bust_kirklareli", "in", focus=(0.5, 0.45))
CAP("Kırklareli")
L("Şiirleri yıllar sonra bestelendi. Aldırma Gönül, Leylim Ley, Çocuklar Gibi… Ahmet Kaya'dan Sezen Aksu'ya, Edip Akbayram'dan Zülfü Livaneli'ye birçok sanatçı onun dizelerini söyledi.")
L("Yaşar Kemal'den Orhan Kemal'e, kendisinden sonra gelen birçok yazar onun açtığı yoldan yürüdü.")
V("kmm_cover", "in", focus=(0.5, 0.45))
L("Kürk Mantolu Madonna ise Türkiye'de en çok okunan kitapların başına yerleşti. 2016'da İngilizce olarak Penguin Klasikleri arasında yayımlandı.")
L("2019'da, ölümünün üzerinden yetmiş yıl geçince eserleri kamu malı oldu. Yirmi altı yayınevi kitaplarını basmaya başladı.")
V("ardino_town", "right")
Q("Bir gün kadrim bilinirse, ismim ağza alınırsa, yerim soran bulunursa: benim meskenim dağlardır.",
  "Sabahattin Ali · Dağlar", voice="narrator", pause=1.6,
  show="Bir gün kadrim bilinirse, / İsmim ağza alınırsa, / Yerim soran bulunursa: / Benim meskenim dağlardır.")
END()
L("Sabahattin Ali mini dizisini izlediğiniz için teşekkürler. Siz onun hangi kitabını okudunuz? Yorumlarda bize yazın. Yeni belgeseller için kanala abone olabilirsiniz.",
  pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "SABAHATTİN ALİ", "subtitle": "Bölüm 4 · Kırık Gözlük", "years": "1944 – 1948", "image": "istranca"}
END = {"name": "SABAHATTİN ALİ", "years": "Bölüm 4 · Kırık Gözlük"}
NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"
PRONOUNCE_WITH_MULTILINGUAL = True
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
CROP = {}
# TTS-only spelling and punctuation where the multilingual voice slipped into English or French
# (each variant checked with Whisper; subtitles and quote cards keep the text)
PRONOUNCE = {"Savcının elindeki": "Savcı'nın elindeki", "anlattık. Son bölüm": "anlattık; son bölüm",
             "baharı. Nihal": "baharı: Nihal", "görülüyor. Salon": "görülüyor; salon", "yapıyor. Salona": "yapıyor; salona",
             "Nasılsın": "Nasıl'sın", "var. Karikatürleri": "var; karikatürleri",
             "eleştiriyor. Tirajı altmış yetmiş": "eleştiriyor; tirajı altmış, yetmiş", "kalıyor. Gazeteleri": "kalıyor; gazeteleri",
             "yargılanıyor. Ama": "yargılanıyor; ama"}

MAP = {
    "title": "1948: Son yolculuk",
    "footer": "İstanbul'dan Kırklareli'ne, Bulgaristan sınırına",
    "route": [("İstanbul", 28.98, 41.01, "below"), ("Kırklareli", 27.22, 41.73)],
    "refs": [("Edirne", 26.56, 41.68)],
    "texts": [("Bulgaristan", 26.9, 42.25), ("Karadeniz", 28.75, 41.75), ("Marmara", 28.1, 40.85)],
    "proj": {"lon0": 27.8, "lat0": 42.45, "x0": 960, "y0": 300, "scale": 260.0, "kx": 0.75},
    "grid": {"lon": (26, 30, 1), "lat": (40.5, 42.5, 0.5)},
    "curve": -0.15,
}

THUMB = {"image": "portrait", "crop": (0.0, 0.0, 0.62), "line1": "SABAHATTİN ALİ",
         "line2": ["BÖLÜM 4", "KIRIK GÖZLÜK"], "tagline": "Sınırda öldürülen yazar"}

YOUTUBE = {
    "title": "Sabahattin Ali | Bölüm 4: Kırık Gözlük",
    "intro": [
        "Eski bir arkadaşı onu vatan haini ilan etti; çıkardığı mizah gazetesi toplatıldı, kendisi yeniden hapse girdi. "
        "Pasaport verilmeyince Bulgaristan sınırını kaçak yoldan geçmeye çalıştı ve geri dönmedi. Sabahattin Ali mini "
        "dizisinin son bölümünde Atsız davasını, Markopaşa'yı, son yolculuğunu ve bugün hâlâ tartışılan ölümünü anlatıyoruz.",
        "Bölümler: 1 Yalnız Çocuk · 2 Aldırma Gönül · 3 Kürk Mantolu Madonna · 4 Kırık Gözlük.",
    ],
    "opening": "Giriş: Savcının odasındaki eşyalar",
    "closing": "Kapanış: Benim meskenim dağlardır",
    "closing_cue": "finale",
    "question": "Siz Sabahattin Ali'nin hangi kitabını okudunuz? Yorumlarda yazın.",
    "hashtags": "#SabahattinAli #Markopaşa #KürkMantoluMadonna #Belgesel #MiniDizi #TürkEdebiyatı",
    "tags": ["Sabahattin Ali", "Sabahattin Ali ölümü", "Sabahattin Ali cinayeti", "Markopaşa", "Aziz Nesin",
             "Nihal Atsız", "Ali Ertekin", "Kırklareli", "Sabahattin Ali belgesel", "Sabahattin Ali mini dizi",
             "Türk edebiyatı", "yazarım kimdir"],
    "file": "sabahattinali_bolum4",
}

SHORTS = [
    {"id": "kirik_gozluk", "lines": (0, 6), "hook": "Savcı torbadan *kırık bir gözlük* çıkardı",
     "title": "Aziz Nesin kırık gözlüğü görünce anladı 👓 | Sabahattin Ali, Bölüm 4",
     "desc": "Aziz Nesin, Sabahattin Ali'nin eşyalarını savcının odasında nasıl tanıdığını anlatıyor.",
     "tags": ["#SabahattinAli", "#AzizNesin", "#edebiyat", "#minidizi"]},
]
