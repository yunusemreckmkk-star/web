# -*- coding: utf-8 -*-
"""Dostoyevski belgeseli — senaryo ve kurgu planı.

Her satır bir "vuruş"tur (beat). Yardımcı fonksiyonlar:
  CH(no, başlık, yıllar)      bölüm kartı
  V(görsel, hareket, ...)     sonraki satırdan itibaren gösterilecek görsel
  L(metin, pause=...)         anlatıcı cümlesi (Ahmet)
  Q(metin, kaynak, voice=...) ekranda büyük alıntı + seslendirme
  CAP(metin)                  sol altta yer/tarih yazısı
  MUSIC(isim) / SFX(isim) / FX(isim, açık/kapalı) / SIL(saniye)
Hareketler: in, out, left, right, up, down  (focus=(x,y) yakınlaşma noktası)
"""

BEATS = []


def _add(kind, **kw):
    kw["kind"] = kind
    BEATS.append(kw)


def CH(no, title, years):
    _add("chapter", no=no, title=title, years=years)


def V(img, move="in", focus=None, mode=None, zoom=None):
    _add("visual", img=img, move=move, focus=focus, mode=mode, zoom=zoom)


def L(text, pause=0.45, voice="narrator"):
    _add("line", text=text, pause=pause, voice=voice)


def Q(text, source="", voice="letter", pause=1.2, show=None):
    _add("quote", text=text, source=source, voice=voice, pause=pause, show=show)


def CAP(text):
    _add("caption", text=text)


def MUSIC(name, gain=1.0):
    _add("music", name=name, gain=gain)


def SFX(name, offset=0.0, gain=1.0):
    _add("sfx", name=name, offset=offset, gain=gain)


def FX(name, on=True):
    _add("fx", name=name, on=on)


def SIL(sec):
    _add("silence", sec=sec)


def TITLE():
    _add("title")


def END():
    _add("end")


# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
FX("snow")
SFX("wind", gain=0.8)
SIL(1.5)
V("spb_palace", "in", focus=(0.5, 0.45))
CAP("St. Petersburg · 22 Aralık 1849")
L("Saint Petersburg. 22 Aralık 1849. Sabahın ilk ışıkları.", pause=0.9)
V("surikov", "right")
L("Karla kaplı bir meydana, at arabalarıyla yirmi kadar mahkûm getiriliyor.")
L("Aylardır hücrelerde tutulmuşlar. Neden buraya getirildiklerini bilmiyorlar.", pause=0.8)
V("surikov_detail", "in", focus=(0.5, 0.4))
L("Meydanın ortasında bir kürsü. Yanında, toprağa çakılmış üç direk.", pause=0.9)
V("repin_refusal", "in", focus=(0.45, 0.4))
L("Bir subay kâğıdı açıyor ve hükmü okuyor: Kurşuna dizilerek ölüm.", pause=1.1)
SFX("heartbeat", gain=0.7)
L("Mahkûmlara beyaz ölüm gömlekleri giydiriliyor. Bir rahip, son kez öpmeleri için haçı uzatıyor.")
V("goya", "in", focus=(0.3, 0.55))
L("İlk üç kişi direklere bağlanıyor. Gözleri bağlanıyor. Askerler tüfeklerini doğrultuyor.", pause=0.9)
V("dost1847", "in", focus=(0.5, 0.35))
L("Sırada bekleyenlerden biri, yirmi sekiz yaşında genç bir yazar.")
L("Karşıdaki kilisenin altın kubbesinde parlayan güneşe bakıyor ve düşünüyor:")
L("Birkaç dakika sonra, ben de o ışığın bir parçası olacağım.", pause=1.0)
V("surikov", "in", focus=(0.75, 0.35))
SFX("drumroll")
L("Davullar çalmaya başlıyor.", pause=3.6)
SFX("gallop")
L("Ve tam o anda... meydana dörtnala bir atlı giriyor.", pause=1.8)
MUSIC("reveal")
FX("snow", on=False)
V("perov", "in", focus=(0.5, 0.33))
L("Bu genç adamın adı, Fyodor Mihayloviç Dostoyevski.", pause=0.8)
L("O gün ölmedi. Ama o sabah yaşadıkları, onu sonsuza dek değiştirdi.")
L("Ve dünya, insan ruhunun en karanlık dehlizlerine inmeye cesaret eden bir yazar kazandı.", pause=0.8)
L("Bu, onun hikâyesi.", pause=1.0)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Yoksullar Hastanesi", "1821 – 1839")
MUSIC("childhood")
V("birthplace", "in")
CAP("Moskova · 1821")
L("Hikâyemiz Moskova'da, yoksullar için kurulmuş bir hastanede başlıyor.")
L("11 Kasım 1821'de, Mariinski Yoksullar Hastanesi'nin bahçesindeki küçük bir lojmanda, Fyodor dünyaya geliyor.", pause=0.8)
V("father", "in", focus=(0.5, 0.3))
L("Babası Mihail Andreyeviç, bu hastanenin doktoru. Sert, kuşkucu, öfkesi çabuk parlayan bir adam.", pause=0.7)
V("mother", "in", focus=(0.5, 0.3))
L("Annesi Mariya Fyodorovna ise tam tersi: şefkatli, dindar, şarkı söylemeyi ve kitap okumayı seven bir kadın.", pause=0.8)
V("monastery", "in")
L("Küçük Fyodor okumayı, annesinin dizinin dibinde, İncil hikâyelerinden öğreniyor.", pause=0.7)
V("jacobi", "left")
L("Bir de hastanenin bahçesi var. Yoksullar, sakatlar, ölümcül hastalar...")
L("Babası çocukların onlarla konuşmasını yasaklıyor. Ama Fyodor gizlice yanlarına gidiyor ve onları dinliyor.")
L("İnsanın acısıyla ilk tanışması, işte bu bahçede oluyor.", pause=0.9)
V("pushkin", "in", focus=(0.5, 0.35))
L("Evde Puşkin okunuyor, Karamzin okunuyor, Walter Scott okunuyor. Fyodor, kitapların dünyasında kayboluyor.", pause=1.0)
V("grief", "in", focus=(0.5, 0.3))
SFX("bell", gain=0.6)
L("Sonra, 1837'de, ilk büyük darbe geliyor.")
L("Annesi, veremden hayatını kaybediyor. Fyodor henüz on beş yaşında.", pause=1.1)
V("spb_neva", "right")
CAP("St. Petersburg · 1838")
L("Babası onu ve ağabeyi Mihail'i, Saint Petersburg'daki Askerî Mühendislik Okulu'na gönderiyor.")
V("handwriting1838", "down")
L("Fyodor matematikten de, kışla disiplininden de nefret ediyor. Geceleri gizlice Balzac, Hugo, Schiller okuyor.", pause=0.9)
MUSIC("dark")
V("vladimirka", "in")
L("Ve 1839'da korkunç bir haber geliyor. Babası, köydeki çiftliğinde ölü bulunmuş.", pause=0.7)
L("Resmî kayıtlara göre ölüm sebebi felç. Ama köyde fısıldanan başka bir hikâye var:")
V("father", "in", focus=(0.5, 0.25), zoom=1.25)
L("Zalim efendilerinden bıkan köylüler, onu öldürmüş.", pause=1.0)
V("karamazov_spine", "in")
L("Gerçek hiçbir zaman tam olarak bilinmeyecek. Ama yıllar sonra Dostoyevski, son ve en büyük romanını, bir babanın öldürülmesi üzerine kuracak:")
L("Karamazov Kardeşler.", pause=1.4)

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Yeni Bir Gogol", "1843 – 1846")
MUSIC("rise")
V("sennaya", "right")
CAP("St. Petersburg · 1844")
L("1843'te okulu bitiren Fyodor, mühendis olarak çalışmaya başlıyor. Ama bir yıl bile dayanamıyor ve istifa ediyor.")
L("Kararını vermiştir: Yazar olacak.", pause=0.9)
V("manuscript3", "down")
L("Parası yok, borcu çok. Küçük bir odaya kapanıp gece gündüz yazıyor.")
L("Ortaya çıkan eser, Petersburg'un yoksul bir memuruyla genç bir kız arasındaki mektuplardan oluşan bir roman: İnsancıklar.", pause=1.0)
V("grigorovich", "in", focus=(0.5, 0.3))
CAP("Mayıs 1845")
L("Mayıs 1845'te, arkadaşı Grigoroviç, el yazmasını şair Nekrasov'a götürüyor.")
V("nekrasov_panaev", "in", focus=(0.5, 0.35))
L("İkisi okumaya başlıyorlar... ve bırakamıyorlar. Sabaha kadar, sırayla, yüksek sesle okuyorlar.")
L("Son sayfaya geldiklerinde ikisi de ağlıyor.", pause=0.9)
SFX("knock")
L("Sabahın dördünde Dostoyevski'nin kapısına koşuyor, onu uyandırıyor ve boynuna sarılıyorlar.", pause=1.0)
V("belinsky", "in", focus=(0.5, 0.35))
L("Ertesi gün el yazması, Rusya'nın en korkulan eleştirmeni Visarion Belinski'nin masasında.")
L("Nekrasov odaya girerken heyecanla bağırıyor: Yeni bir Gogol doğdu!", pause=0.8)
V("gogol", "in", focus=(0.5, 0.3))
L("Belinski genç yazarı çağırıyor ve gözlerinin içine bakarak soruyor:")
Q("Siz ne yazdığınızın farkında mısınız?", "V. Belinski, 1845", voice="narrator_slow", pause=1.0)
V("dost1847", "in", focus=(0.5, 0.35))
L("Yirmi dört yaşındaki Dostoyevski, bir gecede Rusya'nın en çok konuşulan yazarı oluyor.", pause=1.0)
MUSIC("dark")
V("writers1856", "in")
L("Ama şöhret, geldiği gibi çabuk gidiyor. İkinci romanı Öteki, eleştirmenler tarafından yerden yere vuruluyor.")
L("Edebiyat salonlarında onunla alay edilmeye başlanıyor. Kırılgan ve gururlu genç yazar, kendini giderek daha yalnız hissediyor.", pause=0.8)
V("spb_neva", "left")
L("Ve bu yalnızlık, onu çok tehlikeli bir kapıya götürecek.", pause=1.4)

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Ölüm Meydanı", "1847 – 1849")
MUSIC("arrest")
V("petrashevsky", "in", focus=(0.5, 0.35))
L("1847'de Dostoyevski, Mihail Petraşevski adlı bir memurun evinde, her cuma toplanan bir gruba katılmaya başlıyor.")
V("censorship", "down")
L("Gençler burada yasaklı kitaplar okuyor; sosyalizmi, köleliğin kaldırılmasını ve sansürü tartışıyor.", pause=0.8)
V("nicholas", "in", focus=(0.5, 0.3))
L("Ama Çar Birinci Nikolay'ın Rusya'sında, düşünmek bile tehlikelidir.")
L("Ve gruba, gizli polisin bir ajanı sızmıştır.", pause=1.1)
V("spb_neva", "in", focus=(0.75, 0.5))
CAP("23 Nisan 1849 · Sabaha karşı")
SFX("knock", gain=1.2)
L("23 Nisan 1849, sabaha karşı. Kapısı çalınıyor.", pause=0.7)
L("Dostoyevski tutuklanıyor ve Petro Pavlovsk Kalesi'nin zindanlarına atılıyor.", pause=0.8)
V("repin_refusal", "in", focus=(0.6, 0.5))
L("Suçu ne mi? Belinski'nin Gogol'e yazdığı yasaklı bir mektubu, bir toplantıda yüksek sesle okumak.", pause=0.9)
L("Sekiz ay boyunca, rutubetli bir hücrede, sorgulanarak bekliyor. Ve sonunda hüküm açıklanıyor:")
L("Ölüm cezası.", pause=1.6)
MUSIC("tension")
FX("snow")
SFX("wind", gain=0.7)
V("surikov", "left")
CAP("Semyonovski Meydanı · 22 Aralık 1849")
L("Şimdi o karlı sabaha geri dönelim. Semyonovski Meydanı'na.", pause=0.9)
V("goya", "in", focus=(0.65, 0.5))
L("İlk üç mahkûm direklere bağlanmış. Dostoyevski ikinci grupta. Sıranın ona gelmesine sadece dakikalar var.")
V("dost1847", "in", focus=(0.5, 0.35), zoom=1.3)
L("Yanındaki arkadaşına dönüp fısıldıyor: Birazdan İsa ile birlikte olacağız.", pause=0.8)
L("Arkadaşı soğuk bir sesle cevap veriyor: Bir avuç toz olacağız.", pause=1.2)
SFX("drumroll")
V("surikov_detail", "in", focus=(0.5, 0.45))
L("Davullar çalıyor...", pause=2.8)
SFX("gallop")
L("Ve bir yaver, elinde Çar'ın fermanıyla meydana dalıyor: İdam cezası affedilmiştir!", pause=1.4)
MUSIC("dark")
FX("snow", on=False)
V("nicholas", "in", focus=(0.5, 0.25), zoom=1.3)
L("Aslında bütün bu tören, Çar'ın önceden planladığı acımasız bir oyundu.")
L("Mahkûmlara bir ders vermek için sahnelenmiş, sahte bir idam.", pause=0.9)
V("kramskoi_christ", "in", focus=(0.5, 0.4))
L("Direğe bağlanan genç adamlardan biri, Nikolay Grigoryev, o gün aklını yitirdi ve bir daha asla iyileşmedi.", pause=1.0)
V("brother", "in", focus=(0.5, 0.3))
L("Dostoyevski ise o akşam hücresine döndüğünde, ağabeyi Mihail'e bir mektup yazıyor:", pause=0.6)
MUSIC("hope")
Q("Hayat bir armağandır, hayat mutluluktur... Her dakika, bir ömürlük mutluluk olabilirdi.",
  "F. M. Dostoyevski · ağabeyine mektup, 22 Aralık 1849", pause=1.6)
