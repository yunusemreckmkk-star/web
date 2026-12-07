# -*- coding: utf-8 -*-
"""George Orwell belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py).

Anlatım ilkesi: her bölüm, hayatındaki bir sahneyi bir kitaba bağlar ("Bu kitabı neden böyle yazdı?").
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ (kanca)
MUSIC("tension")
SFX("wind", gain=0.35)
SIL(0.6)
V("alcubierre", "in", focus=(0.5, 0.45))
CAP("Aragon cephesi, İspanya · 20 Mayıs 1937")
L("20 Mayıs 1937. İspanya'da iç savaş sürüyor. Huesca cephesinde saat sabahın beşi.")
V("huesca_ilp", "in", focus=(0.62, 0.3))
L("Siperde uzun boylu bir İngiliz gönüllü, nöbetçilerle konuşuyor. Boyu bir doksanı geçiyor; başı siperin üstünde kalıyor.")
V("alcubierre", "in", focus=(0.5, 0.35), zoom=1.35)
L("Karşı taraftaki bir keskin nişancı tetiği çekiyor.", pause=2.5)
SFX("shot", offset=-2.3, gain=1.0)   # tetik cümlesi biter bitmez; ardından 2 saniyelik sessizlik
V("huesca_ilp", "in", focus=(0.63, 0.24), zoom=1.7)
L("Bir kurşun, adamın boğazını delip geçiyor. Şah damarını ise kıl payı ıskalıyor.")
L("Yere yığılırken aklına gelen ilk şey karısı oluyor. Hemen ardından, bu dünyadan ayrılmak zorunda kalmanın öfkesi.")
L("Ama ölmüyor. Doktorlar, sesinin bir daha geri gelmeyeceğini söylüyor. Yanılıyorlar.")
V("af_first", "in", focus=(0.5, 0.45))
L("Asıl yarayı ise sonra alacak. İspanya'da gördüğü yalanlar, onu dünyanın en ünlü iki romanına götürecek: Hayvan Çiftliği ve 1984.")
MUSIC("reveal")
V("press1943", "in", focus=(0.5, 0.3))
L("Bu adamın asıl adı Eric Arthur Blair. Dünya onu başka bir adla tanıyor: George Orwell.")
L("Peki Orwell bu kitapları neden böyle yazdı? Cevap, kendi hayatında saklı.", pause=0.6)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Eric", "1903 – 1921")
MUSIC("childhood")
V("motihari", "right")
CAP("Doğduğu ev · Motihari, Hindistan")
L("25 Haziran 1903. Hindistan'ın kuzeyinde, küçük bir kasaba: Motihari.")
L("Eric, İngiliz sömürge yönetiminde çalışan bir memurun oğlu. Babası, Afyon Dairesi'nde görevli.")
L("Eric daha bir yaşındayken, annesi onu ve ablasını İngiltere'ye götürüyor.")
V("awake_poem", "in", focus=(0.5, 0.4))
CAP("İlk yayımlanan şiiri · 1914")
L("Küçük yaşta ne olmak istediğini biliyor. On bir yaşındayken ilk şiiri yerel bir gazetede yayımlanıyor.")
Q("Çok küçük yaşlardan, belki beş altı yaşımdan beri, büyüyünce yazar olacağımı biliyordum.", "Neden Yazıyorum · 1946",
  voice="narrator_slow", pause=0.8)
V("eton_chapel", "right")
CAP("Eton Koleji")
L("Parlak bir öğrenci. Burs kazanıp İngiltere'nin en seçkin okulu Eton'a giriyor.")
V("huxley1927", "in", focus=(0.5, 0.3))
CAP("Aldous Huxley · 1927")
L("Fransızca öğretmenlerinden biri, ileride Cesur Yeni Dünya'yı yazacak olan Aldous Huxley.")
L("Yani yirminci yüzyılın en ünlü iki distopyasının yazarları, bir süre aynı sınıfta.")
V("eton_painting", "in", focus=(0.5, 0.45))
L("Ama ailesinin onu üniversiteye gönderecek parası yok. Eric, on dokuz yaşında bambaşka bir yola çıkıyor.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "İmparatorluğun Polisi", "1922 – 1927")
MUSIC("exile")
V("mandalay_temple", "right")
CAP("Mandalay, Burma")
L("1922. Burma, yani bugünkü Myanmar. O yıllarda İngiliz İmparatorluğu'nun bir parçası.")
L("Burada sömürge polisine katılıyor. Mandalay'daki polis okulunun ardından, küçük kasabalarda görev yapıyor.")
V("burma_passport", "in", focus=(0.5, 0.3))
CAP("Burma yıllarından bir fotoğraf")
L("Beş yıl boyunca imparatorluğu en yakından görüyor: hapishaneler, darağaçları, korku ve nefret.")
V("elephant", "in", focus=(0.5, 0.5))
L("Yıllar sonra, Moulmein'de yaşadığını anlattığı bir olayı yazıyor: Bir Fili Vurmak.")
L("Zincirini koparan bir fil, bir adamı ezip öldürmüş. Genç polis tüfeğini alıp yola çıkıyor. Arkasında, en az iki bin kişilik bir kalabalık.")
L("Fil artık sakin, otluyor. Onu vurmak için hiçbir neden yok.")
L("Ama genç polis, kalabalığın önünde gülünç duruma düşmemek için tetiği çekiyor.", pause=2.5)
SFX("shot", offset=-2.3, gain=0.55)
L("Ve o anda, imparatorluğun gizli yüzünü anlıyor:")
Q("Beyaz adam zorbaya dönüştüğünde, yok ettiği şey kendi özgürlüğüdür.", "Bir Fili Vurmak · 1936",
  voice="narrator_slow", pause=0.8)
V("katha_club", "in", focus=(0.5, 0.5))
CAP("Katha'daki eski İngiliz Kulübü")
L("1927'de, İngiltere'ye izne döndüğünde istifa ediyor. Büyük ölçüde bir soygun düzeni olarak gördüğü imparatorluğa, artık hizmet edemeyeceğini söylüyor.")
V("burmese_days", "in", focus=(0.5, 0.4))
L("Bu yıllardan ilk romanı doğacak: Burma Günleri. Sömürgecilerin kulübünde geçen, acımasız bir hikâye.")
L("Peki neden böyle yazdı? Çünkü Orwell zulmü uzaktan izlememişti. Onu uygulayanların arasında, üniformanın içindeydi.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "En Alttakiler", "1927 – 1933")
MUSIC("dark")
V("portobello", "in", focus=(0.5, 0.5))
CAP("Portobello Road, Londra · 1927")
L("Eric, Londra'ya dönüyor. Yazar olmaya kararlı. Ama önce, vicdanındaki yükten kurtulmak istiyor.")
L("Ezilenlerin arasına karışmaya karar veriyor. Eski kıyafetler giyiyor, evsizlerle birlikte sokaklarda dolaşıyor, kimsesizler yurtlarında yatıyor.")
V("paris_latin", "in", focus=(0.5, 0.5))
CAP("Paris'te bir ara sokak · Ōhashi Ryōkai, 1929-33")
L("1928 yılında Paris'e gidiyor. Parası bitince, lüks bir otelin mutfağında bulaşıkçı olarak çalışıyor.")
V("paris_mouffetard2", "in", focus=(0.5, 0.5))
CAP("Paris · Rue Mouffetard, 1925")
L("Sıcak, pis ve gürültülü bir mutfak. Sabahtan geceye kadar tabak, çatal, tencere.")
V("down_out", "in", focus=(0.5, 0.4))
CAP("Kitabın Fransızca baskısı · 1935")
L("Bu yılları ilk kitabında anlatıyor: Paris ve Londra'da Beş Parasız. Kitap 1933'te yayımlanıyor.")
V("c1940", "in", focus=(0.5, 0.3))
CAP("George Orwell · 1940 civarı (renklendirilmiş)")
L("Ama kitap, Eric Blair adıyla çıkmıyor. Yayıncısına birkaç farklı takma ad öneriyor. Kendi gönlünden geçen ise George Orwell.")
V("orwell_river", "right")
CAP("Orwell Nehri · Suffolk")
L("George, en sıradan İngiliz isimlerinden biri. Orwell ise Suffolk'taki bir nehrin adı.")
L("Peki bu kitabı neden böyle yazdı? Çünkü yoksulluğu kitaplardan değil, kendi aç midesinden öğrenmek istiyordu.")

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "İspanya", "1936 – 1937")
MUSIC("rise")
V("wigan_pit", "in", focus=(0.5, 0.5))
CAP("Wigan'da bir kömür ocağı · 1899")
L("1936'nın başında, yayıncısı onu İngiltere'nin kuzeyindeki maden kasabalarına gönderiyor.")
L("Orwell, madenci ailelerinin yanında kalıyor. Kömür ocaklarına iniyor, dar tünellerde iki büklüm yürüyor.")
V("left_book_club", "in", focus=(0.5, 0.5))
L("Bu yolculuktan Wigan İskelesi Yolu çıkıyor. Yoksulluğu rakamlarla değil, insanların yüzleriyle anlatan bir kitap.")
V("eileen", "in", focus=(0.5, 0.35))
CAP("Eileen O'Shaughnessy · temsilî çizim")
L("Aynı yıl Eileen O'Shaughnessy ile evleniyor. Eileen, Oxford mezunu, zeki ve esprili bir kadın.")
V("militia_barricade", "in", focus=(0.5, 0.4))
CAP("Barselona, La Rambla · 25 Temmuz 1936")
L("Temmuz 1936'da İspanya'da iç savaş patlıyor. General Franco'nun askerleri, seçilmiş cumhuriyet hükümetine karşı ayaklanıyor.")
V("militia_woman", "in", focus=(0.5, 0.45))
CAP("Milis eğitimi · İspanya, Ağustos 1936")
L("Orwell, Aralık'ta Barselona'ya varıyor. Aklında gazete yazıları var. Ama neredeyse hemen silaha sarılıyor.")
V("poum_fai", "in", focus=(0.5, 0.5))
CAP("POUM ve FAI gösterisi · Mart 1937")
L("Küçük, Stalin karşıtı bir Marksist partinin, POUM'un milislerine katılıyor. Bu seçim, ileride hayatına mal olabilecek.")
V("huesca_ilp", "in", focus=(0.5, 0.4))
CAP("Orwell (arkada, en uzun) ve Eileen (önde) · Huesca cephesi, Mart 1937")
L("Aylarca soğuk siperlerde bekliyor. Sonra, 20 Mayıs sabahı o kurşun geliyor.")
MUSIC("arrest")
V("continental", "in", focus=(0.5, 0.5))
CAP("Hotel Continental, Barselona")
L("Orwell yaralıyken, Barselona'da bambaşka bir savaş başlıyor. Sovyetler Birliği'nin desteklediği komünistler, POUM'u yasaklıyor.")
L("Dün yan yana savaştığı insanlar, bir gecede faşist casusu ilan ediliyor. Arkadaşları tutuklanıyor; bazıları bir daha hiç görülmüyor.")
L("Polis, Eileen'in kaldığı otel odasını didik didik arıyor. Mektupları, defterleri alıp götürüyor.")
L("Orwell birkaç gece sokaklarda saklanarak uyuyor.")
V("portbou", "in", focus=(0.5, 0.5))
CAP("Portbou · İspanya-Fransa sınırı")
SFX("train", gain=0.35)
L("23 Haziran 1937'de, Eileen ile birlikte trenle Fransa'ya kaçmayı başarıyorlar.")
V("huesca_ilp", "in", focus=(0.66, 0.4), zoom=1.8)
L("Birkaç hafta sonra, casusluk ve vatan hainliği davalarına bakan bir mahkemeye rapor sunuluyor. Raporda ikisinin adı, bilinen Troçkistler olarak geçiyor.")
V("press1943", "in", focus=(0.5, 0.28), zoom=1.3)
L("Ama Orwell'i asıl sarsan, gazetelerde okudukları oluyor. Hiç yaşanmamış çatışmalar haber yapılıyor. Kahramanca savaşan adamlar hain diye yazılıyor.")
Q("İspanya'da ilk kez, gerçeklerle hiçbir ilgisi olmayan gazete haberleri gördüm. Sıradan bir yalanın taşıdığı ilgiyi bile taşımayan haberler.",
  "İspanya Savaşına Dönüp Bakarken · 1942", voice="narrator_slow", pause=0.8)
L("Ve kafasında korkunç bir soru beliriyor: Geçmiş böyle yeniden yazılabiliyorsa, geriye gerçek diye bir şey kalır mı?")
V("c1940", "in", focus=(0.5, 0.28), zoom=1.25)
L("İngiltere'ye dönünce yaşadıklarını yazıyor: Katalonya'ya Selam. Kitap neredeyse hiç satmıyor. İlk baskının bin beş yüz kopyası, o öldüğünde bile tükenmemiş olacak.")
L("Ama Orwell artık ne için yazdığını biliyor:")
Q("1936'dan beri yazdığım ciddi eserlerin her satırı, doğrudan ya da dolaylı olarak, totalitarizme karşı ve benim anladığım biçimiyle demokratik sosyalizmden yana yazıldı.",
  "Neden Yazıyorum · 1946", voice="narrator_slow", pause=1.0)

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Propaganda Savaşı", "1939 – 1943")
MUSIC("dark")
V("blitz", "in", focus=(0.5, 0.5))
CAP("Londra · 1940")
SFX("boom", gain=0.5)
L("1939'da İkinci Dünya Savaşı başlıyor. Orwell cepheye gitmek istiyor, ama ordu onu sağlık nedeniyle kabul etmiyor.")
V("bbc1940", "in", focus=(0.5, 0.3))
CAP("Orwell, BBC'de")
L("1941'de, BBC'de işe başlıyor. Görevi, Hindistan'a yönelik kültür ve propaganda yayınları hazırlamak.")
L("Her yayın sansürden geçiyor; toplantılar bitmek bilmiyor. Orwell günlüğüne, BBC'nin havasının kız okulu ile tımarhane arası bir şey olduğunu yazıyor.")
L("Bir de şu söylenir: BBC'de toplantılara girdiği odalardan birinin numarası, 101'di.")
V("bigbrother", "in", focus=(0.5, 0.3))
CAP("1984 uyarlamasından bir sahne · 1965")
L("1984'te bu numara, insanın en büyük korkusuyla yüz yüze getirildiği işkence odasının adı olacak: Oda 101.")
V("senate", "up")
CAP("Senate House · Enformasyon Bakanlığı, Londra")
L("Eileen ise Londra'daki bu dev binada, Enformasyon Bakanlığı'nın sansür dairesinde çalışıyor.")
V("moi_poster", "in", focus=(0.5, 0.4))
CAP("Enformasyon Bakanlığı afişi · 1939")
L("Bu bina, 1984'teki Gerçek Bakanlığı'na ilham verdiği söylenen yer. Romanda bu bakanlık, geçmişi her gün yeniden yazıyor.")
V("careless_talk", "in", focus=(0.5, 0.4))
CAP("Enformasyon Bakanlığı afişi · İkinci Dünya Savaşı")
L("Peki bu kitabı neden böyle yazdı? Çünkü Orwell, Gerçek Bakanlığı'nı hayal etmek zorunda kalmadı. Propagandanın nasıl üretildiğini, içeriden gördü.")

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Hayvan Çiftliği", "1943 – 1945")
MUSIC("gamble")
V("af_first", "in", focus=(0.5, 0.4))
CAP("Hayvan Çiftliği · ilk baskı, 1945")
L("1943'te BBC'den ayrılıyor ve küçük bir kitap yazmaya başlıyor. Bir masal.")
L("Fikrin nasıl doğduğunu, kitabın Ukraynaca baskısına yazdığı önsözde anlatıyor: Bir köyde, kocaman bir beygiri kamçıyla süren küçük bir çocuk görmüş.")
L("Ve düşünmüş: Hayvanlar güçlerinin farkına varsa, insanlar onlara asla söz geçiremezdi.")
V("af_de", "in", focus=(0.5, 0.45))
CAP("Almanca ilk baskı · 1946")
L("Hayvan Çiftliği'nde hayvanlar sahiplerini kovuyor ve herkesin eşit olacağı bir düzen kuruyor. Ama domuzlar, yavaş yavaş eski efendilerin yerini alıyor.")
V("tehran", "in", focus=(0.5, 0.4))
CAP("Stalin, Roosevelt ve Churchill · Tahran, 1943")
L("Orwell'in hedefi açık: Stalin'in Sovyetler Birliği. Ama o yıllarda Sovyetler, İngiltere'nin savaştaki müttefiki.")
V("eliot", "in", focus=(0.5, 0.3))
CAP("T. S. Eliot")
L("Kitap dört yayınevinden geri çevriliyor. Ret mektuplarından biri, büyük şair T. S. Eliot'tan geliyor.")
L("Eliot'a göre asıl gereken daha fazla komünizm değil, kamu yararını daha çok düşünen domuzlardı.")
V("huesca_ilp", "out", focus=(0.68, 0.54), zoom=2.1)
CAP("Eileen · Huesca cephesi, 1937")
MUSIC("grief")
L("1944'te Orwell ile Eileen, bir bebek evlat ediniyor: Richard.")
L("Mart 1945'te Orwell, savaş muhabiri olarak Avrupa'dayken korkunç bir haber alıyor.")
L("Eileen, ameliyat masasında hayatını kaybetmiş. Henüz otuz dokuz yaşında.")
L("Hayvan Çiftliği'nin yayımlandığını göremiyor.", pause=1.0)
MUSIC("triumph")
V("af_first", "in", focus=(0.5, 0.45), zoom=1.3)
CAP("Londra · 17 Ağustos 1945")
L("Savaş biter bitmez, 17 Ağustos 1945'te Hayvan Çiftliği nihayet yayımlanıyor. Ve büyük bir başarı kazanıyor.")
L("Orwell, kırk iki yaşında ilk kez gerçekten ünlü oluyor. Kitabın en ünlü cümlesi, bir sloganın nasıl ters yüz edilebileceğini gösteriyor:")
Q("Bütün hayvanlar eşittir. Ama bazı hayvanlar, ötekilerden daha eşittir.", "Hayvan Çiftliği · 1945",
  voice="narrator_slow", pause=0.8)
V("besto", "in", focus=(0.5, 0.45))
CAP("Hayvan Çiftliği'nin Esperanto baskısı")
L("Peki bu kitabı neden bir masal olarak yazdı? Çünkü herkesin kolayca anlayabileceği, her dile kolayca çevrilebilecek bir hikâye istiyordu.")
V("af_de", "in", focus=(0.5, 0.4), zoom=1.3)
L("Hayvan Çiftliği, siyasi amaçla sanatı, ne yaptığının bilincinde olarak birleştirmeye çalıştığı ilk kitaptı.")

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Avrupa'daki Son Adam", "1946 – 1950")
MUSIC("siberia")
MAP()
L("Hindistan'da başlayan yol; Burma'dan Paris'e, Barselona'dan İskoçya'nın ıssız bir adasına uzanıyor.", pause=2.6)   # rota çizilirken harita ekranda kalsın
V("barnhill", "in", focus=(0.5, 0.5))
CAP("Barnhill · Jura adası, İskoçya")
SFX("wind", gain=0.3)
L("1946'da Orwell, Londra'dan uzaklaşıyor. Jura adasında, ıssız bir çiftlik evi kiralıyor: Barnhill.")
L("Evde ne elektrik var, ne telefon. Yanında küçük oğlu Richard ve kız kardeşi Avril. Burada son romanını yazmaya başlıyor.")
V("corry2", "in", focus=(0.5, 0.6))
CAP("Corryvreckan girdabı")
SFX("waves", gain=0.45)
L("Ağustos 1947'de, küçük bir tekneyle denize açılıyorlar. Akıntı onları dünyanın en tehlikeli girdaplarından birine sürüklüyor: Corryvreckan.")
L("Kıl payı ölümden dönüp ıssız bir adacığa çıkıyorlar. Saatler sonra, geçen balıkçılar onları kurtarıyor.")
V("barnhill_front", "in", focus=(0.5, 0.5))
L("Ama asıl tehlike içeride. Orwell verem olmuş.")
V("typewriter", "in", focus=(0.5, 0.5))
SFX("typewriter", gain=0.5)
L("Yine de yazmayı bırakmıyor. Hiçbir daktilocu adaya gelmeyi kabul etmeyince, romanın tamamını yatağında kendisi daktilo ediyor.")
V("typewriter_keys", "in", focus=(0.5, 0.5))
L("4 Aralık 1948'de bitmiş romanı yayıncısına gönderiyor. Çalışma adı: Avrupa'daki Son Adam.")
MUSIC("karamazov")
V("nef_penguin", "in", focus=(0.5, 0.45))
CAP("Bin Dokuz Yüz Seksen Dört · 1949")
L("8 Haziran 1949'da roman yayımlanıyor. Yeni adıyla: Bin Dokuz Yüz Seksen Dört.")
SFX("clock", gain=0.5)
L("Romanın ilk cümlesi, okuru hemen tedirgin ediyor:")
Q("Nisan ayında, soğuk ve aydınlık bir gündü; saatler on üçü vuruyordu.", "1984 · 1949", voice="narrator_slow", pause=0.8)
V("nef_map", "in", focus=(0.5, 0.5))
CAP("Romanın dünyası: Okyanusya, Avrasya ve Doğu Asya")
L("Okyanusya adlı bir ülke. Her yerde Büyük Birader'in posterleri. Altında tek bir cümle: Büyük Birader seni izliyor.")
V("bb_graffiti", "in", focus=(0.5, 0.45))
L("Evlerdeki tele-ekranlar insanları gözetliyor. Yanlış düşünmek bile suç: düşünce suçu.")
V("bigbrother", "in", focus=(0.5, 0.25), zoom=1.3)
L("Partinin üç sloganı var:")
Q("Savaş barıştır. Özgürlük köleliktir. Cehalet güçtür.", "1984 · 1949", voice="narrator_slow", pause=0.8)
V("senate_tower", "in", focus=(0.5, 0.4))
CAP("Senate House, Londra")
L("Kahramanı Winston Smith, Gerçek Bakanlığı'nda çalışıyor. İşi, eski gazeteleri değiştirip geçmişi Parti'ye göre yeniden yazmak.")
L("Tıpkı Orwell'in İspanya'da gördüğü gibi.")
V("guminer", "in", focus=(0.5, 0.5))
CAP("Sovyet afişi: \"2+2=5\" · 1931")
L("Winston, gizli defterine şunu yazıyor:")
Q("Özgürlük, iki kere ikinin dört ettiğini söyleyebilme özgürlüğüdür. Bu kabul edilirse, gerisi kendiliğinden gelir.", "1984 · 1949",
  voice="narrator_slow", pause=0.8)
V("press1943", "in", focus=(0.5, 0.3), zoom=1.3)
L("Peki Orwell bu kitabı neden böyle yazdı? Çünkü 1984 uzak bir geleceğin hayali değildi. Kendi hayatının toplamıydı: Burma'nın baskısı, İspanya'nın yalanları, savaşın propagandası.")
L("Kitap aynı zamanda bir uyarıydı. Yayımlandığında yaptığı açıklamada, dersin basit olduğunu söylüyor: Bunun olmasına izin vermeyin. Bu size bağlı.")

# ---------------------------------------------------------------- SON
MUSIC("death")
V("ucl", "in", focus=(0.5, 0.5))
CAP("University College Hastanesi'nin eski binası, Londra")
L("Ama Orwell, kitabının yarattığı etkiyi göremiyor. Hastalığı hızla ilerliyor.")
L("Ekim 1949'da, hastane odasında Sonia Brownell ile evleniyor. İsviçre'deki bir sanatoryuma gitmeye hazırlanıyor.")
L("Ama 21 Ocak 1950 gecesi, ciğerlerinde bir damar patlıyor.")
SFX("bell", gain=0.45)
L("George Orwell, kırk altı yaşında hayatını kaybediyor. 1984 yayımlanalı henüz yedi ay olmuştu.")
V("sutton_church", "in", focus=(0.5, 0.5))
CAP("Sutton Courtenay, Oxfordshire")
L("Küçük bir köy kilisesinin bahçesine gömülüyor. Mezar taşında dünyaca bilinen adı değil, asıl adı yazıyor:")
V("grave2", "in", focus=(0.5, 0.4))
Q("Bu mezarda Eric Arthur Blair yatıyor.", "Mezar taşı · Sutton Courtenay", voice="narrator_slow", pause=1.0)

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("orwell_plaza", "in", focus=(0.4, 0.4))
CAP("Barselona · George Orwell Meydanı")
L("Orwell'in ölümünden sonra romanının kelimeleri gündelik dile yerleşiyor: Büyük Birader, düşünce polisi, çiftdüşün, Oda 101.")
V("bookshop_1984", "in", focus=(0.5, 0.45))
L("Ocak 2017'de, Amerika'da bir yetkilinin alternatif gerçekler sözünün ardından, 1984 yeniden en çok satanlar listesinin zirvesine çıkıyor. Yayımlanmasından neredeyse yetmiş yıl sonra.")
V("statue", "in", focus=(0.5, 0.35))
CAP("BBC binasının önündeki Orwell heykeli · 2017")
L("Aynı yıl Londra'da, BBC binasının önüne heykeli dikiliyor. Arkasındaki duvarda, onun bir cümlesi yazıyor:")
Q("Özgürlük bir anlam taşıyorsa, o da insanlara duymak istemediklerini söyleme hakkıdır.", "Basın Özgürlüğü · 1945", pause=1.6)
END()
L("Siz Orwell'in hangi kitabını okudunuz? Yorumlarda bize yazın. Yeni belgeseller için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "GEORGE ORWELL", "subtitle": "Gerçeğin Peşinde", "years": "1903 – 1950", "image": "press1943"}
END = {"name": "GEORGE ORWELL", "years": "1903 – 1950"}
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
NARRATOR_RATE = "+6%"
CROP = {}

# William yabancı isimleri kendi dillerinde okur. Buraya yalnızca okunuş düzeltmeleri girer;
# ekrandaki ve altyazıdaki yazım değişmez.
# Foreign names keep the plain capital I in uppercase captions/titles (ERIC, not ERİC).
LATIN_CAPS = ["Eric", "Eileen", "Blair", "Barnhill", "Churchill", "Continental", "Eliot", "Motihari",
              "Oxfordshire", "University", "Wigan", "Ryōkai", "Ōhashi", "Avril", "Moulmein", "Richard"]
PRONOUNCE = {
    # sloganlar ayrı cümleler olarak okununca "Cehalet güçtür" İngilizceye kayıyor; tek cümle gibi okunsun
    "Savaş barıştır. Özgürlük köleliktir. Cehalet güçtür.": "Savaş barıştır, özgürlük köleliktir, cehalet güçtür.",
}

MAP = {
    "title": "Motihari'den Jura'ya · 1903 – 1950",
    "footer": "",
    "route": [("Motihari", 84.92, 26.65), ("Mandalay", 96.08, 21.97, "below"), ("Paris", 2.35, 48.86),
              ("Barselona", 2.17, 41.39, "below"), ("Jura", -5.95, 55.95, "right")],
    "texts": [("Hindistan", 77, 20), ("Akdeniz", 18, 35), ("Avrupa", 18, 52)],
    "proj": {"lon0": -12.0, "lat0": 61.0, "x0": 170, "y0": 215, "scale": 13.0, "kx": 1.0},
    "grid": {"lon": (-10, 100, 20), "lat": (20, 60, 10)},
    "curve": -0.08,
}

THUMB = {"image": "press1943", "crop": (0.0, 0.04, 0.88), "max_w": 780, "line1": "GEORGE ORWELL",
         "line2": ["KURŞUNDAN", "1984'E"], "tagline": "Hayvan Çiftliği ve 1984'ü neden böyle yazdı?"}

YOUTUBE = {
    "title": "George Orwell: 1984 ve Hayvan Çiftliği'ni Neden Yazdı? | Hayatı (Belgesel)",
    "intro": [
        "20 Mayıs 1937 sabahı İspanya'daki Huesca cephesinde bir keskin nişancının kurşunu, uzun boylu bir İngiliz "
        "gönüllünün boğazını delip geçti. Adam ölmedi; ama İspanya'da gördüğü yalanlar onu dünyanın en ünlü iki romanına "
        "götürdü. O adam George Orwell'di.",
        "Hindistan'da doğan Eric Blair'in Burma'da sömürge polisliğinden Paris'te bulaşıkçılığa, Wigan'ın maden "
        "ocaklarından İspanya'nın siperlerine, BBC'deki propaganda yıllarından Jura adasındaki son günlerine uzanan "
        "hayatı. Her bölümde aynı soru: Hayvan Çiftliği'ni ve 1984'ü neden böyle yazdı?",
    ],
    "opening": "Giriş: Huesca cephesi, 20 Mayıs 1937",
    "closing": "Kapanış: Orwell'in mirası",
    "closing_cue": "finale",
    "question": "Siz Orwell'in hangi kitabını okudunuz? Yorumlarda yazın.",
    "hashtags": "#GeorgeOrwell #Belgesel #1984 #HayvanÇiftliği #Edebiyat #Biyografi #İngilizEdebiyatı",
    "tags": ["George Orwell", "George Orwell hayatı", "George Orwell belgesel", "1984", "Bin Dokuz Yüz Seksen Dört",
             "Hayvan Çiftliği", "Büyük Birader", "Katalonya'ya Selam", "Paris ve Londra'da Beş Parasız",
             "Burma Günleri", "Bir Fili Vurmak", "Neden Yazıyorum", "George Orwell sözleri", "distopya",
             "İngiliz edebiyatı", "edebiyat belgeseli", "biyografi", "yazarım kimdir"],
    "file": "orwell",
}

SHORTS = [
    {"id": "kursun", "lines": (0, 7), "hook": "Boğazından *vurulan* yazar",
     "title": "Boğazından vuruldu, 1984'ü yazdı 🎯 | George Orwell",
     "desc": "20 Mayıs 1937'de İspanya'daki Huesca cephesinde bir keskin nişancı, George Orwell'i boğazından vurdu.",
     "tags": ["#GeorgeOrwell", "#1984", "#edebiyat"]},
    {"id": "fil", "lines": (21, 26), "hook": "Orwell neden *fili* vurdu?",
     "title": "Kalabalık izliyordu, fili vurdu… | George Orwell",
     "desc": "Burma'da sömürge polisiyken yaşadığını anlattığı olay: Bir Fili Vurmak.",
     "tags": ["#GeorgeOrwell", "#BirFiliVurmak", "#edebiyat"]},
    {"id": "oda101", "lines": (59, 65), "hook": "*Oda 101* gerçekten vardı mı?",
     "title": "1984'teki Oda 101 ve Gerçek Bakanlığı nereden geldi? | George Orwell",
     "desc": "Orwell BBC'de propaganda yayınları hazırladı; Eileen ise Enformasyon Bakanlığı'nın sansür dairesinde çalıştı.",
     "tags": ["#GeorgeOrwell", "#1984", "#kitap"]},
    {"id": "jura", "lines": (83, 89), "hook": "1984'ü *ölüm döşeğinde* yazdı",
     "title": "Verem, girdap ve 1984: Orwell'in son romanı 🌊 | George Orwell",
     "desc": "Orwell 1984'ü İskoçya'nın Jura adasında, veremle boğuşurken yazdı ve kendisi daktilo etti.",
     "tags": ["#GeorgeOrwell", "#1984", "#kitap"]},
]

NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"  # ana anlatıcı
PRONOUNCE_WITH_MULTILINGUAL = True
