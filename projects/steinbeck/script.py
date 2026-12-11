# -*- coding: utf-8 -*-
"""John Steinbeck belgeseli: senaryo ve kurgu planı (yardımcılar: tools/beats.py).

Anlatım ilkesi: her bölüm hayatından bir sahneyi bir kitaba bağlar ("Bu kitabı neden böyle yazdı?").
Alıntılar yalnızca doğrulanmış metinlerden (mektuplar, söyleşiler, Nobel konuşması); Türkçeleri bizim çevirimiz.
Kaynağı kesinleşmeyen ayrıntılar (Broadway'e gitmemesi, kitabın yakıldığı yıllar) bilerek dışarıda bırakıldı.
"""
from beats import *  # noqa: F401,F403

# ---------------------------------------------------------------- SOĞUK AÇILIŞ (kanca)
MUSIC("dark")
SIL(0.6)
V("st1962", "in", focus=(0.5, 0.32))
CAP("John Steinbeck · 1962")
L("25 Ekim 1962. New York.")
L("Altmış yaşında bir yazar, gazetecilerin karşısında. O gün haberi almış: Nobel Edebiyat Ödülü'nü kazanmış.")
L("Gazetecilerden biri soruyor: Bu ödülü hak ettiğinizi düşünüyor musunuz?")
Q("Açıkçası, hayır.", "Nobel'in açıklandığı gün · 1962", voice="narrator_slow", pause=0.8)
L("Eleştirmenler de pek farklı düşünmüyor. İsveç'te bir gazete, bu ödülü Akademi'nin en büyük hatalarından biri sayıyor.")
L("New York Times ise yazarın sınırlı yeteneğinin, en iyi kitaplarında bile onuncu sınıf bir felsefeyle sulandırıldığını yazıyor.")
MUSIC("tension")
V("grapes1939", "in", focus=(0.5, 0.45))
SFX("fire")
L("Oysa bu adamın bir romanı, yıllar önce doğduğu kasabada iki kez ateşe verilmişti.")
L("Bir ilçe onu okullarından ve kütüphanelerinden yasaklamıştı. Büyük toprak sahipleri, kitabın yalanlarla dolu olduğunu söylüyordu.")
L("Ama aynı roman, o yıl Amerika'da en çok satan kitap olmuştu.")
MUSIC("reveal")
V("st1939", "in", focus=(0.5, 0.3))
L("Onun adı: John Steinbeck.")
L("Peki bir kitap neden aynı anda hem bu kadar sevilir, hem de bu kadar nefret edilir? Ve Steinbeck bu kitapları neden böyle yazmıştı?", pause=0.6)
TITLE()

# ---------------------------------------------------------------- BÖLÜM I
CH("I", "Salinas Vadisi", "1902 – 1926")
MUSIC("childhood")
V("lettuce", "right")
CAP("Salinas Vadisi · Kaliforniya")
L("Kaliforniya'da, Pasifik kıyısına yakın, bereketli bir vadi: Salinas Vadisi.")
V("birth_house", "in", focus=(0.5, 0.45))
CAP("Steinbeck'in doğduğu ev · Salinas")
L("27 Şubat 1902. Salinas kasabasındaki bu evde bir erkek çocuk dünyaya geliyor: John Steinbeck.")
L("Babası ilçenin saymanı. Annesi Olive Hamilton eski bir öğretmen; okumayı ve yazmayı en az oğlu kadar seviyor.")
V("boys_arthur", "in", focus=(0.5, 0.4))
CAP("Kral Arthur'un hikâyeleri · N. C. Wyeth'in resmi")
L("Küçük John'u en çok büyüleyen kitap, Kral Arthur ve Yuvarlak Masa şövalyelerinin hikâyeleri.")
L("Bu tutku hiç bitmeyecek. Hayatının son yıllarında bile bu hikâyeleri yeniden yazmaya çalışacak.")
V("spreckels2", "right")
CAP("Spreckels şeker pancarı fabrikası · Salinas yakınları, eski bir kartpostal")
L("Yaz tatillerinde yakındaki çiftliklerde çalışıyor. Sonra Spreckels şirketinin şeker pancarı tarlalarında, gezici tarım işçileriyle yan yana.")
L("Orada, bir yerden ötekine iş arayarak dolaşan bu insanların zor hayatını yakından görüyor. İnsan doğasının karanlık yüzünü de.")
V("salinas_main", "left")
CAP("Salinas")
L("Liseyi 1919'da bitiriyor ve Stanford Üniversitesi'ne yazılıyor. Ama okula bir girip bir çıkıyor ve 1925'te diploma almadan ayrılıyor.")
V("msg1925", "in", focus=(0.5, 0.45))
CAP("Madison Square Garden · 1925")
L("Yazar olmak için New York'a gidiyor. Madison Square Garden'ın inşaatında işçi olarak çalışıyor. Sonra bir gazetede muhabirlik yapıyor.")
L("Ama gazeteden kovuluyor. Yazdığı öyküleri de hiçbir yayıncı basmıyor.")
L("Bir yıl sonra eli boş, Kaliforniya'ya geri dönüyor.")