V("vladimirka", "right")
L("Ölüm cezası kaldırılmıştı. Ama yerine verilen ceza da az değildi:")
L("Sibirya'da dört yıl kürek mahkûmiyeti. Ardından, süresiz askerlik.", pause=1.4)

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "Ölüler Evi", "1850 – 1859")
MUSIC("siberia")
FX("snow")
SFX("wind", gain=0.9)
V("jacobi", "right")
CAP("24 Aralık 1849 · Noel arifesi")
SFX("chains", gain=0.9)
L("24 Aralık 1849. Noel arifesi. Gece yarısı.")
L("Ayaklarına zincirler vuruluyor ve açık bir kızakla Sibirya'ya doğru yola çıkarılıyor.", pause=0.8)
_add("map")
L("Binlerce kilometre... Eksi kırk dereceyi bulan soğuklarda, haftalarca süren bir yolculuk.", pause=1.0)
V("tobolsk", "in")
CAP("Tobolsk · Ocak 1850")
L("Tobolsk'ta, yıllar önce sürgüne gönderilmiş Dekabrist isyancıların eşleri, mahkûmları gizlice ziyaret ediyor.")
L("Dostoyevski'nin eline küçük bir kitap tutuşturuyorlar: Bir İncil. Cezaevinde izin verilen tek kitap.", pause=0.8)
V("monastery", "in")
L("Dostoyevski bu kitabı, ömrünün sonuna kadar yanından ayırmayacak.", pause=1.0)
V("kara_convict", "in", focus=(0.5, 0.35))
CAP("Omsk Cezaevi · 1850 – 1854")
SFX("chains", gain=0.7)
L("Omsk Cezaevi. Dört yıl.")
L("Ayaklarında zincirlerle uyuyor, zincirlerle yıkanıyor, zincirlerle çalışıyor.")
V("dost_prison", "in")
L("Tahta ranzalarda, bitlerin ve pirelerin arasında, yüzlerce mahkûmla aynı koğuşta.")
L("Dört yıl boyunca, bir an bile yalnız kalamıyor.", pause=1.0)
V("yaroshenko", "in", focus=(0.5, 0.4))
L("Etrafı katiller, hırsızlar, soyguncularla çevrili. İlk başta onlardan korkuyor. Onlar da ondan nefret ediyor; çünkü o bir soylu.", pause=0.9)
MUSIC("hope")
V("repin_unexpected", "in", focus=(0.5, 0.4))
L("Ama zamanla, bu insanların içinde başka bir şey görmeye başlıyor.")
L("Bir katilin gözlerindeki çocukça şefkati. Bir hırsızın içindeki vicdanı.")
L("İnsanın, en karanlık anında bile, tamamen kötü olmadığını.", pause=1.0)
V("kramskoi_christ", "in", focus=(0.5, 0.35))
L("Bu yıllarda epilepsi nöbetleri de ağırlaşıyor. Hayatının geri kalanında bu hastalık, bir gölge gibi peşini bırakmayacak.", pause=0.9)
V("dost1861", "in", focus=(0.5, 0.3))
L("Sibirya, Dostoyevski'yi kırmadı. Onu yeniden yarattı.")
L("Genç devrimci gitmiş; yerine, insan ruhunun derinliklerine bakmaya cesaret eden bir adam gelmişti.", pause=1.0)
FX("snow", on=False)
V("isaeva", "in", focus=(0.5, 0.35))
CAP("Semipalatinsk · 1854")
L("1854'te cezaevinden çıkıyor ve Semipalatinsk'te sıradan bir er olarak askerliğe başlıyor.")
L("Orada Mariya İsayeva adında, hasta ve mutsuz evli bir kadına âşık oluyor. Kadının kocası ölünce, 1857'de evleniyorlar.", pause=0.9)
V("spb_palace", "out")
CAP("St. Petersburg · Aralık 1859")
L("Ve nihayet, 1859'un aralık ayında, tam on yıl sonra, Saint Petersburg'a geri dönüyor.", pause=1.4)

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Rulet Masası", "1860 – 1865")
MUSIC("rise")
V("dost1863", "in", focus=(0.5, 0.3))
L("Dostoyevski hemen işe koyuluyor. Ağabeyi Mihail'le birlikte bir dergi çıkarıyor.")
V("exile_book", "in")
L("Sibirya'yı anlattığı Ölüler Evinden Anılar, büyük ilgi görüyor.")
V("tolstoy", "in", focus=(0.5, 0.3))
L("Tolstoy bile yıllar sonra bu kitap için: Puşkin dahil, yeni edebiyatımızda bundan daha iyisini bilmiyorum, diyecek.", pause=1.0)
V("dresden", "right")
L("1862'de ilk kez Avrupa'ya gidiyor. Ve orada, iki yeni tutkuyla tanışıyor.", pause=0.9)
MUSIC("gamble")
V("suslova", "in", focus=(0.5, 0.3))
L("Birincisi, Apollinarya Suslova. Genç, gururlu ve asi bir kadın.")
L("Fırtınalı ve acı veren bir aşk yaşıyorlar. Suslova, sonradan romanlarındaki gururlu ve zalim kadın karakterlerin ilham kaynağı olacak.", pause=0.9)
SFX("roulette")
V("ninth_wave", "in", focus=(0.45, 0.5))
L("İkincisi ise çok daha tehlikeli:")
L("Rulet.", pause=1.4)
V("dresden", "in", focus=(0.6, 0.55))
L("Wiesbaden, Baden-Baden, Homburg... Alman kumarhanelerinde Dostoyevski, bir sistem bulduğuna inanıyor.")
L("Soğukkanlı kalırsa mutlaka kazanacaktır. Ama hiçbir zaman soğukkanlı kalamıyor.")
V("manuscript5", "down")
L("Kazanıyor, kaybediyor. Saatini rehine bırakıyor, paltosunu satıyor, arkadaşlarına yalvaran mektuplar yazıyor.", pause=1.0)
MUSIC("grief")
V("isaeva", "in", focus=(0.5, 0.3), zoom=1.3)
CAP("1864")
L("Sonra 1864 geliyor. Hayatının en karanlık yılı.", pause=0.8)
SFX("bell", gain=0.5)
L("Nisan ayında karısı Mariya veremden ölüyor.")
V("brother", "in", focus=(0.5, 0.3), zoom=1.3)
L("Üç ay sonra, en yakın dostu, sırdaşı, ağabeyi Mihail de hayatını kaybediyor.", pause=0.9)
V("censorship", "in")
L("Dostoyevski, ağabeyinin borçlarını ve ailesinin bakımını üstleniyor. Dergi batıyor. Borçlar boğazına kadar çıkıyor.", pause=0.9)
MUSIC("dark")
V("manuscript12", "in")
L("Bu karanlığın içinden tuhaf ve sarsıcı bir kitap doğuyor: Yeraltından Notlar.")
L("Toplumdan kaçmış, hasta, öfkeli bir adamın iç sesi.", pause=0.6)
Q("İki kere iki dört eder... Bu artık hayat değil baylar, ölümün başlangıcıdır.",
  "Yeraltından Notlar · 1864", pause=1.2)
