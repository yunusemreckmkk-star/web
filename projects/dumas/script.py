# -*- coding: utf-8 -*-
"""Alexandre Dumas belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py)."""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ
MUSIC("tension")
SFX("wind", gain=0.6)
FX("snow")
SIL(1.0)
V("clausen1912", "in", focus=(0.5, 0.45))
CAP("Tirol Alpleri · 1797")
L("1797. Tirol Alpleri. Dar bir köprünün başında, atının üstünde tek başına bir adam duruyor.")
L("Karşısında, köprüyü geçmeye çalışan bir Avusturya süvari birliği.")
V("clausen_engr", "in", focus=(0.5, 0.5))
L("Arkasındaki Fransız askerleri geri çekilmiş. Ama o adam, yerinden kıpırdamıyor.")
SFX("gallop", gain=0.8)
L("Kılıcını çekiyor ve köprüyü tek başına tutuyor.", pause=0.3)
SFX("sword", gain=1.0)
L("Düşman askerleri, birer birer geri püskürtülüyor.", pause=0.8)
V("gen_lethiere", "in", focus=(0.5, 0.3))
L("Avusturyalılar ona bir lakap takmıştı: Kara Şeytan.")
L("Bu adam, Avrupa'da general rütbesine yükselen ilk siyahi askerlerden biriydi. Annesi, Karayipler'de bir köleydi.")
V("gen_pichat", "in", focus=(0.5, 0.4))
L("Birkaç yıl sonra, düşman bir krallığın zindanına atılacak ve sağlığını orada kaybedecekti.")
FX("snow", on=False)
MUSIC("reveal")
V("nadar", "in", focus=(0.5, 0.3))
L("Oğlu ise bir gün babasının bu hikâyesini, dünyanın en ünlü intikam romanına dönüştürecekti.")
L("O oğul, Üç Silahşörler'in ve Monte Kristo Kontu'nun yazarıydı: Alexandre Dumas.")
L("Bu, hayatı kendi romanlarından bile daha maceralı olan bir adamın hikâyesi.", pause=0.8)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Kara Kont", "1762 – 1806")
MUSIC("exile")
V("plantation", "right")
CAP("Saint-Domingue · 1762")
L("Hikâye, bugünkü Haiti'de, o zamanki adıyla Saint-Domingue'de başlıyor.")
V("brunias", "in", focus=(0.5, 0.45))
L("1762'de, Fransız bir soylu ile Marie-Cessette adında siyahi bir köle kadının oğlu dünyaya geliyor: Thomas-Alexandre.")
V("gen_portrait", "in", focus=(0.5, 0.3))
L("Babası, borç içinde yaşayan bir marki. Fransa'ya dönmek için para bulamayınca, korkunç bir şey yapıyor:")
L("Kendi oğlunu, yol parası karşılığında rehin olarak satıyor.", pause=0.6)
L("Sonra onu geri satın alıyor ve 1776'da yanında Fransa'ya götürüyor.")
MAP()
L("Okyanusu aşan bu yolculuk, ailenin kaderini sonsuza dek değiştirecek.")
V("temple", "in", focus=(0.4, 0.5))
CAP("Paris · 1776")
L("Paris'te genç Thomas-Alexandre bir soylu gibi yetiştiriliyor. Eskrim öğreniyor, binicilik öğreniyor. Uzun boylu, son derece güçlü ve yakışıklı.")
L("Ama babasıyla arası açılınca, 1786'da orduya sıradan bir er olarak yazılıyor. Babasının soyadını değil, annesinin soyadını alıyor: Dumas.")
MUSIC("arrest")
V("bastille", "in")
L("Sonra Fransız Devrimi patlıyor. Ve devrim, yetenekli askerlere bütün kapıları açıyor.")
V("gen_lethiere", "in", focus=(0.5, 0.25), zoom=1.3)
L("Er Dumas inanılmaz bir hızla yükseliyor. Sadece yedi yıl içinde, 1793'te general oluyor. Ertesi yıl ise Alpler Ordusu'nun başkomutanı.")
V("arcole", "in", focus=(0.5, 0.4))
L("İtalya'da, genç bir generalin, Napolyon Bonapart'ın emrinde savaşıyor. Tirol'deki o efsanevi köprü savunması da bu yıllarda yaşanıyor.")
V("pyramids", "right")
CAP("Mısır · 1798")
L("1798'de Napolyon'la birlikte Mısır seferine katılıyor. Ama ikisi arasındaki gerginlik giderek büyüyor. Dumas, seferi açıkça eleştiriyor.")
MUSIC("dark")
V("taranto", "in")
CAP("Taranto · 1799")
SFX("waves", gain=0.7)
L("1799'da Fransa'ya dönmek için bindiği gemi, fırtınada hasar görüp İtalya kıyısındaki Taranto'ya sığınmak zorunda kalıyor.")
L("Burası, Fransa'ya düşman Napoli Krallığı'nın toprakları. Dumas tutuklanıyor ve bir zindana atılıyor.", pause=0.6)
V("gen_pichat", "in", focus=(0.5, 0.3), zoom=1.3)
L("İki yıl boyunca karanlık bir hücrede kalıyor. Zehirlendiğine inanıyor. Sağlığı geri dönülmez biçimde bozuluyor.")
L("Serbest bırakıldığında, artık eski dev adam değil. Napolyon da ona sırtını dönüyor; emekli maaşı bile bağlanmıyor.")
V("villers", "in")
CAP("Villers-Cotterêts · 1802")
L("24 Temmuz 1802'de, Villers-Cotterêts adlı küçük bir kasabada, generalin oğlu dünyaya geliyor: Alexandre.")
SFX("bell", gain=0.5)
L("Ve 1806'da general, zindanın bıraktığı izlerle, henüz kırk üç yaşındayken hayatını kaybediyor. Küçük Alexandre o sırada üç buçuk yaşında.", pause=0.8)

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Kâtibin Rüyası", "1806 – 1828")
MUSIC("childhood")
V("gen_portrait", "in", focus=(0.5, 0.35))
L("Babasının öldüğü gece, küçük Alexandre evdeki tüfeği alıp merdivenlere yöneliyor. Annesi nereye gittiğini sorunca şöyle cevap veriyor:")
Q("Cennete gidiyorum... Babamı öldüren Tanrı'yı öldürmeye.", "Alexandre Dumas · Anılarım", pause=1.0)
V("deveria", "in", focus=(0.5, 0.3))
L("Dul kalan annesi, oğluyla birlikte yoksulluk içinde yaşıyor. Devlet, generalin ailesine tek kuruş yardım etmiyor.")
L("Alexandre okulda pek başarılı değil. Ama iki yeteneği var: ormanda saatlerce avlanmak... ve olağanüstü güzel bir el yazısı.")
L("Bu el yazısı, onun kaderini değiştirecek.")
V("henri3", "in", focus=(0.5, 0.45))
L("Bir noterin yanında kâtip olarak çalışmaya başlıyor. Bir gün, bir tiyatro topluluğunun sahnelediği Hamlet'i izliyor... ve büyüleniyor.")
L("Artık tek bir hayali var: Paris'e gitmek ve tiyatro yazarı olmak.")
MUSIC("rise")
V("temple", "right")
CAP("Paris · 1823")
L("1823'te, cebinde çok az parayla Paris'e geliyor ve babasının eski silah arkadaşı General Foy'un kapısını çalıyor.")
L("General ona ne bildiğini soruyor: Matematik? Hukuk? Latince? Hiçbiri.")
L("Sonra genç adam, bir kâğıda adresini yazıyor. General el yazısını görünce gülümsüyor: İşte seni kurtaracak olan bu.")
V("louis_philippe", "in", focus=(0.5, 0.3))
L("Ve Alexandre, Orléans Dükü'nün sekreterliğinde kâtip olarak işe başlıyor. Bu dük, yıllar sonra Fransa kralı Louis-Philippe olacak.")
V("dumas1832", "in", focus=(0.5, 0.3))
L("Gündüzleri mektup kopyalıyor, geceleri ise okuyor. Shakespeare, Schiller, Walter Scott, tarih kitapları...")
L("1824'te komşusu olan terzi Laure Labay'dan bir oğlu oluyor. Ona da kendi adını veriyor: Alexandre.")
L("Bu çocuk da büyüyünce, babası kadar ünlü bir yazar olacak.", pause=0.8)

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Sahnenin Fatihi", "1829 – 1837")
MUSIC("triumph")
V("henri3", "left")
CAP("Comédie-Française · Şubat 1829")
L("Şubat 1829. Paris'in en saygın tiyatrosu Comédie-Française'de bir prömiyer var.")
L("Oyunun adı: Üçüncü Henri ve Sarayı. Yazarı ise yirmi altı yaşında, adını kimsenin bilmediği bir kâtip.")
SFX("applause")
L("Perde kapandığında salon ayağa kalkıyor. Seyirciler çılgınca alkışlıyor.")
V("deveria", "in", focus=(0.5, 0.25), zoom=1.3)
L("Fransız tiyatrosunda yeni bir dönem başlamıştır: Romantizm. Ve bu dönemin ilk büyük sahne zaferi, Dumas'nın.")
V("hugo", "in", focus=(0.5, 0.3))
L("Dumas bir gecede ünlü oluyor. Victor Hugo ile birlikte, eski kuralları yıkan genç yazarların önderi haline geliyor.")
MUSIC("arrest")
V("liberty", "in", focus=(0.45, 0.35))
CAP("Paris · Temmuz 1830")
SFX("cannon", gain=0.8)
L("Bir yıl sonra, Temmuz 1830'da Paris sokaklarında barikatlar kuruluyor. Halk, krala karşı ayaklanmış.")
L("Dumas tüfeğini alıp sokaklara koşuyor. Hatta Soissons kasabasına gidip, cephanelik komutanını tabancayla tehdit ederek isyancılar için barut getiriyor.")
V("louis_philippe", "in", focus=(0.5, 0.25), zoom=1.3)
L("Devrim kazanıyor ve tahta, Dumas'nın eski patronu Orléans Dükü çıkıyor.")
MUSIC("dark")
V("boulanger1831", "in", focus=(0.5, 0.3))
L("Ama Dumas'nın hayatı alkıştan ibaret değil. Siyahi bir generalin oğlu olduğu için, sık sık ırkçı saldırılara maruz kalıyor.")
L("Anlatılır ki bir gün bir adam, onun kökenleriyle alay etmeye kalkar. Dumas sakin bir sesle şöyle cevap verir:")
Q("Babam melezdi, büyükbabam siyahiydi, büyük büyükbabam ise bir maymundu. Görüyorsunuz efendim, benim soyum sizinkinin bittiği yerde başlıyor.",
  "Alexandre Dumas'ya atfedilen söz", pause=1.0)
