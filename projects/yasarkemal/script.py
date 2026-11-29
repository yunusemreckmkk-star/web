# -*- coding: utf-8 -*-
"""Yaşar Kemal belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py).

Anlatıcı: William (çok dilli). Cümleler tools/qa_pron.py ile tek tek kontrol edilir; Türkçe dışına kayan
cümleler yeniden yazılır.
Not: Yaşar Kemal'in özgür lisanslı fotoğrafı bulunmadığı için yüzü yalnızca Yılmaz Büyükerşen Balmumu
Heykeller Müzesi'ndeki heykeliyle (CC BY-SA) gösterilir; geri kalan görseller mekânlar ve dönem fotoğraflarıdır.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SFX("wind", gain=0.5)
SIL(0.6)
V("hemite_castle", "in", focus=(0.5, 0.5))
CAP("Hemite köyü, Çukurova · 1920'ler")
L("Çukurova'da küçük bir köy. Köyün camisinde cemaat namaz kılıyor.")
L("Saflardan birinde Sadık Efendi adında bir adam var. Yanında da dört buçuk yaşındaki oğlu duruyor.")
SFX("heartbeat", gain=0.7)
V("ceyhan_gokcedam", "in", focus=(0.5, 0.5))
L("Birden, Sadık Efendi'nin evlatlığı Yusuf elinde bir bıçakla camiye giriyor ve onu namazın ortasında bıçaklıyor.")
L("Küçük çocuk, babasının öldürülüşünü kendi gözleriyle görüyor. O günden sonra kekelemeye başlıyor ve yıllarca doğru dürüst konuşamıyor.")
V("kadirli_village", "right")
L("Ama tuhaf bir şey oluyor. Türkü söylediğinde, destan anlattığında kekemeliği tamamen kayboluyor.")
MUSIC("reveal")
V("wax", "in", focus=(0.42, 0.25))
L("O çocuk büyüyünce Çukurova'nın acısını ve umudunu bütün dünyaya anlatacak. Kitapları kırktan fazla dile çevrilecek.")
L("Adı Kemal Sadık Gökçeli. Dünya onu başka bir adla tanıyacak: Yaşar Kemal.", pause=0.6)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Hemite", "1915 – 1935")
MUSIC("childhood")
V("van_nomads", "right")
CAP("Van · 1915")
L("Hikâye aslında çok daha önce, Van'da başlıyor. Birinci Dünya Savaşı sırasında Rus orduları bölgeye girince, ailesi yurdunu bırakıp yollara düşüyor.")
MAP()
L("Uzun bir göçün sonunda Akdeniz'e yakın bereketli bir ovaya, Çukurova'ya varıyorlar ve bugünkü Osmaniye'ye bağlı Hemite köyüne yerleşiyorlar.")
V("hemite_castle2", "in", focus=(0.5, 0.5))
CAP("Hemite · 1923")
L("Hemite, Ceyhan Nehri'nin kıyısında, eski bir kalenin eteğine kurulmuş küçük bir köy.")
L("Kemal, 1923'te bu köyde doğuyor. Kendi doğum gününü hiçbir zaman tam olarak bilmeyecek.")
V("ceyhan_gokcedam2", "left")
L("Çocukluğu, Ceyhan Nehri'nin kıyısında, Toros Dağları'nın gölgesinde geçiyor.")
L("Daha dört yaşındayken bir kurban kesimi sırasında savrulan bir bıçak, küçük Kemal'in gözüne isabet ediyor. Bir gözünü ömür boyu kaybediyor.")
L("Bir yıl sonra da babası camide öldürülüyor.")
V("kadirli_highland", "in", focus=(0.5, 0.5))
L("Kemal, köy köy dolaşan âşıkların anlattığı destanları dinleyerek büyüyor. Kekemeliğine rağmen kendisi de küçük yaşta destanlar söylemeye başlıyor.")
L("On iki yaşına geldiğinde ise kekemeliği kendiliğinden geçiyor.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Okul Yolu", "1932 – 1950")
MUSIC("hope")
V("cukurova1974", "right")
L("Kemal okumayı çok istiyor ama köyde okul yok. Her gün kilometrelerce yürüyerek komşu köy Burhanlı'nın okuluna gidiyor.")
L("Okuma yazma öğrenince, köylülerin mektuplarını o yazmaya başlıyor.")
V("adana_ulucami", "in", focus=(0.5, 0.4))
CAP("Adana · 1940'lar")
L("Ortaokula Adana'da başlıyor ama yoksulluk yüzünden okulu bırakmak zorunda kalıyor.")
V("cotton1972", "right")
L("Sonra Çukurova'nın en ağır işlerinde çalışıyor. Pamuk tarlalarında ırgat kâtipliği yapıyor, traktör sürüyor, çeltik tarlalarında su bekçiliği yapıyor.")
V("camp1972", "left")
L("Sabahtan akşama kadar tarlada çalışan ırgatların hikâyelerini dinliyor. Bu insanlar bir gün onun romanlarının kahramanları olacak.")
L("Sıtmanın, yoksulluğun ve ağaların baskısının ortasında yaşayan bu insanları çok yakından tanıyor.")
MUSIC("rise")
V("adana_taskopru", "in", focus=(0.5, 0.5))
CAP("Adana Halkevi · 1942")
L("1942'de Adana Halkevi'nin kütüphanesinde memur olarak işe giriyor ve bulduğu her kitabı okuyor.")
V("abidin", "in", focus=(0.5, 0.3))
L("Bu yıllarda İstanbul'dan Adana'ya sürgün edilen ressam Abidin Dino ile tanışıyor. Abidin Dino'nun okuttuğu Don Kişot, onu derinden etkiliyor.")
V("signature", "in", mode="framed")
CAP("1943")
L("1943'te ilk kitabı yayımlanıyor: Çukurova'da ve Toroslar'da derlediği ağıtlardan oluşan Ağıtlar.")
L("Bu kitapla, kaybolmak üzere olan sözlü halk edebiyatının hazinelerini kayda geçiriyor.")
V("kadirli_village", "in", focus=(0.6, 0.5), zoom=1.3)
CAP("Kadirli")
L("Ardından Kadirli'de arzuhalcilik yapıyor; okuma yazma bilmeyen köylüler için dilekçe yazıyor ve onların dertlerini dinliyor.")
L("Bu yıllar ona insanların en gizli dertlerini, umutlarını ve korkularını öğretiyor.")
SFX("chains", gain=0.5)
L("1950'de komünizm propagandası yaptığı suçlamasıyla tutuklanıyor ve bir süre hapiste kalıyor.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Yaşar Kemal Doğuyor", "1951 – 1955")
MUSIC("adventure")
V("galata1950", "up")
CAP("İstanbul · 1951")
SFX("waves", gain=0.4)
L("1951'de İstanbul'a geliyor. Bir süre işsiz kaldıktan sonra Cumhuriyet gazetesinde muhabir olarak çalışmaya başlıyor.")
V("karakoy", "right")
L("Yazılarını artık yeni bir adla imzalıyor: Yaşar Kemal.")
V("typewriter", "in", focus=(0.5, 0.5))
SFX("pen", gain=0.5)
L("Anadolu'yu köy köy dolaşarak yazdığı röportajlar büyük ilgi görüyor. Yoksulluğu, kuraklığı ve unutulmuş insanları anlatıyor.")
L("Gazetede on iki yıl çalışıyor ve bu yıllarda ülkenin en çok okunan röportaj yazarlarından biri oluyor.")
L("1952'de ilk öykü kitabı Sarı Sıcak yayımlanıyor ve edebiyat çevrelerinin dikkatini çekiyor.")
MUSIC("love")
V("galata1950", "in", focus=(0.5, 0.65), zoom=1.3)
L("1952'de Thilda Serrero ile evleniyor. Thilda, ömrü boyunca onun en büyük destekçisi olacak ve kitaplarının birçoğunu İngilizceye çevirecek.")

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "İnce Memed", "1953 – 1984")
MUSIC("triumph")
V("taurus_tufanbeyli", "right")
CAP("Toroslar")
L("1953'te Cumhuriyet gazetesinde bir roman tefrika edilmeye başlıyor. Kahramanı, Toros dağlarının yoksul bir köyünden zayıf, ince bir çocuk: Memed.")
V("taurus1973", "in", focus=(0.5, 0.5))
SFX("gallop", gain=0.5)
L("Memed, köyünü ezen zalim Abdi Ağa'ya başkaldırıyor ve dağa çıkıp eşkıya oluyor. Ağaların zulmüne karşı yoksul köylülerin umudu haline geliyor.")
L("Roman, Toroslar'da yıllarca anlatılan eşkıya hikâyelerinden ve Yaşar Kemal'in çocukluğunda dinlediği destanlardan besleniyor.")
V("taurus_clouds", "left")
L("1955'te kitap olarak yayımlanan İnce Memed, Türkiye'de büyük bir olay oluyor. Ertesi yıl Varlık Roman Armağanı'nı kazanıyor.")
L("Aynı yıl, Çukurova'daki çeltik ağalarının hikâyesini anlatan Teneke de yayımlanıyor.")
COUNTER("40+ DİL")
L("Roman zamanla kırktan fazla dile çevriliyor ve Yaşar Kemal'i dünyanın dört bir yanında tanınan bir yazar yapıyor.")
V("ustinov", "in", focus=(0.5, 0.3))
L("1984'te ünlü oyuncu Peter Ustinov, romanı sinemaya uyarlıyor. İnce Memed, Türk edebiyatının dünyada en çok okunan romanlarından biri haline geliyor.")
L("Yaşar Kemal, Memed'in hikâyesini otuz yılı aşkın bir sürede, 1987'de yayımlanan dördüncü cildiyle tamamlıyor.")

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Çukurova Destanı", "1960 – 1980")
MUSIC("hope")
V("workers1984", "right")
L("Yaşar Kemal artık durmadan yazıyor. Orta Direk, Yer Demir Gök Bakır ve Ölmez Otu romanlarında, Toros köylülerinin pamuk toplamak için Çukurova'ya inişini anlatıyor.")
V("agri", "right")
L("Ağrı Dağı Efsanesi'nde bir halk destanını yeniden yazıyor. Binboğalar Efsanesi'nde ise yerleşik hayata zorlanan göçebe Yörüklerin dramını anlatıyor.")
V("yoruk_caravan", "left")
L("Onun romanlarında Çukurova'nın ovası, dağları, kuşları ve çiçekleri bile birer karakter gibi yaşıyor. Bazı eleştirmenler onu Homeros'a benzetiyor.")
MUSIC("arrest")
V("nomads_taurus", "in", focus=(0.5, 0.5))
L("Siyasetten de uzak durmuyor. Türkiye İşçi Partisi'ne katılıyor; 1971 muhtırasından sonra bir süre tutuklu kalıyor.")
MUSIC("love")
V("fishing_boats", "right")
CAP("İstanbul")
L("İstanbul'un denizini ve balıkçılarını da yazıyor. Deniz Küstü romanında, kirlenen bir denizin ve bir balıkçının hikâyesini anlatıyor.")
L("Fransa'da da çok sevilen bir yazar oluyor ve ülkenin en yüksek nişanı olan Légion d'honneur ile ödüllendiriliyor.")
V("wax", "in", focus=(0.42, 0.25), zoom=1.25)
L("Bu yıllarda adı Nobel Edebiyat Ödülü için sürekli anılıyor. Yıllarca ödülün en güçlü adayları arasında gösteriliyor.")

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Kalemin Bedeli", "1995 – 1997")
MUSIC("dark")
V("typewriter2", "in", focus=(0.5, 0.5))
CAP("1995")
L("1995'te Alman Der Spiegel dergisinde yayımlanan bir makalesinde, Kürt meselesinde devletin politikalarını sert bir dille eleştiriyor.")
SFX("knock", gain=0.6)
L("Yetmiş iki yaşındaki yazar, bu makale yüzünden Devlet Güvenlik Mahkemesi'nde yargılanıyor ve beraat ediyor.")
L("Bu davalar sırasında dünyanın dört bir yanından yazarlar ve okurlar ona destek veriyor.")
L("Ama 1996'da başka bir yazısı nedeniyle yirmi ay hapis cezasına çarptırılıyor. Ceza erteleniyor.")
MUSIC("triumph")
V("paulskirche", "up")
CAP("Frankfurt · 1997")
SFX("applause", gain=0.5)
L("Bir yıl sonra Almanya'da, dünyanın en saygın ödüllerinden biri olan Alman Kitapçılar Birliği Barış Ödülü'nü alıyor. Onu törende ünlü yazar Günter Grass takdim ediyor.")

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Son Destan", "2001 – 2015")
MUSIC("grief")
V("ceyhan1984", "right")
L("2001'de, yaklaşık elli yıl hayatını paylaştığı Thilda'yı kaybediyor. Bu ölüm onu derinden sarsıyor.")
L("2002'de Ayşe Semiha Baban ile evleniyor ve yazmayı hiç bırakmıyor. Ömrünün son yıllarında, Bir Ada Hikâyesi adlı dört ciltlik büyük romanını tamamlıyor.")
L("2015'in başında ağır bir akciğer enfeksiyonu nedeniyle hastaneye kaldırılıyor.")
MUSIC("death")
V("tesvikiye", "in", focus=(0.5, 0.45))
CAP("İstanbul · 28 Şubat 2015")
SFX("bell", gain=0.6)
L("28 Şubat 2015'te, doksan bir yaşında İstanbul'da hayata gözlerini yumuyor.")
V("zincirlikuyu", "right")
L("Cenazesine binlerce kişi katılıyor. Okurları Türkiye'nin dört bir yanından onu uğurlamaya geliyor.")
V("grave", "up")
L("Zincirlikuyu Mezarlığı'nda toprağa veriliyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("cotton1972", "in", focus=(0.5, 0.5), zoom=1.3)
L("Kekemeliği yalnızca türkü söylerken kaybolan o çocuk, sonunda bütün bir halkın sesi oldu.")
V("taurus_karaisali", "right")
L("Çukurova'nın ırgatlarını, Toros'un eşkıyalarını, göçebelerini ve balıkçılarını dünya edebiyatına taşıdı.")
L("İnce Memed ve Çukurova romanları bugün hâlâ dünyanın dört bir yanında okunuyor.")
V("wax", "in", focus=(0.42, 0.25), zoom=1.35)
L("Onun destanı ise her yeni okurla birlikte yeniden anlatılmaya devam ediyor.", pause=1.6)
END()
L("Siz Yaşar Kemal'in hangi kitabını okudunuz? Bize yazmayı unutmayın. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "YAŞAR KEMAL", "subtitle": "Çukurova'nın Destancısı", "years": "1923 – 2015", "image": "cotton1972"}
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

MAP = {
    "title": "Bir ömrün yolculuğu",
    "footer": "Van'dan Çukurova'ya, Çukurova'dan İstanbul'a",
    "route": [("Van", 43.38, 38.50), ("Hemite", 36.17, 37.18, "above"), ("Adana", 35.32, 37.00, "below"),
              ("İstanbul", 28.98, 41.01)],
    "refs": [("Ankara", 32.86, 39.93)],
    "texts": [("Toroslar", 33.3, 37.35)],
    "proj": {"lon0": 26.5, "lat0": 42.0, "x0": 260, "y0": 250, "scale": 105.0, "kx": 0.777},
    "grid": {"lon": (28, 44, 4), "lat": (37, 41, 2)},
    "curve": -0.12,
}

THUMB = {"image": "wax", "crop": (0.0, 0.03, 0.6), "line1": "YAŞAR KEMAL",
         "line2": ["KEKEME ÇOCUK", "DÜNYAYA SESLENDİ"], "tagline": "İnce Memed'in yazarının hayatı"}

YOUTUBE = {
    "title": "Yaşar Kemal: Kekeme Bir Köy Çocuğundan Dünya Edebiyatına | İnce Memed'in Yazarının Hayatı (Belgesel)",
    "intro": [
        "Dört buçuk yaşında babasının camide öldürülüşünü gördü, yıllarca kekeledi; yalnızca türkü söylerken "
        "kekemeliği kayboluyordu. O çocuk büyüyünce Çukurova'nın sesi oldu: Yaşar Kemal.",
        "Pamuk tarlalarında ırgat kâtipliğinden arzuhalciliğe, Cumhuriyet gazetesinin röportajlarından kırktan fazla "
        "dile çevrilen İnce Memed'e, mahkeme salonlarından Frankfurt'taki Barış Ödülü'ne... Yaşar Kemal'in destansı hayatı.",
        "Not: Yaşar Kemal'in özgür lisanslı bir fotoğrafı bulunmadığından, yüzü Yılmaz Büyükerşen Balmumu Heykeller "
        "Müzesi'ndeki heykeliyle gösterilmiştir (fotoğrafta arka plandaki kitap kapakları kaldırılmıştır).",
    ],
    "opening": "Giriş: Camideki cinayet",
    "closing": "Kapanış: Yaşar Kemal'in mirası",
    "closing_cue": "finale",
    "question": "Siz Yaşar Kemal'in hangi kitabını okudunuz? Yorumlarda yazın.",
    "hashtags": "#YaşarKemal #Belgesel #İnceMemed #Çukurova #TürkEdebiyatı #Edebiyat #Biyografi",
    "tags": ["Yaşar Kemal", "Yaşar Kemal hayatı", "Yaşar Kemal belgesel", "İnce Memed", "Çukurova", "Kemal Sadık Gökçeli",
             "Ağrı Dağı Efsanesi", "Binboğalar Efsanesi", "Orta Direk", "Türk edebiyatı", "edebiyat belgeseli",
             "biyografi", "yazarım kimdir"],
    "file": "yasarkemal",
}

SHORTS = [
    {"id": "camideki_cinayet", "lines": (0, 5), "hook": "Babasının öldürülüşünü *4 yaşında* gördü",
     "title": "Yaşar Kemal 4 yaşında babasının öldürülüşünü gördü… 😢",
     "desc": "Kekemeliği yalnızca türkü söylerken kayboluyordu.",
     "tags": ["#YaşarKemal", "#İnceMemed", "#edebiyat", "#tarih"]},
    {"id": "okul_yolu", "lines": (16, 17), "hook": "Okumak için her gün *kilometrelerce* yürüdü",
     "title": "Okumak için her gün kilometrelerce yürüyen çocuk: Yaşar Kemal 📚",
     "desc": "Köyde okul yoktu; komşu köyün okuluna yürüyerek gitti.",
     "tags": ["#YaşarKemal", "#edebiyat", "#eğitim"]},
    {"id": "irgat", "lines": (19, 21), "hook": "Pamuk tarlasındaki ırgatlar *romanlarının kahramanı* oldu",
     "title": "Pamuk tarlasında çalışan çocuk dünya yazarı oldu 🌾 | Yaşar Kemal",
     "desc": "Çukurova'nın en ağır işlerinden dünya edebiyatına.",
     "tags": ["#YaşarKemal", "#Çukurova", "#edebiyat"]},
    {"id": "ince_memed", "lines": (35, 38), "hook": "İnce Memed *böyle* doğdu",
     "title": "İnce Memed nasıl doğdu? 🏔️ | Yaşar Kemal",
     "desc": "Toros dağlarının ince, zayıf çocuğu Memed'in dünyaya yayılan hikâyesi.",
     "tags": ["#YaşarKemal", "#İnceMemed", "#edebiyat"]},
]