V("nietzsche", "in", focus=(0.5, 0.3))
L("Birçok düşünüre göre varoluşçuluk, işte bu küçük kitapla başlar.", pause=1.0)
MUSIC("deadline")
V("manuscript1", "in")
CAP("1865")
L("1865'te, alacaklılardan kurtulmak için korkunç bir anlaşma imzalıyor.")
L("Stellovski adlı açgözlü bir yayıncı ona peşin para veriyor. Şartı şu:")
L("1 Kasım 1866'ya kadar yeni bir roman teslim edilecek.")
SFX("clock", gain=0.8)
L("Edilmezse, Dostoyevski'nin yazdığı ve yazacağı bütün eserlerin hakları, dokuz yıl boyunca karşılıksız olarak yayıncıya geçecek.", pause=1.4)

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Yirmi Altı Gün", "1866 – 1867")
MUSIC("deadline")
V("sennaya", "in", focus=(0.5, 0.5))
CAP("St. Petersburg · 1866")
L("1866 yılı. Dostoyevski aynı anda iki savaş veriyor.", pause=0.6)
V("crime_cover", "in")
L("Bir yanda, bir dergide bölüm bölüm yayımlanan yeni romanı:")
L("Yoksul bir öğrencinin, insanları sıradan ve olağanüstü diye ikiye ayırarak, yaşlı bir tefeci kadını baltayla öldürmesi...")
V("manuscript5", "in", focus=(0.5, 0.4))
L("Ve ardından vicdanının, onu yavaş yavaş nasıl parçaladığı.")
L("Suç ve Ceza.", pause=1.0)
V("sennaya", "left")
L("Roman Rusya'yı sarsıyor. Herkes Raskolnikov'u konuşuyor.", pause=0.8)
SFX("clock", gain=1.0)
V("manuscript1", "in", focus=(0.5, 0.5), zoom=1.3)
L("Ama öte yandan, Stellovski'nin süresi işliyor. Ekim ayı geldiğinde, teslim edilmesi gereken roman için...")
L("Tek bir satır bile yazılmamış.", pause=1.0)
_add("counter", text="26 GÜN")
L("Kalan süre: yirmi altı gün.", pause=1.2)
MUSIC("love")
V("anna1863", "in", focus=(0.5, 0.35))
CAP("4 Ekim 1866")
L("Arkadaşları ona bir çözüm öneriyor: Bir stenograf tutmak.")
SFX("knock", gain=0.8)
L("4 Ekim 1866'da kapısı çalınıyor. İçeri yirmi yaşında, çekingen ama son derece zeki bir genç kadın giriyor:")
L("Anna Grigoryevna Snitkina.", pause=1.0)
V("study", "in")
SFX("pen", gain=0.8)
L("Dostoyevski dikte ediyor, Anna yazıyor. Gece evine gidip notları temize çekiyor. Gündüz yeniden.")
L("Ve bu yirmi altı günde, kumar tutkusunu anlatan Kumarbaz romanı tamamlanıyor.", pause=0.9)
V("manuscript3", "in")
L("Ama Stellovski son bir hile yapıyor: Teslim gününde şehri terk ediyor. Romanı teslim alacak kimse yok.")
L("Anna'nın aklına bir fikir geliyor. El yazması, son gece, bir karakol amirine tutanakla teslim ediliyor.")
L("Dostoyevski kurtulmuştur.", pause=1.0)
V("dost1863", "in", focus=(0.5, 0.3))
L("Birkaç gün sonra Dostoyevski, Anna'ya yeni bir roman fikri anlatıyor:")
L("Yaşlı, hasta, borçlu bir ressam, genç bir kıza âşık oluyor. Ve soruyor: Sence bu kız, ona evet diyebilir mi?", pause=0.8)
L("Sonra bir an durup ekliyor: Kendinizi o kızın yerine koyun. O ressamın ben olduğumu düşünün. Ne cevap verirdiniz?", pause=0.9)
V("anna1863", "in", focus=(0.5, 0.35), zoom=1.3)
L("Anna, onun yüzündeki heyecanı görüyor ve şöyle diyor:", pause=0.5)
Q("Size, sizi sevdiğimi ve ömrümün sonuna kadar seveceğimi söylerdim.", "Anna Grigoryevna", voice="anna", pause=1.4)
V("anna1871", "in", focus=(0.5, 0.3))
CAP("15 Şubat 1867")
L("15 Şubat 1867'de evleniyorlar. Dostoyevski kırk beş, Anna yirmi yaşında.")
L("Ve bu evlilik, Dostoyevski'nin hayatını kurtaracak.", pause=1.4)

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Gurbet", "1867 – 1871")
MUSIC("exile")
V("dresden", "right")
CAP("Dresden · 1867")
L("Alacaklılardan kaçmak için Avrupa'ya gidiyorlar. İki ay için gittiklerini sanıyorlar. Dört yıl boyunca geri dönemeyecekler.", pause=0.9)
MUSIC("gamble")
SFX("roulette", gain=0.8)
V("ninth_wave", "right")
CAP("Baden-Baden")
L("Baden-Baden'de kumar tutkusu yeniden alevleniyor. Kaybettikçe oynuyor, oynadıkça kaybediyor.")
V("anna1871", "in", focus=(0.5, 0.3), zoom=1.25)
L("Anna, nişan yüzüğünü, küpelerini, hatta kendi elbiselerini rehine veriyor. Ama ona bir kez bile sitem etmiyor.", pause=1.0)
MUSIC("dark")
V("holbein_full", "pan", mode="pan")
CAP("Basel · Ağustos 1867")
L("Basel'de bir müzeye giriyorlar. Dostoyevski, Hans Holbein'ın bir tablosunun önünde donup kalıyor:")
L("Mezardaki İsa'nın cesedi. Hiçbir ilahî ışık yok. Sadece, çürümeye başlamış bir insan bedeni.", pause=1.0)
V("holbein_head", "in", focus=(0.45, 0.45))
L("Anna, onu dakikalar sonra hâlâ tablonun önünde buluyor. Yüzü, nöbet geçirecekmiş gibi bembeyaz.")
L("Dostoyevski yıllar sonra bir karakterine şöyle söyletecek: Bu tabloya bakan bir insan, inancını kaybedebilir.", pause=1.2)
MUSIC("grief")
V("grief", "in", focus=(0.5, 0.3))
CAP("Cenevre · 1868")
L("Cenevre'de ilk çocukları Sonya dünyaya geliyor. Dostoyevski mutluluktan uçuyor.")
SFX("bell", gain=0.5)
L("Ama küçük kız, sadece üç ay yaşıyor. Dostoyevski'nin acısı tarifsiz.", pause=1.2)
MUSIC("hope")
V("dost1872", "in", focus=(0.5, 0.3))
L("Bu acının içinde, en kişisel romanını yazıyor: Budala.")
L("Saf, iyi kalpli ve tıpkı kendisi gibi epilepsi hastası olan Prens Mışkin'in, çıkarcı bir dünyada var olma savaşı.")
L("Ve romanda, unutulmaz bir cümle:", pause=0.4)
Q("Dünyayı güzellik kurtaracak.", "Budala · 1869", pause=1.6)
V("surikov", "in", focus=(0.5, 0.4))
L("Prens Mışkin romanda, idama götürülen bir adamın son dakikalarını anlatır. O dakikaları Dostoyevski, bizzat yaşamıştı.", pause=1.1)
MUSIC("dark")
V("nechayev", "in", focus=(0.5, 0.3))
L("Dresden'de ikinci kızları Lübov doğuyor. Sonra, Rusya'da işlenen siyasi bir cinayetten etkilenerek, devrimci fanatizmin karanlığını anlatan Ecinniler'i yazmaya başlıyor.", pause=0.9)
V("manuscript12", "in")
CAP("Wiesbaden · Nisan 1871")
L("1871 baharında Wiesbaden'de, rulet masasında son kez her şeyini kaybettikten sonra, Anna'ya bir mektup yazıyor:")
Q("Bu tutku artık bitti. Bir daha asla oynamayacağım.", "Anna'ya mektup · 1871", pause=1.0)
V("dost1872", "in", focus=(0.5, 0.3), zoom=1.25)
L("Ve gerçekten de, bir daha asla oynamıyor.", pause=1.4)