V("academie", "in", focus=(0.5, 0.5))
L("1830'lar boyunca oyunlarını birbiri ardına sahneye koyuyor. Ama en büyük macerası henüz başlamamış.", pause=0.8)

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "Üç Silahşörler", "1838 – 1844")
MUSIC("adventure")
V("siecle1844", "down")
L("1830'ların sonunda Paris'te yeni bir moda başlıyor: tefrika roman.")
L("Gazeteler her gün bir romanın bir bölümünü yayımlıyor. Okurlar bir sonraki bölümü sabırsızlıkla bekliyor ve gazete satışları patlıyor.")
V("maquet", "in", focus=(0.5, 0.3))
L("Bu sırada Dumas, Auguste Maquet adında genç bir tarih öğretmeniyle tanışıyor.")
L("Maquet araştırmayı ve olay örgüsünü hazırlıyor; Dumas ise sahnelere hayat veriyor, diyalogları yazıyor.")
V("leloir_council", "in", focus=(0.5, 0.4))
L("Bir gün eski bir kitapta, on yedinci yüzyılda yaşamış gerçek bir silahşörün anılarına rastlıyorlar: Mösyö d'Artagnan'ın Anıları.")
V("siecle1844", "in", focus=(0.3, 0.70), zoom=1.7)
CAP("Le Siècle · 14 Mart 1844")
L("Ve 14 Mart 1844'te, Le Siècle gazetesinde yeni bir romanın ilk bölümü çıkıyor: Üç Silahşörler.")
V("leloir_praise", "in", focus=(0.5, 0.4))
L("Gaskonyalı, fakir ama gözü pek bir delikanlı: d'Artagnan. Ve kralın üç silahşörü: Athos, Porthos ve Aramis.")
SFX("sword", gain=0.9)
V("leloir_stairs", "in", focus=(0.5, 0.45))
L("Düellolar, entrikalar, kraliçenin elmasları, kurnaz Kardinal Richelieu ve güzel ama tehlikeli Milady...")
V("leloir_dance", "in", focus=(0.5, 0.4))
L("Paris çıldırıyor. İnsanlar, gazetenin yeni sayısını almak için kuyruğa giriyor.")
L("Ve romanın o unutulmaz sözü, bugün hâlâ dünyanın her yerinde tekrarlanıyor:")
Q("Hepimiz birimiz, birimiz hepimiz için!", "Üç Silahşörler · 1844", voice="narrator_slow", pause=1.0)
V("nadar2", "in", focus=(0.5, 0.3))
L("Roman öyle sevilir ki Dumas hemen devamını yazmaya başlar: Yirmi Yıl Sonra.", pause=0.8)

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "İntikamın Romanı", "1844 – 1846")
MUSIC("dark")
V("chateau_if", "in", focus=(0.5, 0.5))
L("Ama Dumas'nın aklında başka bir hikâye de var. Paris polisinin eski arşivlerinden derlenmiş bir kitapta, gerçek bir olay okumuş:")
V("dantes_dungeon", "in", focus=(0.5, 0.45))
L("François Picaud adında bir ayakkabıcı, kıskanç arkadaşlarının iftirasıyla yıllarca hapse atılıyor.")
L("Hapisteyken, bir din adamından büyük bir servetin yerini öğreniyor. Ve serbest kaldığında, ona ihanet edenlerden tek tek intikam alıyor.")
V("gen_pichat", "in", focus=(0.5, 0.35))
L("Dumas'nın aklına bir başka zindan geliyor: babasının, Taranto'da çürüdüğü o hücre.")
L("Ve bu iki hikâyeden, dünya edebiyatının en büyük intikam romanı doğuyor:")
L("Monte Kristo Kontu.", pause=0.8)
V("dantes", "in", focus=(0.5, 0.4))
L("Genç denizci Edmond Dantès, düğün gününde tutuklanıyor. Ona iftira atanlar; kıskanç bir arkadaş, nişanlısına göz koyan bir rakip ve kariyerini korumak isteyen bir savcı.")
V("chateau_if", "right")
SFX("waves", gain=0.8)
L("Dantès, Marsilya açıklarındaki If Şatosu'nun zindanına kapatılıyor. Tam on dört yıl boyunca.")
V("faria", "in", focus=(0.5, 0.4))
L("Zindanda, yaşlı Rahip Faria ile tanışıyor. Faria ona tarih, bilim, diller öğretiyor... ve Monte Kristo adasında saklı bir hazinenin yerini.")
V("sack", "in", focus=(0.5, 0.45))
L("Faria ölünce Dantès, onun cesedinin yerine çuvala giriyor. Gardiyanlar çuvalı denize atıyor... ve Dantès özgürlüğe yüzüyor.")
V("treasure", "in", focus=(0.5, 0.45))
L("Yıllar sonra, inanılmaz bir servetle geri dönüyor. Artık o, gizemli Monte Kristo Kontu. Ve intikam zamanı gelmiştir.")
V("count", "in", focus=(0.5, 0.3))
L("Roman 1844'ten 1846'ya kadar tefrika ediliyor. Bütün Fransa, her yeni bölümü nefesini tutarak bekliyor.")
V("fabrique", "in", focus=(0.5, 0.4))
L("Ama başarı, düşmanları da beraberinde getiriyor. 1845'te bir gazeteci, Dumas'yı bir roman fabrikası işletmekle suçlayan bir broşür yayımlıyor.")
L("Broşür, ırkçı hakaretlerle dolu. Dumas dava açıyor ve gazeteci, iftira suçundan hapis cezası alıyor.")
V("maquet", "in", focus=(0.5, 0.3), zoom=1.3)
L("Evet, Dumas'nın yardımcıları vardı. Ama o romanlara ruhunu veren onun kalemiydi. Maquet'nin tek başına yazdığı romanlar hiçbir zaman aynı ilgiyi görmedi.", pause=0.8)

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Monte Kristo Şatosu", "1847 – 1852")
MUSIC("festive")
V("chateau_mc", "up")
CAP("Port-Marly · 25 Temmuz 1847")
L("Artık Dumas, Fransa'nın en çok kazanan yazarı. Ve parayı harcamayı da en az kazanmayı sevdiği kadar seviyor.")
L("Paris yakınlarında, kendine masallardaki gibi bir şato yaptırıyor. Adını da en ünlü kahramanından alıyor: Monte Kristo Şatosu.")
SFX("fireworks", gain=0.8)
L("25 Temmuz 1847'deki açılış şölenine, tam altı yüz kişi davet ediliyor.")
V("betes", "in", focus=(0.5, 0.4))
L("Bahçede maymunlar, papağanlar, bir akbaba, köpekler ve kediler dolaşıyor. Kapısı herkese açık; tanımadığı insanlar bile gelip haftalarca kalıyor.")
V("chateau_mc2", "in", focus=(0.5, 0.4))
L("Bahçedeki küçük köşke ise If Şatosu adını veriyor. Orada, saatlerce durmadan yazıyor.")
V("theatre_hist", "in", focus=(0.5, 0.4))
L("Aynı yıl kendi tiyatrosunu da kuruyor: Théâtre Historique. Burada yalnızca kendi oyunları sahneleniyor.")
MUSIC("dark")
V("liberty", "left")
CAP("Paris · 1848")
L("Ama 1848'de Fransa'da yeni bir devrim patlıyor. Kral Louis-Philippe tahttan iniyor. Tiyatrolar boşalıyor; kimse bilet almıyor.")
V("carjat", "in", focus=(0.5, 0.3))
L("Dumas'nın tiyatrosu batıyor. Borçlar dağ gibi birikiyor. Ve şato, elinden çıkıyor.")
V("antwerp", "in", focus=(0.5, 0.5))
CAP("Brüksel · 1851")
L("1851'in sonunda, alacaklılardan kaçmak için Brüksel'e sığınıyor. Aynı günlerde, Üçüncü Napolyon'a karşı çıkan Victor Hugo da oradadır. İki eski dost, sürgünde yeniden buluşuyor.", pause=0.8)

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Kılıç ve Kalem", "1853 – 1864")
MUSIC("adventure")
V("petit1860", "in", focus=(0.5, 0.3))
L("Ama Dumas'yı yıkmak kolay değil. Paris'e dönüp kendi gazetesini kuruyor: Le Mousquetaire, yani Silahşör. Gazetenin neredeyse tamamını kendisi yazıyor.")
V("kalmuk", "in", focus=(0.5, 0.3))
CAP("Rusya · 1858")
L("1858'de Rusya'ya uzun bir yolculuğa çıkıyor. Sankt Peterburg'dan Moskova'ya, oradan Volga boyunca Kafkasya'ya kadar gidiyor.")
V("chokha", "in", focus=(0.5, 0.3))
L("Yerel kıyafetler giyip fotoğraf çektiriyor ve gördüğü her şeyi yazıyor.")
V("garibaldi", "in", focus=(0.5, 0.3))
CAP("İtalya · 1860")
L("1860'ta ise yeni bir macera onu bekliyor. İtalya'da Garibaldi, ülkeyi birleştirmek için savaşıyor.")
SFX("waves", gain=0.6)
L("Dumas kendi yatı Emma ile İtalya'ya gidiyor ve kendi cebinden, Garibaldi'nin askerleri için silah satın alıyor.")
V("naples_entry", "right")
CAP("Napoli · 1860")
L("Garibaldi Napoli'ye girdiğinde, minnettarlığını göstermek için Dumas'yı Napoli müzelerinin ve kazılarının müdürü yapıyor.")
L("Dumas üç yıl boyunca Napoli'de yaşıyor ve orada bir gazete de çıkarıyor.", pause=0.8)