# ---------------------------------------------------------------- BÖLÜM II
CH("II", "Yoksul Yıllar", "1926 – 1935")
MUSIC("exile")
V("tahoe", "right")
CAP("Tahoe Gölü · eski bir kartpostal")
L("Bir süre Tahoe Gölü'nde rehberlik ve bekçilik yapıyor. Orada Carol Henning ile tanışıyor. Ocak 1930'da evleniyorlar.")
L("İlk romanı Altın Kupa 1929'da çıkıyor. Ama yazarak geçinmek hâlâ uzak bir hayal.")
L("Sonra Büyük Buhran geliyor. Steinbeck ile Carol'ın parası tükeniyor.")
V("pg_cottage", "in", focus=(0.5, 0.5))
CAP("Babasının Pacific Grove'daki kulübesi")
L("Pacific Grove'da, babasının küçük kulübesine yerleşiyorlar. Ailesi onlara barınak, yazması için kâğıt ve borç para veriyor. Böylece Steinbeck iş aramadan yazabiliyor.")
V("pg_bridge", "right")
CAP("Pacific Grove kıyısı · eski bir kartpostal")
L("Küçük bir tekneyle balık ve yengeç tutuyor, bahçesinde sebze yetiştiriyor. Bunlar da yetmeyince, devlet yardımı alıyorlar.")
L("Ve nadiren de olsa, yerel bir pazardan domuz pastırması çalıyor.")
L("Ellerindeki yiyeceği her zaman arkadaşlarıyla paylaşıyorlar.")
V("pbl1928", "in", focus=(0.5, 0.5))
CAP("Ed Ricketts'in laboratuvarı · 1928")
L("Monterey'de, 1930'un sonlarında, bir deniz biyoloğuyla tanışıyor: Ed Ricketts.")
V("pbl_int", "in", focus=(0.5, 0.5))
CAP("Laboratuvarın üst katı · Monterey")
L("Ricketts'in laboratuvarı, Steinbeck'in ikinci evi oluyor. Ricketts ona biyoloji ve felsefe hakkında çok şey öğretiyor.")
L("En önemlisi de bir bakış: İnsanları da, gelgit havuzlarındaki canlılar gibi, yargılamadan gözlemlemek.")
V("pg_dunes", "left")
L("Sonunda, 1935'te Yukarı Mahalle yayımlanıyor: Monterey'nin yoksul ama hayattan keyif alan insanlarının hikâyesi.")
L("Kitap çok satıyor. Steinbeck otuz üç yaşında, ilk kez yazarak para kazanıyor.")

# ---------------------------------------------------------------- BÖLÜM III
CH("III", "Konfeti", "1936 – 1937")
MUSIC("hope")
V("setter_old", "in", focus=(0.5, 0.5))
L("Bir yıl sonra Steinbeck yeni bir kitap üzerinde çalışıyor. Kısa bir roman, ama bir tiyatro oyunu gibi sahne sahne kurulmuş.")
L("Bir gece evde köpeğini yalnız bırakıyor: Toby adında, setter cinsi bir yavru.")
L("Ama eve döndüğünde, el yazması defterin yarısı lime lime olmuş.")
Q("Setter yavrum, bir gece yalnız kalınca, kitabımın yaklaşık yarısını konfetiye çevirdi. İki aylık iş, baştan yapılacak. Başka bir kopyası yoktu.",
  "Steinbeck'in bir mektubu · 1936", voice="narrator_slow", pause=0.6)
L("Ama mektubun sonu daha da ilginç:")
Q("Epey kızdım. Ama zavallı ufaklık, belki de eleştirmenlik yapıyordu.",
  "Steinbeck'in bir mektubu · 1936", voice="narrator_slow", pause=0.8)