# ---------------------------------------------------------------- BÖLÜM VIII
CH("VIII", "Karamazovlar", "1871 – 1880")
MUSIC("love")
V("spb_palace", "in")
CAP("St. Petersburg · Temmuz 1871")
L("Temmuz 1871'de Petersburg'a dönüyorlar. Birkaç gün sonra oğulları Fyodor dünyaya geliyor.", pause=0.8)
V("anna1878", "in", focus=(0.5, 0.3))
L("Anna ailenin bütün mali işlerini üstleniyor. Alacaklılarla tek tek pazarlık ediyor ve cesur bir karar alıyor:")
L("Kocasının kitaplarını kendileri yayımlayacaklar.")
L("Anna, Rusya'nın ilk kadın yayıncılarından biri oluyor. Ve yıllar içinde borçların tamamı ödeniyor.", pause=0.9)
V("dost1878", "in", focus=(0.5, 0.3))
L("Dostoyevski, hayatında ilk kez huzuru tadıyor. Yazarın Günlüğü adlı yayınıyla bütün Rusya'ya sesleniyor.")
L("Artık bir romancıdan öte, bir ulusun vicdanı.", pause=1.0)
MUSIC("grief")
V("alyosha", "in", focus=(0.5, 0.35))
CAP("Mayıs 1878")
L("Ama kader, son bir darbe daha vuracak.")
L("Mayıs 1878'de, henüz üç yaşına bile basmamış oğulları Alyoşa, bir epilepsi nöbeti sonucu hayatını kaybediyor.")
L("Babasından geçen hastalık yüzünden.", pause=1.2)
V("monastery", "in")
L("Dostoyevski yıkılıyor, kendini suçluyor. Teselli bulmak için genç filozof Vladimir Solovyov'la birlikte Optina Manastırı'na gidiyor.")
V("ambrose", "in", focus=(0.5, 0.4))
L("Orada, bilgeliğiyle tanınan yaşlı bir keşişle, Peder Ambrosiy'le görüşüyor.", pause=1.0)
MUSIC("karamazov")
V("karamazov_page", "in")
L("Ve bu acıdan, dünya edebiyatının belki de en büyük romanı doğuyor:")
L("Karamazov Kardeşler.", pause=1.0)
V("dost1879", "in", focus=(0.5, 0.3))
L("Bir babanın öldürülmesi. Ve üç kardeş: Tutkulu Dimitri. Aklın ve şüphenin sesi İvan.")
L("Ve adını kaybettiği oğlundan alan, saf ve iyi kalpli Alyoşa.", pause=0.8)
V("kramskoi_christ", "in", focus=(0.5, 0.35))
L("Roman, insanlığın en eski sorularını soruyor: Tanrı var mı? Masum çocuklar neden acı çekiyor?")
L("Ve eğer Tanrı yoksa... her şey mubah mıdır?", pause=1.0)
V("karamazov_spine", "in")
L("Romanın içindeki Büyük Engizisyoncu bölümü, bugün hâlâ dünyanın dört bir yanında felsefe derslerinde okutuluyor.", pause=1.0)
MUSIC("triumph")
V("pushkin_monument", "in")
CAP("Moskova · 8 Haziran 1880")
L("Haziran 1880. Moskova'da Puşkin anıtının açılışı.")
V("manuscript_pushkin", "down")
L("Dostoyevski kürsüye çıkıyor ve Rus ruhunun evrenselliğini anlatan bir konuşma yapıyor.")
SFX("applause")
V("pushkin_monument", "in", focus=(0.5, 0.4), zoom=1.3)
L("Konuşma bittiğinde salon yıkılıyor. İnsanlar ağlıyor, birbirine sarılıyor. Bir genç sahneye koşuyor ve onun önünde bayılıyor.", pause=1.0)
V("dost1880", "in", focus=(0.5, 0.3))
L("Sürgündeki mahkûmdan, bir ulusun peygamberine. Dostoyevski artık zirvededir.", pause=1.5)