# ---------------------------------------------------------------- BÖLÜM VIII
CH("VIII", "Son Perde", "1864 – 1870")
MUSIC("grief")
V("dumas_late", "in", focus=(0.5, 0.3))
L("1864'te Paris'e döndüğünde, Dumas artık altmış yaşını geçmiş. Hâlâ yazıyor, hâlâ harcıyor, hâlâ borçlanıyor.")
V("menken", "in", focus=(0.5, 0.3))
L("1866'da, Amerikalı ünlü oyuncu Adah Isaacs Menken ile yaşadığı ilişki Paris'te skandal yaratıyor. İkisinin birlikte çektirdiği fotoğraflar, vitrinlerde satılıyor.")
V("dumasfils", "in", focus=(0.5, 0.3))
L("Bu arada oğlu Alexandre da artık en az babası kadar ünlü.")
V("mucha", "up")
L("Onun romanı Kamelyalı Kadın, Verdi'nin La Traviata operasına ilham vermiş.")
V("dumasfils", "in", focus=(0.5, 0.3), zoom=1.3)
L("Oğul, babası için o meşhur sözü söylüyor:")
Q("Babam, ben küçükken edindiğim büyük bir çocuktur.", "Alexandre Dumas (oğul)", pause=1.0)
MUSIC("death")
V("nadar2", "in", focus=(0.5, 0.3), zoom=1.3)
CAP("Puys · 1870")
L("1870'te Dumas felç geçiriyor ve oğlunun Manş kıyısındaki evine taşınıyor. Fransa, Prusya ile savaşta; düşman orduları Paris'e doğru ilerliyor.")
L("Anlatılana göre, son günlerinde şöminenin üstündeki tek bir altın paraya bakıp oğluna şöyle diyor:")
SFX("coin", gain=0.8)
Q("Herkes müsrif olduğumu söyler. Ama Paris'e yirmi frankla gelmiştim. Bak, o yirmi frank hâlâ duruyor.",
  "Alexandre Dumas'ya atfedilen söz", pause=1.0)