L("Steinbeck yarım kitabı baştan yazıyor. Romanın ilk adı Olan Bir Şey. Yani kimsenin suçu olmayan bir olay.")
V("burns", "in", focus=(0.5, 0.3))
CAP("Robert Burns")
L("Sonra İskoç şair Robert Burns'ün bir şiirine rastlıyor. Şiirde bir çiftçi, tarlasını sürerken bir farenin yuvasını yıkıyor.")
Q("Farelerin ve insanların en iyi kurulmuş planları, çoğu zaman ters gider.",
  "Robert Burns · Bir Fareye · 1785", voice="narrator_slow", pause=0.6)
L("Kitabın yeni adı bu dizeden geliyor: Fareler ve İnsanlar.")
V("mice1937", "in", focus=(0.5, 0.45))
CAP("Fareler ve İnsanlar'ın ilk baskısı · 1937")
L("Kitap, 1937'de yayımlanıyor. İki gezgin çiftlik işçisinin hikâyesi: Ufak tefek ve zeki George, iri yarı ama aklı bir çocuk kadar olan Lennie.")
L("İkisinin bir hayali var: Bir gün kendilerine ait küçük bir çiftlik. Ama Burns'ün dediği gibi, en iyi kurulmuş planlar bile ters gidiyor.")
V("pea_pickers", "in", focus=(0.5, 0.45))
L("Peki Lennie gerçek miydi? Steinbeck, bir gazeteye verdiği söyleşide şöyle anlatıyor:")
Q("Lennie gerçek bir insandı. Haftalarca yanında çalıştım. O bir kızı öldürmedi. Bir çiftlik ustabaşını öldürdü. Patron arkadaşını kovdu diye öfkelendi ve dirgeni adamın karnına sapladı.",
  "New York Times · 1937", voice="narrator_slow", pause=0.8)
L("Steinbeck'e göre o adam, o sırada Kaliforniya'da bir akıl hastanesinde.")
V("mice_play", "in", focus=(0.5, 0.4))
CAP("Broadway sahnesi · Wallace Ford ve Broderick Crawford")
L("Kitap çok satıyor. Aynı yılın sonunda Broadway'de oyun olarak sahneleniyor. Steinbeck artık herkesin tanıdığı bir yazar.")

# ---------------------------------------------------------------- BÖLÜM IV
CH("IV", "Gazap", "1936 – 1939")
MUSIC("dark")
V("dust_storm", "in", focus=(0.5, 0.5))
SFX("wind")
CAP("Toz fırtınası · Teksas, 1935")
L("Aynı yıllarda, Amerika'nın büyük ovalarında korkunç bir kuraklık yaşanıyor.")
L("Toz fırtınaları, kuruyan tarlaların toprağını havaya kaldırıyor ve güneşi bile örtüyor. Bu felakete Toz Çanağı deniyor.")
V("son_farmer", "in", focus=(0.5, 0.4))
CAP("Oklahoma · 1936")
L("Oklahoma'da, Teksas'ta, Arkansas'ta binlerce çiftçi ailesi toprağını kaybediyor.")
V("blythe", "in", focus=(0.5, 0.45))
CAP("Oklahoma'dan göç eden bir aile · Dorothea Lange, 1936")
L("Eşyalarını eski arabalara yükleyip batıya, Kaliforniya'ya doğru yola çıkıyorlar. Orada iş olduğunu duymuşlar.")
V("migrant_mother", "in", focus=(0.5, 0.35))
CAP("Göçmen Anne · Dorothea Lange, 1936")
L("Ama Kaliforniya'da onları iş değil, açlık bekliyor. Yol kenarlarında, çadırlarda, tenekeden kulübelerde yaşıyorlar.")
L("Kaliforniyalılar onlara küçümseyerek Okie diyor.")
V("weedpatch", "right")
CAP("Kern ilçesinde göçmen aileler")
L("Bir San Francisco gazetesi, 1936'da Steinbeck'ten bu kamplar hakkında bir yazı dizisi istiyor.")
V("tom_collins", "in", focus=(0.5, 0.4))
CAP("Tom Collins, bir göçmen anneyle · Arvin kampı")
L("Kampları tek tek geziyor. Arvin'deki devlet kampının müdürü Tom Collins ona rehberlik ediyor. Kamptaki insanların hikâyelerini, şarkılarını derlediği raporları onunla paylaşıyor.")
L("Ekim 1936'da yedi yazı yayımlanıyor: Hasat Çingeneleri.")
V("aged_woman", "in", focus=(0.5, 0.35))
L("Ama Steinbeck gazete yazılarıyla yetinmiyor. Bu insanların hikâyesini bir romanla anlatmak istiyor. Romana hazırlanırken şöyle yazıyor:")
Q("Bundan sorumlu olan açgözlü alçaklara bir utanç damgası vurmak istiyorum.",
  "Steinbeck'in bir mektubu", voice="narrator_slow", pause=0.7)