# ---------------------------------------------------------------- BÖLÜM IX
CH("IX", "Buğday Tanesi", "1881")
MUSIC("death")
V("study", "in", focus=(0.5, 0.5))
CAP("St. Petersburg · Ocak 1881")
L("Ama zirvede çok uzun kalamayacak. Karamazov Kardeşler'i bitirdikten sadece birkaç ay sonra, Ocak 1881'de, ciğerlerinden kanama başlıyor.", pause=0.9)
V("anna1878", "in", focus=(0.5, 0.3), zoom=1.3)
L("28 Ocak sabahı Anna'yı yanına çağırıyor ve sakince söylüyor: Bugün öleceğimi biliyorum.", pause=1.0)
V("monastery", "in", focus=(0.5, 0.5))
L("Sonra, otuz yıl önce Tobolsk'ta kendisine verilen o İncil'i istiyor.")
L("Her önemli kararında yaptığı gibi, kitabı rastgele açmasını istiyor. Anna sayfayı açıyor ve okuyor:")
Q("Engel olma...", "Matta 3:15", voice="anna", pause=1.2)
V("dost1880", "in", focus=(0.5, 0.3), zoom=1.3)
L("Dostoyevski, Anna'ya dönüp sessizce söylüyor: Duydun mu? Engel olma diyor. Demek ki öleceğim.", pause=1.4)
V("bier", "in", focus=(0.5, 0.45))
SFX("clock", gain=0.6)
L("Akşam saat sekizi otuz sekiz geçe, Fyodor Mihayloviç Dostoyevski, elli dokuz yaşında, hayata gözlerini yumuyor.", pause=2.0)
SFX("bell", gain=0.8)
V("funeral", "in")
L("Cenazesine on binlerce kişi katılıyor. Öğrenciler, işçiler, din adamları, soylular...")
L("Rusya o güne kadar bir yazar için böyle bir kalabalık görmemişti.", pause=1.0)
V("grave", "up")
L("Petersburg'daki Aleksandr Nevski Manastırı'nda toprağa veriliyor. Mezar taşına, Karamazov Kardeşler'in ilk sayfasına da koyduğu o cümle kazınıyor:", pause=0.6)
Q("Buğday tanesi toprağa düşüp ölmezse, yalnız kalır. Ama ölürse, çok ürün verir.", "Yuhanna 12:24", pause=2.0)

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("perov", "out", focus=(0.5, 0.35))
L("Ve gerçekten de, o buğday tanesi çok ürün verdi.", pause=1.0)
V("nietzsche", "in", focus=(0.5, 0.3))
L("Nietzsche, ondan bir şeyler öğrendiği tek psikoloğun Dostoyevski olduğunu söyledi.")
V("freud", "in", focus=(0.5, 0.3))
L("Freud, Karamazov Kardeşler'i yazılmış en muhteşem roman olarak tanımladı.")
V("einstein", "in", focus=(0.5, 0.3))
L("Einstein ise Dostoyevski'nin ona, hiçbir bilim insanının veremeyeceği kadar çok şey verdiğini söyledi.", pause=0.8)
V("kafka", "in", focus=(0.5, 0.3))
L("Kafka'dan Camus'ye, sayısız yazar onun açtığı yoldan yürüdü.", pause=0.9)
V("camus", "in", focus=(0.5, 0.3))
L("Varoluşçular, onu kendi öncülleri saydı.", pause=0.8)
V("dost1879b", "in", focus=(0.5, 0.3))
L("Çünkü Dostoyevski bize insanı anlattı.")
L("İnsanın içindeki meleği ve şeytanı. Suçu ve vicdanı. Şüpheyi ve inancı.")
L("Acıyı... ve acının içinden doğan umudu.", pause=1.0)
V("dost1847", "in", focus=(0.5, 0.35))
L("On yedi yaşındayken ağabeyine yazdığı bir mektupta şöyle diyordu:", pause=0.5)
Q("İnsan bir sırdır. Onu çözmek gerekir. Bütün ömrünü buna harcasan bile, zaman kaybettim deme. Ben bu sırla uğraşıyorum; çünkü insan olmak istiyorum.",
  "F. M. Dostoyevski · ağabeyine mektup, 1839", pause=2.0)
