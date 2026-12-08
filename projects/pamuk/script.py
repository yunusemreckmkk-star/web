# -*- coding: utf-8 -*-
"""Orhan Pamuk belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py).

Anlatım ilkesi: her bölüm, hayatındaki bir sahneyi bir kitaba bağlar ("Bu kitabı neden böyle yazdı?").
Alıntılar yalnızca doğrulanmış metinlerden; röportaj sözleri dolaylı anlatımla verilir.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ (kanca)
MUSIC("tension")
SIL(0.6)
V("sisli", "in", focus=(0.5, 0.5))
CAP("Şişli, İstanbul")
L("16 Aralık 2005. İstanbul, Şişli. Adliyenin önünde kalabalık bir grup bekliyor.")
L("Bugün bir romancı, sanık olarak hâkim karşısına çıkacak.")
V("pamuk_2007", "in", focus=(0.45, 0.35))
L("Dava konusu suç, Türklüğü aşağılamak. İstenen ceza, üç yıla kadar hapis.")
V("sisli", "in", focus=(0.35, 0.6), zoom=1.45)
L("Salon, yabancı gazeteciler ve gözlemcilerle dolu. Ama duruşma birkaç dakika içinde erteleniyor.")
L("Yazar dışarı çıkarken bir grup bağırıyor: Hain! Ardından arabasına yumurta atılıyor. Polis onu kalabalığın arasından geçirerek çıkarıyor.")
MUSIC("reveal")
V("borshuset", "in", focus=(0.5, 0.5))
CAP("İsveç Akademisi · Stockholm")
L("Bundan on ay sonra, 12 Ekim 2006'da, aynı yazara dünyanın en saygın edebiyat ödülü veriliyor: Nobel.")
L("Türkiye tarihindeki ilk Nobel ödülü.")
V("pamuk_nyc", "in", focus=(0.5, 0.35))
L("Bir yanda hain diye yuhalanan bir adam. Öbür yanda, ülkesine ilk Nobel'i kazandıran bir yazar.")
L("Bu adamın adı Orhan Pamuk.")
L("Peki Pamuk kitaplarını neden böyle yazdı? Cevap, hayatı boyunca kopmadığı bir şehirde saklı: İstanbul.", pause=0.6)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Nişantaşı", "1952 – 1974")
MUSIC("childhood")
V("tesvikiye", "right")
CAP("Teşvikiye Camii · Nişantaşı, İstanbul")
L("7 Haziran 1952. İstanbul'un en varlıklı semtlerinden biri: Nişantaşı.")
L("Orhan, kalabalık ve zengin bir ailenin çocuğu. Ailenin servetini, demiryolu inşaatlarından para kazanan dedesi yapmış.")
L("Babası ve amcası ise bu servetin büyük kısmını kaybediyor.")
L("Geniş aile, kendi adını taşıyan bir apartmanda yaşıyor: Pamuk Apartmanı.")
V("monti2", "in", focus=(0.5, 0.5))
CAP("İstanbul, 1962 · Paolo Monti")
L("Orhan bu sokaklarda büyüyor. Yarım asır sonra şöyle yazacak:")
Q("Doğduğum günden itibaren, yaşadığım evleri, sokakları, mahalleleri hiç terketmedim.",
  "İstanbul: Hatıralar ve Şehir · 2003", voice="narrator_slow", pause=0.8)
V("monti8", "in", focus=(0.5, 0.55))
CAP("İstanbul, 1962 · Paolo Monti")
L("Çocukluğunun İstanbul'u siyah beyaz bir şehir. Eski konaklar, sisli vapurlar, yıkılmış bir imparatorluğun yorgun hatıraları.")
V("karakoy_old", "in", focus=(0.5, 0.5))
CAP("Karaköy, 1958 dolayları · Foto Işın")
L("Pamuk bu duyguya bir ad verecek: hüzün. Bütün bir şehrin paylaştığı ortak bir melankoli.")
V("robert_college", "right")
CAP("Robert Kolej · İstanbul")
L("Ama küçük Orhan'ın aklında yazarlık yok. Yedi yaşından yirmi iki yaşına kadar tek bir hayali var: ressam olmak.")
L("Robert Kolej'i bitiriyor ve İstanbul Teknik Üniversitesi'nde mimarlık okumaya başlıyor.")
V("taskisla", "in", focus=(0.5, 0.5))
CAP("Taşkışla · İTÜ Mimarlık Fakültesi")
L("Üç yıl sonra okulu bırakıyor. Resmi de.")
L("Yirmi iki yaşında kararını vermişti: Ressam olmayacak, yazar olacak. Yıllar sonra bu kararı, içindeki ressamı öldürmek diye anlatacak.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Kapalı Oda", "1974 – 1983")
MUSIC("dark")
V("pamuk_2009b", "in", focus=(0.5, 0.3))
L("Ve kendini bir odaya kapatıyor.")
L("Yirmi iki yaşından otuz yaşına kadar annesiyle birlikte yaşıyor. Günlerini masasının başında, okuyarak ve yazarak geçiriyor.")
L("Yıllar sonra o dönemi anlatırken, kendini sekiz yıl boyunca odasına kilitlediğini söyleyecek.")
V("museum_c6", "in", focus=(0.35, 0.5))
CAP("Pamuk'un el yazması defterleri · Masumiyet Müzesi")
L("Her şeyi elle, kareli bir deftere yazıyor.")
L("Sonunda ilk romanını bitiriyor: Nişantaşı'nda yaşayan varlıklı bir ailenin, üç kuşak boyunca süren hikâyesi.")
V("tokatliyan", "in", focus=(0.5, 0.5))
CAP("Pera'da Tokatlıyan Oteli · 1900'lerin başından bir kartpostal")
L("1979'da roman, daha kitap olarak basılmadan bir ödül kazanıyor: Milliyet Roman Yarışması. Ödülü, Mehmet Eroğlu ile paylaşıyor.")
L("Ama roman ancak 1982'de yayımlanabiliyor. Adı: Cevdet Bey ve Oğulları.")
L("Aynı yıl, tarihçi Aylin Türegün ile evleniyor.")
V("fishermen", "in", focus=(0.5, 0.45))
L("Bir yıl sonra ikinci romanı geliyor: Sessiz Ev.")
L("Roman, Temmuz 1980'de, deniz kenarındaki eski bir evde geçiyor. Yani 12 Eylül darbesinden kısa bir süre önce.")
L("Evde yaşlı bir büyükanne var, onu ziyarete gelen üç torunu. Dışarıda ise ülkeyi saran siyasi şiddet.")
V("ferries_old", "in", focus=(0.5, 0.5))
CAP("Boğaziçi · eski bir fotoğraf")
L("Peki bu kitapları neden böyle yazdı? Çünkü genç Pamuk, en iyi bildiği yerden başladı: büyük ailelerden, eski evlerden ve o evlerin penceresinden görünen bir ülkeden.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Başka Biri Olmak", "1985 – 1994")
MUSIC("exile")
V("surname_ships", "in", focus=(0.5, 0.5))
CAP("Surname-i Hümayun'dan bir minyatür · 1580'ler")
L("1985. Pamuk bu kez geçmişe, on yedinci yüzyılın İstanbul'una gidiyor.")
L("Beyaz Kale'de, Osmanlılara esir düşen genç bir Venedikli ile onu yanına alan Hoca'nın hikâyesini anlatıyor.")
L("İki adam birbirine tıpatıp benziyor. Zamanla kimin kim olduğu bile belirsizleşiyor.")
L("Doğu ile Batı, efendi ile köle, ben ile öteki, birbirine karışıyor.")
V("butler", "in", focus=(0.5, 0.5))
CAP("Butler Kütüphanesi · Columbia Üniversitesi, New York")
L("Aynı yıl Pamuk Amerika'ya gidiyor. Eşi Columbia Üniversitesi'nde lisansüstü eğitim görürken, o da üniversitede misafir araştırmacı oluyor.")
L("Bütün gününü kütüphanede geçiriyor. Ve İstanbul'dan binlerce kilometre uzakta, bir İstanbul romanı yazmaya başlıyor: Kara Kitap.")
V("ist_snow2", "in", focus=(0.5, 0.5))
CAP("Karlı bir günde İstanbul")
FX("snow", True)
L("Kara Kitap'ta avukat Galip, bir kış günü karısı Rüya'nın evi terk ettiğini öğreniyor.")
L("Aynı günlerde Rüya'nın üvey ağabeyi, ünlü köşe yazarı Celâl de ortadan kayboluyor.")
V("ist_snow3", "in", focus=(0.5, 0.5))
L("Galip ikisini de İstanbul sokaklarında aramaya başlıyor. Sonunda Celâl'in evine yerleşiyor ve onun yerine köşe yazıları yazıyor.")
L("Galip yavaş yavaş Celâl'e dönüşüyor.")
FX("snow", False)
L("Beyaz Kale'deki soru yeniden karşımızda: İnsan, başka biri olabilir mi?")
V("pamuk_nyc2", "in", focus=(0.5, 0.35))
L("Kara Kitap 1990'da yayımlanıyor. Bir yıl sonra Pamuk'un bir kızı dünyaya geliyor. Kızına, romandaki kahramanın adını veriyor: Rüya.")
L("Aynı yıl New York Times'ta çıkan bir eleştiri, Pamuk'u şöyle selamlıyor: Doğuda yeni bir yıldız doğdu.")
V("otogar2", "in", focus=(0.5, 0.5))
CAP("Ankara Otogarı")
L("1994'te çıkan Yeni Hayat ise şu cümleyle açılıyor:")
Q("Bir gün bir kitap okudum ve bütün hayatım değişti.", "Yeni Hayat · 1994", voice="narrator_slow", pause=0.8)
L("Kahramanı Osman, genç bir mühendislik öğrencisi. Okuduğu esrarengiz bir kitabın vaat ettiği yeni hayatı aramak için, gece otobüsleriyle Anadolu'yu dolaşmaya başlıyor.")
L("Yeni Hayat, Türkiye'de o güne kadar en hızlı satan kitap oluyor.")
V("pamuk_books", "in", focus=(0.5, 0.5))
L("Peki bu kitapları neden böyle yazdı? Belki de şu yüzden: Sekiz yılını bir odada okuyarak ve yazarak geçiren bir adam, bir kitabın insanın hayatını nasıl değiştirebileceğini herkesten iyi biliyordu.")

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "Nakkaşlar", "1994 – 1998")
MUSIC("gazel")
V("surname_parade", "in", focus=(0.5, 0.5))
CAP("Surname-i Hümayun'dan bir minyatür · 1580'ler")
L("Şimdi doksanların ortasındayız. Pamuk, gençliğinde vazgeçtiği tutkuya dönmek istiyor: resme.")
L("Önce çağdaş bir ressamı anlatan bir roman düşünüyor. Sonra fikrini değiştiriyor ve dört yüz yıl geriye, Osmanlı nakkaşlarına gidiyor.")
V("hunername_map", "in", focus=(0.5, 0.5))
CAP("Hünername'den İstanbul · 1580'ler")
L("Yıl 1591. Padişah, gizli bir kitap hazırlatıyor. Kitabın resimleri, Venedikli ustaların tarzında yapılacak.")
V("bellini", "in", focus=(0.5, 0.35))
CAP("Gentile Bellini · Fatih Sultan Mehmet portresi, 1480")
L("Bu tehlikeli bir fikir. Nakkaşlar dünyayı Allah'ın gördüğü gibi resmetmeye alışkın. Frenk usulü portre ise tek bir insanı alıp resmin merkezine koyuyor.")
V("nakkaslar", "in", focus=(0.5, 0.5))
CAP("Çalışan nakkaşlar · Osmanlı minyatürü")
L("Ve kitap üzerinde çalışan nakkaşlardan biri öldürülüp bir kuyuya atılıyor. Roman, onun sesiyle açılıyor:")
Q("Şimdi bir ölüyüm ben, bir ceset, bir kuyunun dibinde.", "Benim Adım Kırmızı · 1998", voice="narrator_slow", pause=0.8)
V("surname_fireworks", "in", focus=(0.5, 0.5))
L("Her bölümü başka biri anlatıyor: katil, nakkaşlar, âşıklar, bir ağaç, bir at, hatta kırmızı renk.")
V("hunername", "in", focus=(0.5, 0.4))
CAP("Hünername'den bir minyatür · 1580'ler")
L("Benim Adım Kırmızı, Pamuk'u dünya çapında bir yazar yapıyor. 2003'te, dünyanın en yüksek para ödüllü edebiyat ödüllerinden biri olan Dublin IMPAC Ödülü'nü kazanıyor.")
V("bellini_scribe", "in", focus=(0.5, 0.4))
CAP("Gentile Bellini'ye atfedilen Oturan Kâtip · 1479-81")
L("Peki bu kitabı neden böyle yazdı? Çünkü romandaki nakkaşlar, bir bakıma Pamuk'un kendisiydi. İçindeki ressamı öldürdüğünü söyleyen adam, onu bir romanda yeniden yaşatıyordu.")
V("pamuk_2007", "in", focus=(0.5, 0.3), zoom=1.3)
L("1998'de devlet, ona Devlet Sanatçısı unvanını vermek istiyor. Pamuk bu unvanı reddediyor.")
L("Gerekçesini açıkça söylüyor: yazarların hapse atılması, Kürt sorununun yalnızca zorla çözülmeye çalışılması ve dar görüşlü milliyetçilik.")
L("Bu sözler, ileride başına geleceklerin habercisi olacak.")

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Kar", "1999 – 2003")
MUSIC("siberia")
V("kars_kale", "in", focus=(0.5, 0.45))
CAP("Kars")
FX("snow", True)
SFX("wind", gain=0.35)
L("Türkiye'nin kuzeydoğu ucunda, Ermenistan sınırına yakın bir şehir: Kars.")
V("kars_fethiye_ext", "in", focus=(0.5, 0.45))
CAP("Fethiye Camii · Kars")
L("Pamuk'un yeni romanı burada geçiyor. Adı bile bir kelime oyunu: Kar.")
V("kars_villa", "in", focus=(0.5, 0.5))
CAP("Kars'ta Baltık mimarisiyle yapılmış eski bir konak")
L("Kahramanı Ka, Frankfurt'ta on iki yıl siyasi sürgün olarak yaşamış bir şair. Kars'a, intihar eden genç kızların hikâyesini araştırmak için geliyor.")
L("Sonra kar yağmaya başlıyor. Yollar kapanıyor ve şehir, dünyadan kopuyor.")
V("kars_fethiye_ext2", "in", focus=(0.5, 0.5))
L("O kapalı şehirde laikler ile dindarlar, askerler ile İslamcılar, Türkler ile Kürtler karşı karşıya geliyor.")
L("Pamuk Kar'ı, ilk ve son siyasi romanı olarak tanımlıyor. Kitap 2002'de yayımlanıyor.")
L("Peki bu kitabı neden böyle yazdı? Çünkü ülkesini bölen bütün gerilimleri tek bir yere, karla kapanmış küçük bir şehre sığdırmak istiyordu.")
FX("snow", False)
V("ferries_old2", "in", focus=(0.5, 0.5))
CAP("Haliç ve Süleymaniye · eski bir fotoğraf")
L("Bir yıl sonra bu kez kendi hayatını yazıyor: İstanbul: Hatıralar ve Şehir.")
L("Çocukluğunu, ailesini ve şehrin hüznünü, eski siyah beyaz fotoğraflarla birlikte anlatıyor.")

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Babamın Bavulu", "2005 – 2006")
MUSIC("arrest")
V("pamuk_2019", "in", focus=(0.45, 0.35))
L("Şubat 2005. İsviçre'de yayımlanan bir dergide, Pamuk'la yapılmış bir röportaj çıkıyor.")
L("Pamuk röportajda, bu topraklarda otuz bin Kürt'ün ve bir milyon Ermeni'nin öldürüldüğünü, bunu kendisinden başka kimsenin konuşmaya cesaret edemediğini söylüyor.")
L("Sözleri Türkiye'de büyük tepki topluyor. Bazı gazeteler onu hain ilan ediyor. Ölüm tehditleri alıyor.")
L("Ve hakkında dava açılıyor.")
V("paulskirche", "in", focus=(0.5, 0.5))
CAP("Paulskirche · Frankfurt")
L("Ekim 2005'te Frankfurt'taki tarihi Paulskirche'de, Alman Kitapçılar Birliği'nin Barış Ödülü'nü alıyor.")
V("sisli", "in", focus=(0.6, 0.55), zoom=1.3)
L("İki ay sonra ise Şişli'de, sanık sandalyesinde.")
V("pamuk_2007", "in", focus=(0.45, 0.35), zoom=1.3)
L("Dava uluslararası bir meseleye dönüşüyor. Türkiye'nin Avrupa Birliği ile üyelik müzakereleri yeni başlamış. Bütün gözler bu duruşmada.")
L("23 Ocak 2006'da dava düşüyor. Adalet Bakanlığı, davaya izin verme yetkisi olmadığını açıklıyor.")
MUSIC("triumph")
V("borshuset", "in", focus=(0.5, 0.45), zoom=1.3)
CAP("İsveç Akademisi · Stockholm")
SFX("applause", gain=0.4)
L("12 Ekim 2006. İsveç Akademisi, Nobel Edebiyat Ödülü'nün sahibini açıklıyor: Orhan Pamuk.")
L("Gerekçede onun edebiyatı tek cümleyle özetleniyor: Doğduğu şehrin melankolik ruhunu ararken, kültürlerin çatışması ve iç içe geçmesi için yeni simgeler keşfetti.")
V("nobel_medal", "in", focus=(0.5, 0.5))
CAP("Nobel Edebiyat Ödülü madalyası")
L("Pamuk elli dört yaşında. Nobel kazanan ilk Türk.")
V("konserthuset", "in", focus=(0.5, 0.5))
CAP("Stockholm Konser Salonu · Nobel ödüllerinin verildiği tören salonu")
L("Ödülünü Aralık'ta, Stockholm Konser Salonu'ndaki törende, İsveç Kralı'nın elinden alacak.")
MUSIC("grief")
V("borshuset", "in", focus=(0.5, 0.4), zoom=1.5)
CAP("İsveç Akademisi · Stockholm")
L("Ondan üç gün önce, 7 Aralık'ta, İsveç Akademisi'nde Nobel konuşmasını yapıyor. Türkçe. Konuşmanın adı: Babamın Bavulu.")
Q("Ölümünden iki yıl önce babam kendi yazıları, el yazmaları ve defterleriyle dolu küçük bir bavul verdi bana.",
  "Babamın Bavulu · Nobel konuşması, 2006", voice="narrator_slow", pause=0.8)
V("pamuk_tbilisi", "in", focus=(0.5, 0.4))
L("Babası Gündüz Pamuk, gençliğinde şair olmak istemiş, Paul Valéry'yi Türkçeye çevirmiş. Ama yoksul bir ülkede şiirle geçinmenin zorluğunu göze almamış.")
L("Pamuk, bavulu açmaya uzun süre cesaret edemediğini anlatıyor. Çünkü içinden ne çıkacağından korkuyor:")
Q("Babamın bavulundan gerçek, büyük bir edebiyat çıkarsa babamın içinde bir bambaşka adam olduğunu kabul etmem gerekecekti.",
  "Babamın Bavulu · 2006", voice="narrator_slow", pause=0.8)
V("museum_c6", "in", focus=(0.3, 0.62), zoom=1.5)
L("Konuşmasında yazarı, bir odaya kapanıp yıllarca sabırla, kendi içine dönerek çalışan biri olarak anlatıyor.")
L("Tıpkı yirmi iki yaşındaki Orhan gibi.")

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Masumiyet", "2007 – 2014")
MUSIC("dark")
V("dink_funeral", "in", focus=(0.5, 0.5))
CAP("Hrant Dink'in cenaze töreni · İstanbul, 23 Ocak 2007")
L("Ama Nobel, Pamuk'u korumaya yetmiyor.")
L("19 Ocak 2007'de gazeteci Hrant Dink, İstanbul'da gazetesinin önünde vurularak öldürülüyor.")
L("Cinayeti azmettirmekten yargılanacak Yasin Hayal, adliyeye götürülürken bağırıyor: Orhan Pamuk akıllı olsun.")
L("Yazara koruma veriliyor. İki hafta sonra ülkeden ayrılıp New York'a, Columbia Üniversitesi'ne gidiyor.")
MUSIC("love")
V("museum", "up")
CAP("Masumiyet Müzesi · Çukurcuma, İstanbul")
L("2008'de yeni romanı çıkıyor: Masumiyet Müzesi. İlk cümlesi şöyle:")
Q("Hayatımın en mutlu anıymış, bilmiyordum.", "Masumiyet Müzesi · 2008", voice="narrator_slow", pause=0.8)
V("museum2", "in", focus=(0.5, 0.5))
L("Yıl 1975. Nişantaşı'nın zengin ailelerinden birinin oğlu olan Kemal, uzaktan akrabası, yoksul ve genç Füsun'a âşık oluyor.")
V("museum_c15", "in", focus=(0.5, 0.5))
L("Onu kaybedince, Füsun'a ait ne varsa biriktirmeye başlıyor. Kaybettiği bir küpeden, içtiği sigaraların izmaritlerine kadar.")
V("museum4", "in", focus=(0.5, 0.45))
L("Tam dört bin iki yüz on üç sigara izmariti.")
V("museum_c20", "in", focus=(0.5, 0.5))
L("Ve bütün bu eşyalarla bir müze kurmak istiyor.")
V("museum3", "in", focus=(0.5, 0.5))
L("Pamuk bu müzeyi gerçekten kuruyor. Romanı yazarken bir yandan da Çukurcuma'da eski bir ev satın alıyor, yıllarca eşya topluyor.")
V("cukurcuma", "in", focus=(0.5, 0.55))
CAP("Çukurcuma Caddesi · İstanbul")
L("Masumiyet Müzesi, Nisan 2012'de kapılarını açıyor. Romanın içinde basılı bir bilet var. Okurlar bu biletle müzeye ücretsiz girebiliyor.")
L("İki yıl sonra müze, Avrupa'da Yılın Müzesi seçiliyor.")
V("museum", "in", focus=(0.5, 0.35), zoom=1.3)
L("Peki bu romanı neden böyle yazdı? Çünkü Pamuk'a göre büyük müzeler devletlerin hikâyesini anlatıyordu. Oysa asıl anlatılması gereken, sıradan insanların hikâyesiydi.")
V("boza", "in", focus=(0.5, 0.5))
CAP("Vefa Bozacısı · İstanbul")
L("2014'te çıkan Kafamda Bir Tuhaflık'ın kahramanı ise Nişantaşı'ndan değil. Köyünden İstanbul'a gelip sokak sokak boza satan Mevlut.")
V("gecekondu", "in", focus=(0.5, 0.5))
CAP("İstanbul'da bir gecekondu sokağı")
L("Pamuk, kenar mahallelerden büyüyen İstanbul'u bu kez onun gözünden anlatıyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("pamuk_paris", "in", focus=(0.5, 0.4))
CAP("Paris Kitap Fuarı · 2019")
L("Orhan Pamuk'un kitapları bugün altmıştan fazla dile çevrilmiş durumda. Ve yazmaya devam ediyor.")
V("pamuk_2009", "in", focus=(0.5, 0.3))
L("Bir zamanlar hain diye yuhalandığı ülkede, en çok okunan yazarlardan biri olmayı sürdürüyor.")
V("cihangir", "in", focus=(0.5, 0.5))
L("2016'da Adana'da okurlarıyla buluştuğunda, neden yazdığını şöyle anlatıyor:")
Q("Bir türlü mutlu olamadığım için yazıyorum, demek ki mutlu olmak için yazıyorum.", "Orhan Pamuk · Adana, 2016",
  voice="narrator_slow", pause=0.8)
V("museum_cc0", "in", focus=(0.5, 0.5))
L("Mutlu olamadığı için yazan bu adam, en ünlü kahramanlarından birine son sözü şöyle söyletmişti:")
Q("Herkes bilsin, çok mutlu bir hayat yaşadım.", "Masumiyet Müzesi · 2008", pause=1.6)
END()
L("Siz Orhan Pamuk'un hangi kitabını okudunuz? Yorumlarda bize yazın. Yeni belgeseller için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "ORHAN PAMUK", "subtitle": "Bir Şehrin Hüznü", "years": "1952 –", "image": "pamuk_nyc"}
END = {"name": "ORHAN PAMUK", "years": "1952 –"}
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
NARRATOR_RATE = "+6%"
CROP = {}

# William yabancı isimleri kendi dillerinde okur. Buraya yalnızca okunuş düzeltmeleri girer;
# ekrandaki ve altyazıdaki yazım değişmez.
# Foreign names keep the plain capital I in uppercase captions/titles (BELLINI, not BELLİNİ).
LATIN_CAPS = ["Bellini", "Gentile", "Butler", "Columbia", "Paulskirche", "Dublin", "Times", "Valéry", "Paul",
              "Monti", "Pera"]
PRONOUNCE = {}

THUMB = {"image": "pamuk_2009b", "crop": (0.0, 0.03, 0.94), "max_w": 700, "line1": "ORHAN PAMUK",
         "line2": ["MAHKEMEDEN", "NOBEL'E"], "tagline": "Kitaplarını neden böyle yazdı?"}

YOUTUBE = {
    "title": "Orhan Pamuk: Mahkemeden Nobel'e | Kitaplarını Neden Böyle Yazdı? (Belgesel)",
    "intro": [
        "16 Aralık 2005'te İstanbul Şişli'de bir romancı, Türklüğü aşağılamak suçlamasıyla hâkim karşısına çıktı. "
        "Dışarıda hain diye bağırıldı, aracına yumurta atıldı. On ay sonra aynı yazar, Türkiye'nin ilk Nobel ödülünü "
        "kazandı. O yazar Orhan Pamuk'tu.",
        "Nişantaşı'ndaki Pamuk Apartmanı'ndan Columbia'daki kütüphaneye, Kars'ın karından Stockholm'deki Nobel "
        "kürsüsüne ve Çukurcuma'daki Masumiyet Müzesi'ne uzanan bir hayat. Her bölümde aynı soru: Pamuk bu kitabı "
        "neden böyle yazdı?",
    ],
    "opening": "Giriş: Şişli'deki duruşma, 16 Aralık 2005",
    "closing": "Kapanış: Neden yazıyor?",
    "closing_cue": "finale",
    "question": "Siz Orhan Pamuk'un hangi kitabını okudunuz? Yorumlarda yazın.",
    "hashtags": "#OrhanPamuk #Belgesel #Nobel #MasumiyetMüzesi #BenimAdımKırmızı #Edebiyat #TürkEdebiyatı",
    "tags": ["Orhan Pamuk", "Orhan Pamuk hayatı", "Orhan Pamuk belgesel", "Nobel Edebiyat Ödülü", "Benim Adım Kırmızı",
             "Masumiyet Müzesi", "Kar", "Kara Kitap", "Beyaz Kale", "Yeni Hayat", "Cevdet Bey ve Oğulları",
             "Sessiz Ev", "İstanbul Hatıralar ve Şehir", "Kafamda Bir Tuhaflık", "Babamın Bavulu",
             "Orhan Pamuk sözleri", "Türk edebiyatı", "edebiyat belgeseli", "biyografi", "yazarım kimdir"],
    "file": "pamuk",
}

SHORTS = [
    {"id": "dava", "lines": (0, 8), "hook": "*Hain* dediler, *Nobel* aldı",
     "title": "Hain diye yuhalandı, 10 ay sonra Nobel aldı ⚖️ | Orhan Pamuk",
     "desc": "16 Aralık 2005'te Orhan Pamuk, Türklüğü aşağılamak suçlamasıyla hâkim karşısına çıktı. On ay sonra Nobel Edebiyat Ödülü'nü kazandı.",
     "tags": ["#OrhanPamuk", "#Nobel", "#edebiyat"]},
    {"id": "oda", "lines": (18, 25), "hook": "8 yıl *odasından* çıkmadı",
     "title": "Ressam olmak istedi, 8 yıl odasına kapandı ✍️ | Orhan Pamuk",
     "desc": "Yedi yaşından yirmi iki yaşına kadar ressam olmak isteyen Orhan Pamuk, mimarlığı bırakıp kendini odasına kapattı.",
     "tags": ["#OrhanPamuk", "#yazar", "#kitap"]},
    {"id": "bavul", "lines": (85, 91), "hook": "Babasının *bavulunda* ne vardı?",
     "title": "Babasının bavulunu açmaya korktu… | Orhan Pamuk'un Nobel konuşması",
     "desc": "Orhan Pamuk, 7 Aralık 2006'daki Nobel konuşmasında babasının ona bıraktığı yazılarla dolu bavulu anlattı.",
     "tags": ["#OrhanPamuk", "#BabamınBavulu", "#Nobel"]},
    {"id": "muze", "lines": (96, 104), "hook": "*4.213* sigara izmariti",
     "title": "Romandaki müzeyi gerçekten kurdu 🏛️ | Orhan Pamuk, Masumiyet Müzesi",
     "desc": "Masumiyet Müzesi'nin kahramanı Kemal, Füsun'a ait her şeyi biriktirdi. Orhan Pamuk bu müzeyi Çukurcuma'da gerçekten kurdu.",
     "tags": ["#OrhanPamuk", "#MasumiyetMüzesi", "#kitap"]},
]

NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"  # ana anlatıcı
PRONOUNCE_WITH_MULTILINGUAL = True