L("İlk denemesi, Marul Dağı Meselesi adında öfkeli bir hiciv. Ama Steinbeck altmış bin kelimeyi aşan bu kitabı beğenmiyor. Mayıs 1938'de onu yok ediyor ve sıfırdan başlıyor.")
MUSIC("deadline")
V("blackwing", "in", focus=(0.5, 0.5))
SFX("pen")
L("Mayıs 1938'in sonu. Los Gatos yakınlarındaki evinde, Steinbeck yeni romana başlıyor.")
L("Yaklaşık yüz gün boyunca, neredeyse hiç ara vermeden yazıyor. Bir yandan da bir günlük tutuyor; yorgunluğunu, şüphelerini, korkularını ona döküyor.")
L("Ekim ayının sonunda roman bitiyor.")
L("Adını karısı Carol buluyor: Gazap Üzümleri. Amerikan İç Savaşı'ndan kalma bir marştan, Cumhuriyetin Savaş İlahisi'nden.")
V("okla_refugees", "in", focus=(0.5, 0.5))
CAP("Oklahomalı göçmenler · Dorothea Lange, 1935")
L("Kitabın ithafında iki isim var: Bu kitabı isteyen Carol, ve onu bizzat yaşayan Tom. Yani kamp müdürü Tom Collins.")
V("toward_la", "in", focus=(0.5, 0.5))
CAP("Los Angeles yolunda · Dorothea Lange, 1937")
L("Roman, toprağını kaybedip Oklahoma'dan Kaliforniya'ya göç eden Joad ailesini anlatıyor.")
L("Ama Steinbeck ailenin hikâyesinin arasına kısa, şiir gibi bölümler de yerleştiriyor. Böylece roman tek bir ailenin değil, yollara düşen bütün bir halkın hikâyesine dönüşüyor.")
V("pregnant", "in", focus=(0.5, 0.4))
L("Yayıncısı Pascal Covici ise romanın sonunu okuyunca endişeleniyor.")
L("Romanın son sahnesinde ailenin genç kızı, bebeğini ölü doğuruyor. Sonra açlıktan ölmek üzere olan yabancı bir adamı kendi sütüyle besliyor.")
L("Covici, sonun değiştirilmesini istiyor. Steinbeck reddediyor:")
Q("Üzgünüm, ama sonu değiştiremem. Bir sembol varsa, bu bir sevgi sembolü değil, hayatta kalma sembolü. Göğüs vermenin, bir parça ekmek vermekten daha fazla duygusallığı yok.",
  "Pascal Covici'ye mektup · Ocak 1939", voice="narrator_slow", pause=0.8)
L("Steinbeck'e göre okur rahatlamamalı. Kendi sözleriyle, okurun sinirlerini paramparça etmek için elinden geleni yapmıştı.")

# ---------------------------------------------------------------- BÖLÜM V
CH("V", "Yakılan Kitap", "1939 – 1940")
MUSIC("arrest")
V("grapes1939", "out")
CAP("Gazap Üzümleri'nin ilk baskısı · 1939")
L("Nisan 1939. Gazap Üzümleri yayımlanıyor ve bir bomba gibi patlıyor.")
L("Yılın en çok satan kitabı oluyor. Şubat 1940'a kadar dört yüz otuz bin adet basılıyor.")
V("us99", "right")
CAP("Kern ilçesi · 1939")
L("Ama Kaliforniya'nın büyük toprak sahipleri ve bankacılar öfkeli. Kitabın yalanlarla dolu olduğunu söylüyorlar.")
L("Ağustos 1939'da Kern ilçesi, kitabı okullarından ve halk kütüphanelerinden yasaklıyor. Yasak, Ocak 1941'e kadar sürüyor.")
V("salinas_main", "in", focus=(0.5, 0.5))
SFX("fire")
L("Steinbeck'in doğduğu kasaba Salinas'ta ise kitap iki kez ateşe veriliyor.")
V("st1939b", "in", focus=(0.5, 0.3))
CAP("Gazap Üzümleri üzerine bir dergi yazısı · 1939")
L("Steinbeck'e o kadar çok tehdit geliyor ki, kendini korumak için bir tabanca satın alıyor. Bir mektubunda şöyle yazıyor:")
Q("Büyük toprak sahiplerinin ve bankacıların bana yönelik karalamaları epey kötü. Bu lanet şeyin önü alınmaz gücünden korkuyorum. Tamamen kontrolden çıktı.",
  "Steinbeck'in bir mektubu · 1939", voice="narrator_slow", pause=0.8)