V("perov", "in", focus=(0.5, 0.3), zoom=1.35)
L("Ölümün eşiğinden dönen o genç adam, bize hayatın neden bir armağan olduğunu, belki de herkesten daha iyi anlattı.", pause=2.0)
END()
L("Dostoyevski'nin hangi kitabı sizi en çok etkiledi? Yorumlarda bizimle paylaşın. İzlediğiniz için teşekkürler.", pause=3.0)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "DOSTOYEVSKİ", "subtitle": "Ölümün Eşiğinden Dönen Adam", "years": "1821 – 1881", "image": "perov"}
END = {"name": "FYODOR MİHAYLOVİÇ DOSTOYEVSKİ", "years": "1821 – 1881"}
COUNTER_SUB = "teslim tarihine kalan süre"
PAUSE_SCALE = 1.0
CHAPTER_SEC = 5.2
CROP = {
    "spb_palace": (0.10, 0.095, 0.10, 0.16),
    "sennaya": (0.03, 0.035, 0.025, 0.06),
    "pushkin_monument": (0.02, 0.02, 0.02, 0.09),
}
MAP = {
    "title": "Sibirya yolu · 1849 – 1850",
    "footer": "yaklaşık 3.000 km  ·  açık kızakla  ·  −40 °C",
    "route": [("St. Petersburg", 30.3, 59.94), ("Yaroslavl", 39.9, 57.63), ("Perm", 56.25, 58.01),
              ("Yekaterinburg", 60.6, 56.84, "below"), ("Tobolsk", 68.25, 58.2), ("Omsk", 73.37, 54.99, "below")],
    "refs": [("Moskova", 37.62, 55.75)],
    "proj": {"lon0": 27.5, "lat0": 61.8, "x0": 190, "y0": 300, "scale": 52.0, "kx": 0.545},
    "grid": {"lon": (30, 75, 5), "lat": (52, 62, 2)},
    "curve": -18,
}
THUMB = {"image": "perov", "crop": (0.10, 0.04, 0.80), "line1": "DOSTOYEVSKİ", "line2": ["ÖLÜMDEN", "DÖNEN DÂHİ"],
         "tagline": "İdam sehpasından edebiyatın zirvesine"}