SFX("bell", gain=0.6)
L("5 Aralık 1870'te Alexandre Dumas, altmış sekiz yaşında hayata gözlerini yumuyor.")
V("villers", "in", focus=(0.5, 0.5))
L("Savaşın gölgesinde ölümü neredeyse fark edilmiyor bile. Savaş bittikten sonra, doğduğu kasabaya, babasının yanına gömülüyor.", pause=0.8)

# ---------------------------------------------------------------- BÖLÜM IX
CH("IX", "Ölümsüzlük", "2002")
MUSIC("finale")
V("pantheon", "up")
CAP("Paris · 30 Kasım 2002")
L("Ama hikâye burada bitmiyor. Ölümünden yüz otuz iki yıl sonra, 30 Kasım 2002'de Paris'te görkemli bir tören düzenleniyor.")
L("Dumas'nın naaşı, Fransa'nın en büyük insanlarının yattığı Panteon'a taşınıyor.")
V("leloir_praise", "in", focus=(0.5, 0.35), zoom=1.3)
L("Tabutunu silahşör kıyafetleri giymiş askerler taşıyor. Üzerindeki mavi örtüde ise şu söz yazılı: Hepimiz birimiz, birimiz hepimiz için.")
V("gen_lethiere", "in", focus=(0.5, 0.3))
L("Fransa Cumhurbaşkanı Jacques Chirac, törende bunun Dumas'ya yapılmış bir haksızlığın giderilmesi olduğunu söylüyor.")
V("monument", "in", focus=(0.5, 0.4))
L("Bugün Dumas'nın kitapları neredeyse yüz dile çevrilmiş durumda. Monte Kristo ve Üç Silahşörler, yüzlerce kez sinemaya, diziye ve çizgi romana uyarlandı.")
L("Osmanlı İstanbul'unda bile Monte Kristo, 1870'lerin başında Türkçeye çevrilmiş ve elden ele dolaşmıştı.")
V("hugo", "in", focus=(0.5, 0.3), zoom=1.3)
L("Victor Hugo, eski dostu için şöyle yazmıştı:")
Q("O, Fransız olmaktan öte bir Avrupalıydı; Avrupalı olmaktan öte, bütün dünyanındı.", "Victor Hugo · 1872", pause=1.0)
V("deveria", "in", focus=(0.5, 0.3))
L("Bir kölenin torunu, bir generalin oğlu, cebinde birkaç frankla Paris'e gelen bir kâtip...")
L("Alexandre Dumas, bize maceranın, dostluğun ve umudun ölümsüz hikâyelerini bıraktı.")
V("nadar", "in", focus=(0.5, 0.3), zoom=1.35)
L("Ve Monte Kristo Kontu'nun son satırlarında, belki de kendi hayatının özetini yazdı:")
Q("Bütün insan bilgeliği şu iki kelimede saklıdır: Beklemek ve umut etmek.", "Monte Kristo Kontu · 1846", pause=1.6)
END()
L("Dumas'nın hangi kitabını okudunuz? Yorumlarda bizimle paylaşın. İzlediğiniz için teşekkürler.", pause=2.0)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "ALEXANDRE DUMAS", "subtitle": "Hayatı Bir Romandı", "years": "1802 – 1870", "image": "nadar"}
END = {"name": "ALEXANDRE DUMAS", "years": "1802 – 1870"}
PAUSE_SCALE = 0.5      # cümleler arası boşluklar kısa
CLIP_TAIL = 0.08
CHAPTER_SEC = 4.3
TITLE_SEC = 5.6
NARRATOR_RATE = "+0%"
CROP = {"plantation": (0.0, 0.0, 0.0, 0.21), "dumasfils": (0.2, 0.15, 0.2, 0.17), "henri3": (0.205, 0.12, 0.165, 0.175)}