V("eleanor", "in", focus=(0.5, 0.35))
CAP("Eleanor Roosevelt · 1940")
L("Ama kitabı savunanlar da var. Başkanın eşi Eleanor Roosevelt, 1940'ta Kaliforniya'daki işçi kamplarını bizzat geziyor.")
L("Romanın abartılı olup olmadığı sorulduğunda cevabı kısa:")
Q("Gazap Üzümleri'nin abartılı olduğuna hiçbir zaman inanmadım.",
  "Eleanor Roosevelt · 1940", voice="narrator_slow", pause=0.8)
V("grapes_trailer", "in", focus=(0.5, 0.45))
CAP("Gazap Üzümleri · John Ford, 1940")
L("Roman, 1940'ta Henry Fonda'nın başrolüyle sinemaya uyarlanıyor. Aynı yıl Steinbeck, Pulitzer Ödülü'nü kazanıyor.")
L("Kitabı yakılan yazar, artık Amerika'nın en çok konuşulan yazarı.")

# ---------------------------------------------------------------- BÖLÜM VI
CH("VI", "Doc", "1940 – 1948")
MUSIC("hope")
V("western_flyer", "in", focus=(0.5, 0.5))
SFX("waves")
CAP("Western Flyer teknesi · bugün")
L("Mart 1940. Steinbeck, dostu Ricketts ile birlikte küçük bir balıkçı teknesine biniyor ve Kaliforniya Körfezi'ne açılıyor.")
V("route", "in", focus=(0.5, 0.5))
CAP("Cortez Denizi yolculuğunun rotası · 1940")
L("Kıyı kıyı dolaşıp deniz canlıları topluyorlar. Dönüşte birlikte bir kitap yazıyorlar: Cortez Denizi.")
V("st1949", "in", focus=(0.5, 0.3))
L("Ama özel hayatı sarsılıyor. Carol'dan 1943'te boşanıyor ve şarkıcı Gwyn Conger ile evleniyor. İki oğlu oluyor: Thom ve John.")
L("Savaş yıllarında Avrupa'da, bir New York gazetesinin savaş muhabiri olarak çalışıyor.")
V("monterey_cannery", "right")
CAP("Sardalye Sokağı bugün · Monterey")
L("Ama aklı hep Monterey'deki o sokakta: Sardalye konserve fabrikalarının sıralandığı, balık kokan sokakta.")
V("cannery1945", "in", focus=(0.5, 0.45))
CAP("Sardalye Sokağı'nın ilk baskısı · 1945")
L("Savaşın son yılında, 1945'te Sardalye Sokağı yayımlanıyor. Fabrikaların arasında yaşayan serserilerin, yoksulların, kimsenin önemsemediği insanların hikâyesi.")
L("Hepsinin ortasında bir adam var: Doc. Herkesi dinleyen, kimseyi yargılamayan bir deniz biyoloğu.")
V("pbl", "in", focus=(0.5, 0.5))
CAP("Ricketts'in laboratuvarı bugün · Monterey")
L("Doc, Ed Ricketts'in ta kendisi.")
L("Ricketts kitabı okuyunca biraz sinirleniyor. Ama sonunda, kötü niyetle yazılmadığı için eleştirilemeyeceğini söylüyor.")
MUSIC("death")
V("ricketts_rails", "in", focus=(0.5, 0.5))
CAP("Kazanın olduğu yer ve Ricketts anıtı · Monterey")
SFX("train")
L("Mayıs 1948. Ricketts bir akşam işten sonra yemeğe giderken, arabasıyla tren yolundan geçiyor. Bir yolcu treni arabaya çarpıyor.")
L("Ağır yaralanan Ricketts üç gün yaşıyor. Steinbeck haberi alır almaz yola çıkıyor. Ama vardığında, dostu birkaç saat önce ölmüş.")
L("Eve döndüğünde Gwyn boşanmak istiyor. Steinbeck bir yıl boyunca derin bir bunalımda.")