YOUTUBE = {
    "title": "Dostoyevski'nin Hayatı: Ölümün Eşiğinden Dönen Dâhi | Belgesel",
    "intro": [
        "1849'un dondurucu bir aralık sabahı, 28 yaşındaki bir yazar idam mangasının karşısına dikildi. "
        "Davullar çaldı... ve son anda gelen bir fermanla hayatı bağışlandı. O adam Fyodor Mihayloviç Dostoyevski'ydi.",
        "Sibirya'da geçen kürek yılları, kumar tutkusu, borçlar, kayıplar ve 26 günde yazılan bir roman... "
        "Suç ve Ceza'nın, Budala'nın ve Karamazov Kardeşler'in yazarının inanılmaz hayat hikâyesi.",
    ],
    "opening": "Giriş: Semyonovski Meydanı, 1849",
    "closing": "Kapanış: Dostoyevski'nin mirası",
    "closing_cue": "finale",
    "question": "Hangi Dostoyevski romanı sizi en çok etkiledi? Yorumlarda paylaşın.",
    "hashtags": "#Dostoyevski #Belgesel #SuçVeCeza #KaramazovKardeşler #RusEdebiyatı #Edebiyat #Biyografi",
    "tags": ["Dostoyevski", "Fyodor Dostoyevski", "Dostoyevski hayatı", "Dostoyevski belgesel", "Suç ve Ceza",
             "Karamazov Kardeşler", "Budala", "Yeraltından Notlar", "Rus edebiyatı", "edebiyat belgeseli",
             "biyografi", "Dostoyevski kimdir", "Sibirya", "sahte idam"],
    "file": "dostoyevski",
}

SHORTS = [
    {"id": "evlilik_teklifi", "lines": (132, 138), "hook": "Dostoyevski'nin *dâhice* evlilik teklifi",
     "title": "Dostoyevski'nin dâhice evlilik teklifi 💍",
     "desc": "45 yaşındaki yazar, 20 yaşındaki stenografına bir roman fikri anlattı…",
     "tags": ["#Dostoyevski", "#edebiyat", "#aşk"]},
    {"id": "holbein_tablosu", "lines": (142, 145), "hook": "Dostoyevski'yi *dehşete düşüren* tablo",
     "title": "Dostoyevski'yi dehşete düşüren tablo 🖼️",
     "desc": "Basel'de bir müzede, Budala romanına giren o an.",
     "tags": ["#Dostoyevski", "#Budala", "#sanat"]},
    {"id": "son_gun", "lines": (180, 185), "hook": "Öleceği günü *bir kitaptan* öğrendi",
     "title": "Dostoyevski öleceği günü bir kitaptan öğrendi 📖",
     "desc": "Sibirya'ya giderken eline tutuşturulan kitap, son gününde de yanındaydı.",
     "tags": ["#Dostoyevski", "#edebiyat", "#tarih"]},
]

NARRATOR_VOICE = "tr-TR-AhmetNeural"  # bu video Ahmet ile üretildi