# Türkçe sesin Fransızca isimleri doğru okuması için (ekranda/altyazıda özgün yazım kalır)
PRONOUNCE = {
    "Thomas-Alexandre": "Toma Aleksandr",
    "Alexandre": "Aleksandr",
    "Dumas": "Düma",
    "Saint-Domingue": "Sen Domeng",
    "Marie-Cessette": "Mari Sezet",
    "Villers-Cotterêts": "Viler Kotre",
    "Foy": "Fua",
    "Orléans": "Orlean",
    "Louis-Philippe": "Lui Filip",
    "Laure Labay": "Lor Labe",
    "Comédie-Française": "Komedi Fransez",
    "Victor Hugo": "Viktor Hügo",
    "Soissons": "Suason",
    "Auguste": "Ogüst",
    "Maquet": "Make",
    "d'Artagnan": "Dartanyan",
    "Athos": "Atos",
    "Porthos": "Portos",
    "Richelieu": "Rişliyö",
    "Le Siècle": "Lö Siyekl",
    "François Picaud": "Fransua Piko",
    "Edmond Dantès": "Edmon Dantes",
    "Dantès": "Dantes",
    "Port-Marly": "Por Marli",
    "Théâtre Historique": "Teatr İstorik",
    "Le Mousquetaire": "Lö Musketer",
    "Adah Isaacs Menken": "Ada Ayzaks Menkın",
    "Jacques Chirac": "Jak Şirak",
}