# ---------------------------------------------------------------- BÖLÜM VII
CH("VII", "Oğullarıma", "1949 – 1955")
MUSIC("love")
V("st_elaine", "in", focus=(0.5, 0.35))
CAP("John Steinbeck ve Elaine Scott · 1950")
L("Haziran 1949'da Elaine Scott ile tanışıyor. Aralık 1950'de evleniyorlar. Bu evlilik, ömrünün sonuna kadar sürecek.")
L("Steinbeck artık hayatının kitabını yazmaya hazır.")
V("lettuce2", "right")
CAP("Salinas Vadisi")
L("Ocak 1951'de, Salinas Vadisi'nin ve annesinin ailesi Hamiltonların hikâyesine başlıyor.")
L("Her gün yazmaya başlamadan önce, yayıncısı Pascal Covici'ye bir mektup yazıyor.")
L("Bu mektuplar yıllar sonra kitap olarak yayımlanıyor. İlk mektubunda şöyle diyor:")
Q("Bu kitabı oğullarıma yazmayı seçiyorum.", "Bir Romanın Günlüğü · 1951", voice="narrator_slow", pause=0.6)
L("Oğulları o sırada altı ve dört yaşında. Steinbeck onlara Salinas Vadisi'ni anlatmak istiyor: Renklerini, seslerini, kokularını.")
V("eden1952", "in", focus=(0.5, 0.45))
CAP("Cennetin Doğusu'nun ilk baskısı · 1952")
L("Eylül 1952'de Cennetin Doğusu yayımlanıyor. Romanda Steinbeck'in dedesi Samuel Hamilton bir karakter olarak var. Küçük John Steinbeck bile kısa bir an görünüyor.")
L("Romanın merkezinde, Kutsal Kitap'taki Kabil ile Habil'in hikâyesi var: Babasının sevgisini kazanamayan bir oğul.")
L("Ve tek bir kelime: timshel.")
L("Romanda Lee adlı karakter, bu İbranice kelimeyi şöyle açıklıyor: Yapabilirsin. Yani insan kötülüğe mahkûm değil. Seçebilir.")
L("Steinbeck bu kitap için şöyle diyor:")
Q("Bence daha önce yazdığım her şey, bir bakıma bunun için alıştırmaydı.",
  "Cennetin Doğusu üzerine", voice="narrator_slow", pause=0.6)
V("eden_poster", "in", focus=(0.5, 0.4))
CAP("Cennetin Doğusu · Elia Kazan, 1955")
L("Bu roman da 1955'te sinemaya uyarlanıyor. Babasının sevgisini arayan oğlu, genç James Dean oynuyor.")

# ---------------------------------------------------------------- SONSÖZ
MUSIC("reveal")
V("rocinante", "in", focus=(0.5, 0.5))
CAP("Rocinante · Steinbeck'in kamyoneti")
L("Eylül 1960. Steinbeck bir kamyonetin arkasına küçük bir kamp evi yaptırıyor. Adını Don Kişot'un atından alıyor: Rocinante.")
L("Kaniş köpeği Charley ile Amerika'yı baştan başa dolaşıyor.")
V("st_crop", "in", focus=(0.5, 0.3))
L("Oğlu Thom'a göre babası öleceğini biliyordu. Ülkesini son bir kez görmek istiyordu.")
MUSIC("triumph")
V("st1962", "in", focus=(0.5, 0.3))
L("İki yıl sonra Nobel geliyor. Ve o soru: Hak ettiniz mi? Açıkçası, hayır.")
L("Elli yıl sonra Nobel arşivleri açılıyor. Steinbeck'in, güçlü bir aday bulunamadığı için seçilen bir uzlaşma ismi olduğu ortaya çıkıyor.")
V("stadshuset", "in", focus=(0.5, 0.5))
CAP("Stockholm Belediye Sarayı")
L("Ama Aralık 1962'de, Stockholm'deki ödül yemeğinde yaptığı konuşma, bütün eleştirilere bir cevap gibi:")
V("bluehall", "in", focus=(0.5, 0.5))
CAP("Mavi Salon · Nobel ödül yemeğinin yapıldığı yer")
Q("Yazar, insanın yüreğinin ve ruhunun kanıtlanmış büyüklüğünü ilan etmek ve kutlamakla görevlidir: Yenilgideki yiğitliğini, cesaretini, merhametini ve sevgisini.",
  "Nobel konuşması · 1962", voice="narrator_slow", pause=0.8)
MUSIC("death")
V("grave", "in", focus=(0.5, 0.5))
CAP("Steinbeck'in mezarı · Salinas")
L("Ve Aralık 1968'de, yazarlık hayatına başladığı şehirde, New York'ta hayatını kaybediyor. Altmış altı yaşında.")
L("Onun külleri de doğduğu kasabaya gömülüyor. Bir zamanlar kitabını yakan kasabaya: Salinas'a.")
MUSIC("triumph")
V("mice1937", "out")
L("Türkiye'de Fareler ve İnsanlar ilk kez 1945'te, Farelere ve İnsanlara Dair adıyla yayımlanıyor.")
L("Roman 1962'de Türk sinemasına da uyarlanıyor: İkimize Bir Dünya.")
L("Ve 2026 sonbaharında Cennetin Doğusu, Netflix'te yedi bölümlük bir dizi olarak yeniden izleyicinin karşısına çıkıyor.")