MAP = {
    "title": "Saint-Domingue'dan Fransa'ya · 1776",
    "footer": "Atlas Okyanusu'nu aşan bir yolculuk  ·  yaklaşık 7.000 km",
    "route": [("Port-au-Prince", -72.34, 18.54, "below"), ("Le Havre", 0.11, 49.49), ("Paris", 2.35, 48.86, "below")],
    "texts": [("Saint-Domingue", -72.8, 22.6), ("Atlas Okyanusu", -38.0, 33.0), ("Fransa", 2.0, 44.0)],
    "proj": {"lon0": -78.0, "lat0": 52.0, "x0": 330, "y0": 300, "scale": 17.0, "kx": 0.84},
    "grid": {"lon": (-75, 0, 15), "lat": (20, 50, 10)},
    "curve": -0.12,
}

THUMB = {"image": "nadar", "crop": (0.12, 0.05, 0.78), "line1": "ALEXANDRE DUMAS",
         "line2": ["HAYATI", "BİR ROMANDI"], "tagline": "Bir kölenin torunu, edebiyatın kralı"}

YOUTUBE = {
    "title": "Alexandre Dumas'nın Hayatı: Üç Silahşörler ve Monte Kristo'nun Yazarı | Belgesel",
    "intro": [
        "1797'de Tirol Alpleri'nde bir köprüyü tek başına tutan siyahi bir general... Annesi Karayipler'de bir köleydi. "
        "Oğlu ise bir gün dünyanın en çok okunan yazarlarından biri olacaktı: Alexandre Dumas.",
        "Cebinde birkaç frankla Paris'e gelen bir kâtipten Üç Silahşörler'in ve Monte Kristo Kontu'nun yazarına; "
        "devrimler, düellolar, şatolar, iflaslar, sürgün ve Garibaldi'yle İtalya macerası... Hayatı kendi romanlarından "
        "bile daha maceralı bir adamın hikâyesi.",
    ],
    "opening": "Giriş: Tirol'deki köprü, 1797",
    "closing": "Kapanış: Dumas'nın mirası",
    "closing_cue": "__none__",
    "question": "Sizce Dumas'nın en iyi romanı hangisi: Üç Silahşörler mi, Monte Kristo Kontu mu? Yorumlarda yazın.",
    "hashtags": "#AlexandreDumas #Belgesel #ÜçSilahşörler #MonteKristo #FransızEdebiyatı #Edebiyat #Biyografi",
    "tags": ["Alexandre Dumas", "Aleksandr Düma", "Dumas hayatı", "Alexandre Dumas belgesel", "Üç Silahşörler",
             "Monte Kristo Kontu", "Monte Kristo", "d'Artagnan", "Fransız edebiyatı", "edebiyat belgeseli",
             "biyografi", "Dumas kimdir", "General Dumas", "Kara Kont"],
    "file": "dumas",
}

SHORTS = [
    {"id": "kara_seytan", "lines": (0, 9), "hook": "Köprüyü tek başına tutan *Kara Şeytan*",
     "title": "Köprüyü tek başına tutan 'Kara Şeytan' ⚔️ | Alexandre Dumas'nın babası",
     "desc": "Avrupa'da general olan ilk siyahi askerlerden biri ve oğlunun yazdığı en büyük intikam romanı.",
     "tags": ["#AlexandreDumas", "#MonteKristo", "#tarih", "#edebiyat"]},
    {"id": "tanriyi_oldurmeye", "lines": (29, 33), "hook": "4 yaşında *Tanrı'yı öldürmeye* gitti",
     "title": "Babası ölünce Tanrı'yı öldürmeye gitti… 😳 | Alexandre Dumas",
     "desc": "Üç Silahşörler'in yazarının çocukluğundan inanılmaz bir an.",
     "tags": ["#AlexandreDumas", "#ÜçSilahşörler", "#edebiyat"]},
    {"id": "irkciya_cevap", "lines": (51, 53), "hook": "Irkçıya verilen *en efsane* cevap",
     "title": "Irkçıya verilen en efsane cevap 🔥 | Alexandre Dumas",
     "desc": "Siyahi bir generalin oğlu olan Dumas'ya atfedilen meşhur söz.",
     "tags": ["#AlexandreDumas", "#edebiyat", "#tarih"]},
    {"id": "yirmi_frank", "lines": (104, 108), "hook": "Paris'e *20 frankla* geldi… öldüğünde hâlâ duruyordu",
     "title": "Paris'e 20 frankla geldi, öldüğünde o 20 frank hâlâ duruyordu 🪙 | Dumas",
     "desc": "Servetler kazanıp hepsini harcayan Monte Kristo'nun yazarının son günleri.",
     "tags": ["#AlexandreDumas", "#MonteKristo", "#edebiyat"]},
]

NARRATOR_VOICE = "tr-TR-AhmetNeural"  # bu video Ahmet ile üretildi