# ---------------------------------------------------------------- KAPANIŞ
MUSIC("finale")
V("st1939", "in", focus=(0.5, 0.3), zoom=1.2)
L("Hak ettiniz mi diye sorduklarında, açıkçası hayır demişti.")
L("Ama kitapları yakıldığında da, Nobel'i aldığında da hep aynı insanları anlattı: Yolda kalanları, hayalleri gerçekleşmeyenleri ve yine de vazgeçmeyenleri.")
L("Aynı Nobel konuşmasında şöyle diyordu:")
Q("İnsanın yetkinleşebileceğine tutkuyla inanmayan bir yazarın, ne edebiyata bağlılığı vardır ne de edebiyatta yeri.",
  "Nobel konuşması · 1962", voice="narrator_slow", pause=0.8)
V("migrant_mother", "out")
L("Çünkü ona göre insan kötülüğe mahkûm değildi. Her zaman seçebilirdi. Timshel.", pause=1.6)
END()
L("Siz Steinbeck'in hangi kitabını okudunuz? Yorumlarda bize yazın. Yeni belgeseller için kanala abone olabilirsiniz. İzlediğiniz için teşekkürler.", pause=1.5)


# ---------------------------------------------------------------- proje ayarları
TITLE = {"name": "JOHN STEINBECK", "subtitle": "Yakılan Kitap", "years": "1902 – 1968", "image": "st1939"}
END = {"name": "JOHN STEINBECK", "years": "1902 – 1968"}
BURN_SUBS = True
PAUSE_SCALE = 0.42
CLIP_TAIL = 0.06
CHAPTER_SEC = 3.8
TITLE_SEC = 5.0
NARRATOR_RATE = "+6%"
CROP = {}

# William yabancı isimleri kendi dillerinde okur. Buraya yalnızca okunuş düzeltmeleri girer;
# ekrandaki ve altyazıdaki yazım değişmez.
# Foreign names keep the plain capital I in uppercase captions/titles (STEINBECK, not STEİNBECK).
LATIN_CAPS = ["John", "Steinbeck", "Salinas", "Olive", "Hamilton", "Spreckels", "Stanford", "Madison", "Square",
              "Garden", "Tahoe", "Carol", "Henning", "Pacific", "Grove", "Ed", "Ricketts", "Monterey", "Toby",
              "Robert", "Burns", "George", "Lennie", "Broadway", "Dorothea", "Lange", "Okie", "Arvin", "Tom",
              "Collins", "Kern", "Los", "Gatos", "Angeles", "Joad", "Rose", "Sharon", "Pascal", "Covici", "Eleanor",
              "Roosevelt", "Henry", "Fonda", "Ford", "Western", "Flyer", "Gwyn", "Conger", "Thom", "Doc", "Elaine",
              "Scott", "Samuel", "Lee", "James", "Dean", "Rocinante", "Charley", "Netflix", "Pulitzer", "Wyeth",
              "Times", "New", "York", "Stockholm", "Nobel", "Arthur", "timshel", "Timshel",
              "Wallace", "Broderick", "Crawford", "Elia", "Kazan", "Cortez"]
PRONOUNCE = {"timshel": "timşel", "Timshel": "Timşel"}

THUMB = {"image": "st1939", "crop": (0.05, 0.05, 0.82), "max_w": 660, "line1": "JOHN STEINBECK",
         "line2": ["KİTABI", "YAKILDI"], "tagline": "Gazap Üzümleri'ni neden böyle yazdı?"}

YOUTUBE = {
    "title": "John Steinbeck: Kitabı Yakılan Nobel'li Yazar | Gazap Üzümleri'ni Neden Böyle Yazdı? (Belgesel)",
    "intro": [
        "Ekim 1962'de Nobel Edebiyat Ödülü'nü kazandığı gün bir gazeteci John Steinbeck'e sordu: Bu ödülü hak "
        "ettiğinizi düşünüyor musunuz? Cevabı iki kelimeydi: Açıkçası, hayır. Oysa yirmi üç yıl önce yayımlanan "
        "Gazap Üzümleri yılın en çok satan kitabı olmuş; ama aynı zamanda yasaklanmış ve doğduğu kasaba Salinas'ta "
        "iki kez ateşe verilmişti.",
        "Salinas Vadisi'ndeki şeker pancarı tarlalarından köpeğinin parçaladığı Fareler ve İnsanlar taslağına, "
        "Toz Çanağı'ndan kaçan göçmenlerin kamplarından yüz günde yazılan Gazap Üzümleri'ne, Sardalye Sokağı'ndaki "
        "dostu Ed Ricketts'ten oğullarına yazdığı Cennetin Doğusu'na uzanan bir hayat. Her bölümde aynı soru: "
        "Steinbeck bu kitabı neden böyle yazdı?",
    ],
    "opening": "Giriş: Ekim 1962, New York",
    "epilogue": ("rocinante", "Sonsöz: Charley, Nobel ve Salinas (1960 – 1968)"),
    "closing": "Kapanış: Timshel",
    "closing_cue": "finale",
    "question": "Siz Steinbeck'in hangi kitabını okudunuz? Yorumlarda yazın.",
    "hashtags": "#JohnSteinbeck #GazapÜzümleri #FarelerVeİnsanlar #CennetinDoğusu #Belgesel #Edebiyat",
    "tags": ["John Steinbeck", "Steinbeck hayatı", "Steinbeck belgesel", "Gazap Üzümleri", "Fareler ve İnsanlar",
             "Cennetin Doğusu", "Sardalye Sokağı", "Yukarı Mahalle", "Hasat Çingeneleri", "Ed Ricketts",
             "Toz Çanağı", "Dorothea Lange", "Göçmen Anne", "Nobel Edebiyat Ödülü", "timshel",
             "Steinbeck sözleri", "Amerikan edebiyatı", "edebiyat belgeseli", "biyografi", "yazarım kimdir"],
    "file": "steinbeck",
}

SHORTS = [
    {"id": "hayir", "lines": (0, 5), "hook": "Nobel'i hak ettiniz mi? *Hayır.*",
     "title": "Nobel'i hak ettiniz mi? Cevabı: Açıkçası, hayır. | John Steinbeck",
     "desc": "25 Ekim 1962'de Nobel Edebiyat Ödülü'nü kazandığı gün bir gazeteci John Steinbeck'e ödülü hak edip etmediğini sordu. Cevabı iki kelimeydi: Açıkçası, hayır. İsveç'te bir gazete bu seçimi Akademi'nin en büyük hatalarından biri saydı.",
     "tags": ["#JohnSteinbeck", "#Nobel", "#edebiyat"]},
    {"id": "kopek", "lines": (34, 40), "hook": "Köpeği romanını *yedi*",
     "title": "Köpeği, Fareler ve İnsanlar'ın taslağını parçaladı 🐶 | John Steinbeck",
     "desc": "1936'da Steinbeck'in setter yavrusu Toby, yalnız kaldığı bir gece Fareler ve İnsanlar'ın el yazmasının yarısını parçaladı. Başka kopyası yoktu. Steinbeck'in mektuptaki yorumu: Zavallı ufaklık belki de eleştirmenlik yapıyordu.",
     "tags": ["#JohnSteinbeck", "#FarelerVeİnsanlar", "#kitap"]},
    {"id": "lennie", "lines": (44, 48), "hook": "Lennie *gerçekti*",
     "title": "Fareler ve İnsanlar'daki Lennie gerçek bir insandı… | John Steinbeck",
     "desc": "Steinbeck 1937'de New York Times'a Lennie'nin gerçek bir insan olduğunu anlattı: Haftalarca yanında çalışmıştı. O adam bir kızı değil, arkadaşını kovan bir çiftlik ustabaşını öldürmüştü.",
     "tags": ["#JohnSteinbeck", "#FarelerVeİnsanlar", "#Lennie"]},
    {"id": "yakildi", "lines": (76, 80), "hook": "Kitabı memleketinde *yakıldı*",
     "title": "Gazap Üzümleri yasaklandı ve yakıldı 🔥 | John Steinbeck",
     "desc": "1939'da Gazap Üzümleri yılın en çok satan kitabı oldu. Ama Kern ilçesi kitabı okullarından ve kütüphanelerinden yasakladı, Steinbeck'in doğduğu kasaba Salinas'ta kitap iki kez ateşe verildi. Steinbeck tehditler yüzünden bir tabanca satın aldı.",
     "tags": ["#JohnSteinbeck", "#GazapÜzümleri", "#yasaklıkitaplar"]},
]

NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"  # ana anlatıcı
PRONOUNCE_WITH_MULTILINGUAL = True
