"""Quote Shorts: 10-second vertical videos, a faded sepia portrait of the author and one quote on it.

Rendered by tools/quote_short.py. No sound: the channel adds its own music when uploading.
Russian and French quotes are our own translations from the original texts (no translator's copyright).
Every author here is in the public domain.

image: path under projects/   crop: (centre x, centre y, width) as fractions of the image; the 9:16 window is cut there
"""
BEATS = []
HANDLE = "@yazarımkimdir"     # shown under every quote; change here and re-render if the handle differs

QUOTES = [
    dict(id="dostoyevski_cehennem", title="Cehennem nedir? | Dostoyevski, Karamazov Kardeşler", author="Fyodor Dostoyevski", source="Karamazov Kardeşler",
         image="dostoyevski/assets/img/dost1880.jpg", crop=(0.50, 0.50, 0.92),
         text="Cehennem nedir, diye soruyorum kendime. Ve şöyle cevap veriyorum: Artık sevememenin acısıdır.",
         original="Отцы и учители, мыслю: «Что есть ад?» Рассуждаю так: «Страдание о том, что нельзя уже более любить»."),
    dict(id="dostoyevski_sir", title="İnsan bir sırdır… | Dostoyevski bunu 17 yaşında yazdı", author="Fyodor Dostoyevski", source="Ağabeyi Mihail'e mektup, 1839",
         image="dostoyevski/assets/img/dost1879.jpg", crop=(0.50, 0.52, 0.56),
         text="İnsan bir sırdır. Onu çözmek gerekir. Bütün ömrünü onu çözmeye harcasan bile zaman kaybettim deme. "
              "Ben bu sırla uğraşıyorum, çünkü insan olmak istiyorum.",
         original="Человек есть тайна. Ее надо разгадать, и ежели будешь ее разгадывать всю жизнь, то не говори, "
                  "что потерял время; я занимаюсь этой тайной, ибо хочу быть человеком."),
    dict(id="tolstoy_aile", title="Bütün mutlu aileler birbirine benzer… | Tolstoy, Anna Karenina", author="Lev Tolstoy", source="Anna Karenina",
         image="tolstoy/assets/img/kramskoi.jpg", crop=(0.50, 0.50, 0.80),
         text="Bütün mutlu aileler birbirine benzer; her mutsuz aile ise kendine göre mutsuzdur.",
         original="Все счастливые семьи похожи друг на друга, каждая несчастливая семья несчастлива по-своему."),
    dict(id="tolstoy_sevgi", title="Anladığım her şeyi sevdiğim için anlıyorum | Tolstoy", author="Lev Tolstoy", source="Savaş ve Barış",
         image="tolstoy/assets/img/tolstoi1868.jpg", crop=(0.50, 0.42, 0.60),
         text="Her şeyi, anladığım her şeyi, yalnızca sevdiğim için anlıyorum.",
         original="Всё, всё, что я понимаю, я понимаю только потому, что люблю."),
    dict(id="hugo_sevilmek", title="Hayattaki en büyük mutluluk | Victor Hugo, Sefiller", author="Victor Hugo", source="Sefiller",
         image="dumas/assets/img/hugo.jpg", crop=(0.47, 0.40, 0.62),
         text="Hayattaki en büyük mutluluk, sevildiğimizden emin olmaktır; kendimiz için, "
              "daha doğrusu, kendimize rağmen sevildiğimizden.",
         original="Le suprême bonheur de la vie, c'est la conviction qu'on est aimé ; aimé pour soi-même, "
                  "disons mieux, aimé malgré soi-même."),
    dict(id="wilde_yildizlar", title="Bazılarımız yıldızlara bakıyor ✨ | Oscar Wilde", author="Oscar Wilde", source="Lady Windermere'in Yelpazesi",
         image="wilde/assets/img/sarony_04.jpg", crop=(0.50, 0.40, 0.80),
         text="Hepimiz çamurun içindeyiz, ama bazılarımız yıldızlara bakıyor.",
         original="We are all in the gutter, but some of us are looking at the stars."),
    dict(id="wilde_deger", title="Her şeyin fiyatını biliyoruz ama… | Oscar Wilde", author="Oscar Wilde", source="Dorian Gray'in Portresi",
         image="wilde/assets/img/sarony_albumen.jpg", crop=(0.50, 0.40, 0.95),
         text="Bugün insanlar her şeyin fiyatını biliyor, ama hiçbir şeyin değerini bilmiyor.",
         original="Nowadays people know the price of everything and the value of nothing."),
    dict(id="dumas_umut", title="Beklemek ve umut etmek | Dumas, Monte Kristo Kontu", author="Alexandre Dumas", source="Monte Kristo Kontu",
         image="dumas/assets/img/nadar.jpg", crop=(0.50, 0.44, 0.86),
         text="Bütün insan bilgeliği şu iki kelimede saklıdır: Beklemek ve umut etmek.",
         original="Toute la sagesse humaine sera dans ces deux mots : Attendre et espérer !"),
    dict(id="sabahattinali_aldirma", title="Aldırma gönül, aldırma | Sabahattin Ali", author="Sabahattin Ali", source="Aldırma Gönül",
         image="sabahattinali/assets/img/portrait.jpg", crop=(0.335, 0.50, 0.40),
         text="Kurşun ata ata biter\nYollar gide gide biter;\nCeza yata yata biter;\nAldırma gönül, aldırma"),
    dict(id="sabahattinali_kartal", title="Göklerde kartal gibiydim… | Sabahattin Ali", author="Sabahattin Ali", source="Hapishane Şarkısı 1",
         image="sabahattinali/assets/img/portrait.jpg", crop=(0.345, 0.40, 0.30),
         text="Göklerde kartal gibiydim.\nKanatlarımdan vuruldum;\nMor çiçekli dal gibiydim,\nBahar vaktinde kırıldım."),

    # ---------------------------------------------------------------- batch 2: well-known authors
    dict(id="kafka_balta", batch=2, title="Bir kitap, içimizdeki donmuş denize inen bir balta olmalı | Kafka",
         author="Franz Kafka", source="Oskar Pollak'a mektup, 1904",
         image="dostoyevski/assets/img/kafka.jpg", crop=(0.50, 0.50, 0.72),
         text="Bir kitap, içimizdeki donmuş denize inen bir balta olmalıdır.",
         original="Ein Buch muß die Axt sein für das gefrorene Meer in uns."),
    dict(id="cehov_guzel", batch=2, title="İnsanda her şey güzel olmalı… | Anton Çehov",
         author="Anton Çehov", source="Vanya Dayı",
         image="quotes/assets/img/chekhov.jpg", crop=(0.52, 0.50, 1.0),
         text="İnsanda her şey güzel olmalı: yüzü de, giysisi de, ruhu da, düşünceleri de.",
         original="В человеке должно быть всё прекрасно: и лицо, и одежда, и душа, и мысли."),
    dict(id="dostoyevski_beyazgeceler", batch=2, title="Koca bir dakika mutluluk… | Dostoyevski, Beyaz Geceler",
         author="Fyodor Dostoyevski", source="Beyaz Geceler",
         image="dostoyevski/assets/img/perov.jpg", crop=(0.46, 0.46, 0.62),
         text="Tanrım! Koca bir dakika mutluluk! Bir insanın bütün ömrü için bile bu az mı?",
         original="Боже мой! Целая минута блаженства! Да разве этого мало хоть бы и на всю жизнь человеческую?.."),
    dict(id="tolstoy_buyukluk", batch=2, title="Büyüklük nerede yoktur? | Tolstoy, Savaş ve Barış",
         author="Lev Tolstoy", source="Savaş ve Barış",
         image="tolstoy/assets/img/prokudin.jpg", crop=(0.69, 0.47, 0.36),
         text="Sadeliğin, iyiliğin ve doğruluğun olmadığı yerde büyüklük yoktur.",
         original="И нет величия там, где нет простоты, добра и правды."),
    dict(id="nietzsche_guclu", batch=2, title="Beni öldürmeyen şey… | Nietzsche",
         author="Friedrich Nietzsche", source="Putların Alacakaranlığı",
         image="dostoyevski/assets/img/nietzsche.jpg", crop=(0.45, 0.50, 1.0),
         text="Hayatın savaş okulundan: Beni öldürmeyen şey, beni daha güçlü kılar.",
         original="Aus der Kriegsschule des Lebens. — Was mich nicht umbringt, macht mich stärker."),
    dict(id="shakespeare_sahne", batch=2, title="Bütün dünya bir sahnedir… | Shakespeare",
         author="William Shakespeare", source="Nasıl Hoşunuza Giderse",
         image="quotes/assets/img/shakespeare.jpg", crop=(0.47, 0.50, 1.0),
         text="Bütün dünya bir sahnedir; bütün kadınlar ve erkekler de yalnızca birer oyuncu.",
         original="All the world's a stage, / And all the men and women merely players;"),
    dict(id="woolf_oda", batch=2, title="Bir kadının kendine ait bir odası olmalı | Virginia Woolf",
         author="Virginia Woolf", source="Kendine Ait Bir Oda",
         image="quotes/assets/img/woolf.jpg", crop=(0.50, 0.50, 1.0),
         text="Bir kadının roman yazabilmesi için parası ve kendine ait bir odası olmalıdır.",
         original="a woman must have money and a room of her own if she is to write fiction"),
    dict(id="cibran_cocuklar", batch=2, title="Çocuklarınız sizin çocuklarınız değildir | Halil Cibran",
         author="Halil Cibran", source="Ermiş",
         image="quotes/assets/img/gibran.jpg", crop=(0.55, 0.50, 1.0),
         text="Çocuklarınız sizin çocuklarınız değildir. Onlar, Hayat'ın kendine duyduğu özlemin oğulları "
              "ve kızlarıdır. Sizin aracılığınızla gelirler, ama sizden gelmezler.",
         original="Your children are not your children. They are the sons and daughters of Life's longing for "
                  "itself. They come through you but not from you,"),
    dict(id="poe_ruya", batch=2, title="Bir rüya içindeki rüya… | Edgar Allan Poe",
         author="Edgar Allan Poe", source="Rüya İçinde Rüya",
         image="quotes/assets/img/poe.jpg", crop=(0.50, 0.50, 1.0),
         text="Gördüğümüz ya da göründüğümüz her şey, bir rüya içindeki rüyadır yalnızca.",
         original="All that we see or seem / Is but a dream within a dream."),
    dict(id="rilke_sorular", batch=2, title="Soruların kendisini sevin… | Rilke",
         author="Rainer Maria Rilke", source="Genç Bir Şaire Mektuplar",
         image="quotes/assets/img/rilke.jpg", crop=(0.50, 0.40, 1.0),
         text="Kalbinizde çözülmemiş ne varsa ona karşı sabırlı olun ve soruların kendilerini sevmeye çalışın; "
              "kilitli odalar gibi, çok yabancı bir dilde yazılmış kitaplar gibi.",
         original="…Geduld zu haben gegen alles Ungelöste in Ihrem Herzen und zu versuchen, die Fragen selbst "
                  "liebzuhaben wie verschlossene Stuben und wie Bücher, die in einer sehr fremden Sprache "
                  "geschrieben sind."),
    dict(id="dickens_zamanlar", batch=2, title="Zamanların en iyisiydi, zamanların en kötüsüydü | Dickens",
         author="Charles Dickens", source="İki Şehrin Hikâyesi",
         image="quotes/assets/img/dickens.jpg", crop=(0.50, 0.29, 0.27), fade=0.28,
         text="Zamanların en iyisiydi, zamanların en kötüsüydü; bilgelik çağıydı, budalalık çağıydı… "
              "umudun baharıydı, umutsuzluğun kışıydı.",
         original="It was the best of times, it was the worst of times, it was the age of wisdom, it was the age "
                  "of foolishness, … it was the spring of hope, it was the winter of despair"),
    dict(id="twain_cesaret", batch=2, title="Cesaret, korkusuzluk değildir | Mark Twain",
         author="Mark Twain", source="Pudd'nhead Wilson",
         image="quotes/assets/img/twain.jpg", crop=(0.45, 0.48, 0.62),
         text="Cesaret, korkuya direnmek ve korkuya hükmetmektir; korkunun yokluğu değil.",
         original="Courage is resistance to fear, mastery of fear—not absence of fear."),
    dict(id="orhanveli_bedava", batch=2, title="Bedava yaşıyoruz, bedava | Orhan Veli",
         author="Orhan Veli", source="Bedava",
         image="quotes/assets/img/orhanveli.jpg", pad=-0.06, text_cy=1230,
         text="Peynir ekmek değil ama\nAcı su bedava;\nKelle fiyatına hürriyet,\nEsirlik bedava;\n"
              "Bedava yaşıyoruz, bedava."),

    # ---------------------------------------------------------------- batch 3
    dict(id="dostoyevski_yeralti", batch=3, title="Ben hasta bir adamım… | Dostoyevski, Yeraltından Notlar",
         author="Fyodor Dostoyevski", source="Yeraltından Notlar",
         image="quotes/assets/img/dostoyevski2.jpg", crop=(0.48, 0.49, 0.80),
         text="Ben hasta bir adamım… Kötü bir adamım ben. Hiç de çekici bir adam değilim.",
         original="Я человек больной... Я злой человек. Непривлекательный я человек."),
    dict(id="tolstoy_ivanilyic", batch=3, title="En sıradan hayat, en korkunç hayattı | Tolstoy",
         author="Lev Tolstoy", source="İvan İlyiç'in Ölümü",
         image="quotes/assets/img/tolstoy_repin.jpg", crop=(0.47, 0.47, 0.75),
         text="İvan İlyiç'in geçmiş hayatı son derece basit, son derece sıradan ve son derece korkunçtu.",
         original="Прошедшая история жизни Ивана Ильича была самая простая и обыкновенная и самая ужасная."),
    dict(id="kafka_donusum", batch=3, title="Bir sabah dev bir böceğe dönüşmüş olarak uyandı | Kafka, Dönüşüm",
         author="Franz Kafka", source="Dönüşüm",
         image="quotes/assets/img/kafka2.jpg", crop=(0.50, 0.50, 1.0),
         text="Gregor Samsa bir sabah huzursuz düşlerden uyandığında, kendini yatağında dev bir böceğe "
              "dönüşmüş buldu.",
         original="Als Gregor Samsa eines Morgens aus unruhigen Träumen erwachte, fand er sich in seinem Bett "
                  "zu einem ungeheueren Ungeziefer verwandelt."),
    dict(id="cehov_kisalik", batch=3, title="Kısalık, yeteneğin kız kardeşidir | Çehov",
         author="Anton Çehov", source="Ağabeyi Aleksandr'a mektup, 1889",
         image="quotes/assets/img/chekhov2.jpg", crop=(0.50, 0.50, 1.0),
         text="Kısalık, yeteneğin kız kardeşidir.",
         original="Краткость — сестра таланта."),
    dict(id="turgenyev_doga", batch=3, title="Doğa bir tapınak değil, bir atölyedir | Turgenyev",
         author="İvan Turgenyev", source="Babalar ve Oğullar",
         image="quotes/assets/img/turgenev.jpg", crop=(0.50, 0.50, 1.0),
         text="Doğa bir tapınak değil, bir atölyedir; insan da orada bir işçidir.",
         original="Природа не храм, а мастерская, и человек в ней работник."),
    dict(id="puskin_sevdim", batch=3, title="Sizi sevdim… | Puşkin",
         author="Aleksandr Puşkin", source="Sizi Sevdim",
         image="dostoyevski/assets/img/pushkin.jpg", crop=(0.50, 0.50, 1.0),
         text="Sizi sevdim: aşk belki hâlâ\nRuhumda büsbütün sönmüş değil;\nAma artık sizi tedirgin etmesin;\n"
              "Hiçbir şeyle üzmek istemem sizi.",
         original="Я вас любил: любовь ещё, быть может, / В душе моей угасла не совсем; / Но пусть она вас больше "
                  "не тревожит; / Я не хочу печалить вас ничем."),
    dict(id="gorki_insan", batch=3, title="İnsan! Bu kelime ne gururlu çınlıyor | Gorki",
         author="Maksim Gorki", source="Ayaktakımı Arasında",
         image="quotes/assets/img/gorky.jpg", crop=(0.50, 0.50, 1.0),
         text="İnsan! Ne muhteşem! Ne gururlu çınlıyor bu kelime! İn-san!",
         original="Человек! Это — великолепно! Это звучит... гордо! Че-ло-век!"),
    dict(id="hugo_manzara", batch=3, title="Gökyüzünden daha büyük bir manzara | Victor Hugo, Sefiller",
         author="Victor Hugo", source="Sefiller",
         image="quotes/assets/img/hugo2.jpg", crop=(0.45, 0.40, 0.55),
         text="Denizden daha büyük bir manzara vardır: gökyüzü. Gökyüzünden daha büyük bir manzara vardır: "
              "insan ruhunun içi.",
         original="Il y a un spectacle plus grand que la mer, c'est le ciel ; il y a un spectacle plus grand que "
                  "le ciel, c'est l'intérieur de l'âme."),
    dict(id="dumas_silahsorler", batch=3, title="Hepimiz birimiz, birimiz hepimiz için! | Üç Silahşörler",
         author="Alexandre Dumas", source="Üç Silahşörler",
         image="dumas/assets/img/carjat.jpg", crop=(0.50, 0.50, 1.0),
         text="Hepimiz birimiz, birimiz hepimiz için!",
         original="Tous pour un, un pour tous !"),
    dict(id="balzac_servet", batch=3, title="Büyük servetlerin sırrı | Balzac, Goriot Baba",
         author="Honoré de Balzac", source="Goriot Baba",
         image="quotes/assets/img/balzac.jpg", crop=(0.47, 0.46, 0.50), fade=0.22,
         text="Görünürde bir sebebi olmayan büyük servetlerin sırrı unutulmuş bir suçtur; çünkü o suç "
              "temiz işlenmiştir.",
         original="Le secret des grandes fortunes sans cause apparente est un crime oublié, parce qu'il a été "
                  "proprement fait."),
    dict(id="flaubert_putlar", batch=3, title="Putlara dokunmamalı… | Flaubert, Madame Bovary",
         author="Gustave Flaubert", source="Madame Bovary",
         image="quotes/assets/img/flaubert.jpg", crop=(0.46, 0.50, 1.0),
         text="Putlara dokunmamalı: yaldızları ellerde kalır.",
         original="Il ne faut pas toucher aux idoles : la dorure en reste aux mains."),
    dict(id="baudelaire_sarhos", batch=3, title="Sarhoş olun: şarapla, şiirle ya da erdemle | Baudelaire",
         author="Charles Baudelaire", source="Paris Sıkıntısı",
         image="quotes/assets/img/baudelaire.jpg", crop=(0.50, 0.50, 1.0),
         text="Hep sarhoş olmalı. Her şey bunda, tek mesele bu… Ama neyle? Şarapla, şiirle ya da erdemle, "
              "nasıl isterseniz. Yeter ki sarhoş olun.",
         original="Il faut être toujours ivre. Tout est là : c'est l'unique question. […] Mais de quoi ? De vin, "
                  "de poésie ou de vertu, à votre guise. Mais enivrez-vous."),
    dict(id="rousseau_ozgur", batch=3, title="İnsan özgür doğar… | Rousseau, Toplum Sözleşmesi",
         author="Jean-Jacques Rousseau", source="Toplum Sözleşmesi",
         image="quotes/assets/img/rousseau.jpg", crop=(0.50, 0.50, 1.0),
         text="İnsan özgür doğar, oysa her yerde zincire vurulmuştur.",
         original="L'homme est né libre, et partout il est dans les fers."),
    dict(id="goethe_teori", batch=3, title="Bütün kuramlar gridir… | Goethe, Faust",
         author="Johann Wolfgang von Goethe", source="Faust",
         image="quotes/assets/img/goethe.jpg", crop=(0.50, 0.50, 1.0),
         text="Bütün kuramlar gridir, sevgili dostum; hayatın altın ağacı ise yemyeşil.",
         original="Grau, teurer Freund, ist alle Theorie, / Und grün des Lebens goldner Baum."),
    dict(id="emilybronte_ruhlar", batch=3, title="Ruhlarımız aynı şeyden yapılmış | Uğultulu Tepeler",
         author="Emily Brontë", source="Uğultulu Tepeler",
         image="quotes/assets/img/bronte_sisters.jpg", crop=(0.344, 0.365, 0.30),
         text="Ruhlarımız neyden yapılmışsa, onunki de benimki de aynı şeyden yapılmış.",
         original="Whatever our souls are made of, his and mine are the same"),
    dict(id="charlottebronte_kus", batch=3, title="Ben bir kuş değilim… | Charlotte Brontë, Jane Eyre",
         author="Charlotte Brontë", source="Jane Eyre",
         image="quotes/assets/img/charlotte_bronte.jpg", crop=(0.50, 0.376, 0.60),
         text="Ben bir kuş değilim; hiçbir ağ beni tutsak edemez. Ben bağımsız bir iradesi olan özgür bir "
              "insanım.",
         original="I am no bird; and no net ensnares me: I am a free human being with an independent will"),
    dict(id="dickinson_umut", batch=3, title="Umut, tüyleri olan bir şeydir | Emily Dickinson",
         author="Emily Dickinson", source="Umut Tüyleri Olan Bir Şeydir",
         image="quotes/assets/img/dickinson.jpg", crop=(0.50, 0.50, 1.0),
         text="Umut, tüyleri olan bir şeydir;\nRuha tüner,\nSözsüz bir ezgi söyler\nVe hiç susmaz, hiç.",
         original="“Hope” is the thing with feathers - / That perches in the soul - / And sings the tune without "
                  "the words - / And never stops - at all -"),
    dict(id="whitman_celiski", batch=3, title="Kendimle çelişiyor muyum? | Walt Whitman",
         author="Walt Whitman", source="Kendi Şarkım",
         image="quotes/assets/img/whitman.jpg", crop=(0.50, 0.57, 0.60),
         text="Kendimle çelişiyor muyum?\nPekâlâ, çelişiyorum öyleyse;\n(Büyüğüm ben,\nkalabalıklar barındırırım.)",
         original="Do I contradict myself? / Very well then I contradict myself, / (I am large, I contain "
                  "multitudes.)"),
    dict(id="sabahattinali_daglar", batch=3, title="Benim meskenim dağlardır | Sabahattin Ali",
         author="Sabahattin Ali", source="Dağlar",
         image="quotes/assets/img/sali_wife.jpg", crop=(0.60, 0.50, 0.36),
         text="Başım dağ, saçlarım kardır,\nDeli rüzgarlarım vardır,\nOvalar bana çok dardır,\n"
              "Benim meskenim dağlardır."),
    dict(id="orhanveli_anlatamiyorum", batch=3, title="Kelimeler kifayetsiz… | Orhan Veli, Anlatamıyorum",
         author="Orhan Veli", source="Anlatamıyorum",
         image="quotes/assets/img/orhanveli.jpg", pad=-0.02, text_cy=1260,
         text="Bilmezdim şarkıların bu kadar güzel,\nKelimelerinse kifayetsiz olduğunu\nBu derde düşmeden önce."),

    # ---------------------------------------------------------------- batch 4
    dict(id='dostoyevski_aci', batch=4, title='Büyük insanlar büyük bir hüzün duyar | Dostoyevski, Suç ve Ceza', author='Fyodor Dostoyevski', source='Suç ve Ceza', image='dostoyevski/assets/img/dost1863.jpg', crop=(0.56, 0.59, 0.5), text='Acı ve ıstırap, geniş bir bilinç ve derin bir yürek için her zaman kaçınılmazdır. Gerçekten büyük insanlar, bana öyle geliyor ki, dünyada büyük bir hüzün duymalıdır.', original='Страдание и боль всегда обязательны для широкого сознания и глубокого сердца. Истинно великие люди, мне кажется, должны ощущать на свете великую грусть.'),
    dict(id='dostoyevski_yalan', batch=4, title='Kendinize yalan söylemeyin | Dostoyevski, Karamazov Kardeşler', author='Fyodor Dostoyevski', source='Karamazov Kardeşler', image='dostoyevski/assets/img/dost1880.jpg', crop=(0.5, 0.54, 0.7), text='Her şeyden önce, kendinize yalan söylemeyin. Kendine yalan söyleyen ve kendi yalanına kulak veren, sonunda ne kendinde ne de çevresinde hiçbir gerçeği ayırt edemez olur.', original='Главное, самому себе не лгите. Лгущий самому себе и собственную ложь свою слушающий до того доходит, что уж никакой правды ни в себе, ни кругом не различает'),
    dict(id='dostoyevski_guzellik', batch=4, title='Dünyayı güzellik kurtaracak | Dostoyevski, Budala', author='Fyodor Dostoyevski', source='Budala', image='dostoyevski/assets/img/perov.jpg', crop=(0.46, 0.46, 0.62), text='Dünyayı güzellik kurtaracak.', original='мир спасет красота'),
    dict(id='tolstoy_irmak', batch=4, title='İnsanlar ırmaklara benzer | Tolstoy, Diriliş', author='Lev Tolstoy', source='Diriliş', image='tolstoy/assets/img/nesterov.jpg', crop=(0.62, 0.5, 1.0), text='İnsanlar ırmaklara benzer: Su hepsinde aynıdır, her yerde aynıdır; ama her ırmak kimi yerde dar, kimi yerde hızlı, kimi yerde geniş, kimi yerde durgundur.', original='Люди как реки: вода во всех одинаковая и везде одна и та же, но каждая река бывает то узкая, то быстрая, то широкая, то тихая'),
    dict(id='tolstoy_sabir', batch=4, title='En güçlü iki savaşçı: sabır ve zaman | Tolstoy', author='Lev Tolstoy', source='Savaş ve Barış', image='tolstoy/assets/img/tolstoi1862.jpg', crop=(0.48, 0.5, 1.0), text='Sabırdan ve zamandan daha güçlü iki savaşçı yoktur.', original='Нет сильнее тех двух воинов, терпение и время'),
    dict(id='cehov_marti', batch=4, title='Hayatımın yasını tutuyorum | Çehov, Martı', author='Anton Çehov', source='Martı', image='quotes/assets/img/chekhov.jpg', crop=(0.52, 0.5, 1.0), text='— Neden hep siyah giyiyorsunuz?\n— Hayatımın yasını tutuyorum.\nMutsuzum.', original='— Отчего вы всегда ходите в черном? — Это траур по моей жизни. Я несчастна.'),
    dict(id='puskin_aliskanlik', batch=4, title='Alışkanlık, mutluluğun yerini tutar | Puşkin', author='Aleksandr Puşkin', source='Yevgeni Onegin', image='quotes/assets/img/pushkin_tropinin.jpg', crop=(0.5, 0.5, 1.0), text='Alışkanlık yukarıdan verilmiş bir armağandır bize: Mutluluğun yerini tutar.', original='Привычка свыше нам дана: / Замена счастию она.'),
    dict(id='lermontov_iki', batch=4, title='İçimde iki insan var | Lermontov', author='Mihail Lermontov', source='Zamanımızın Bir Kahramanı', image='quotes/assets/img/lermontov.jpg', crop=(0.5, 0.5, 1.0), text='İçimde iki insan var: biri kelimenin tam anlamıyla yaşıyor, öteki onu düşünüyor ve yargılıyor.', original='Во мне два человека: один живет в полном смысле этого слова, другой мыслит и судит его'),
    dict(id='gogol_ayna', batch=4, title='Yüzün eğriyse aynayı suçlama | Gogol, Müfettiş', author='Nikolay Gogol', source='Müfettiş (epigraf)', image='dostoyevski/assets/img/gogol.jpg', crop=(0.5, 0.5, 1.0), text='Yüzün eğriyse aynayı suçlama.', original='На зеркало неча пенять, коли рожа крива.'),
    dict(id='hugo_fikir', batch=4, title='Fikirlerin istilasına karşı konulamaz | Victor Hugo', author='Victor Hugo', source='Bir Suçun Tarihi', image='quotes/assets/img/hugo3.jpg', crop=(0.5, 0.5, 1.0), text='Orduların istilasına karşı konulabilir; fikirlerin istilasına karşı konulamaz.', original="On résiste à l'invasion des armées ; on ne résiste pas à l'invasion des idées."),
    dict(id='stendhal_ayna', batch=4, title='Roman, yolda gezdirilen bir aynadır | Stendhal', author='Stendhal', source='Kırmızı ve Siyah', image='quotes/assets/img/stendhal.jpg', crop=(0.5, 0.5, 1.0), text='Roman, büyük bir yol boyunca gezdirilen bir aynadır.', original='un roman est un miroir qui se promène sur une grande route'),
    dict(id='verne_deniz', batch=4, title='Deniz her şeydir! | Jules Verne', author='Jules Verne', source='Denizler Altında Yirmi Bin Fersah', image='quotes/assets/img/verne.jpg', crop=(0.5, 0.5, 1.0), text='Deniz her şeydir! Yeryüzünün onda yedisini kaplar. Soluğu temiz ve sağlıklıdır.', original='La mer est tout ! Elle couvre les sept dixièmes du globe terrestre. Son souffle est pur et sain.'),
    dict(id='moliere_yemek', batch=4, title='Yaşamak için yemeli… | Molière, Cimri', author='Molière', source='Cimri', image='quotes/assets/img/moliere.jpg', crop=(0.5, 0.5, 1.0), text='Yaşamak için yemeli, yemek için yaşamamalı.', original='il faut manger pour vivre, et non pas vivre pour manger'),
    dict(id='voltaire_bahce', batch=4, title='Bahçemizi işlemek gerek | Voltaire, Candide', author='Voltaire', source='Candide', image='quotes/assets/img/voltaire.jpg', crop=(0.5, 0.5, 1.0), text='Ama bahçemizi işlemek gerek.', original='mais il faut cultiver notre jardin.'),
    dict(id='montaigne_kendine', batch=4, title='Dünyadaki en büyük şey | Montaigne, Denemeler', author='Michel de Montaigne', source='Denemeler', image='quotes/assets/img/montaigne.jpg', crop=(0.5, 0.5, 1.0), text='Dünyadaki en büyük şey, kendine ait olmayı bilmektir.', original="La plus grande chose du monde, c'est de savoir être à soi."),
    dict(id='pascal_kalp', batch=4, title='Kalbin, aklın bilmediği gerekçeleri vardır | Pascal', author='Blaise Pascal', source='Düşünceler', image='quotes/assets/img/pascal.jpg', crop=(0.5, 0.5, 1.0), text='Kalbin, aklın bilmediği kendi gerekçeleri vardır.', original='Le cœur a ses raisons que la raison ne connaît point.'),
    dict(id='rimbaud_baskasi', batch=4, title='Ben bir başkasıdır | Rimbaud', author='Arthur Rimbaud', source="Paul Demeny'ye mektup, 1871", image='quotes/assets/img/rimbaud.jpg', crop=(0.5, 0.56, 0.8), text='Ben bir başkasıdır.', original='Je est un autre.'),
    dict(id='proust_gozler', batch=4, title='Tek gerçek yolculuk | Proust', author='Marcel Proust', source='Kayıp Zamanın İzinde: Mahpus', image='quotes/assets/img/proust.jpg', crop=(0.5, 0.5, 1.0), text='Tek gerçek yolculuk, yeni manzaralara gitmek değil, başka gözlere sahip olmak olurdu.', original="Le seul véritable voyage […] ce ne serait pas d'aller vers de nouveaux paysages, mais d'avoir d'autres yeux"),
    dict(id='zola_gercek', batch=4, title='Gerçek yürüyor… | Émile Zola', author='Émile Zola', source='Le Figaro, 1897', image='quotes/assets/img/zola.jpg', crop=(0.5, 0.5, 1.0), text='Gerçek yürüyor ve hiçbir şey onu durduramayacak.', original="La vérité est en marche, et rien ne l'arrêtera."),
    dict(id='maupassant_hayat', batch=4, title='Hayat, sanıldığı kadar ne iyi ne kötü | Maupassant', author='Guy de Maupassant', source='Bir Hayat', image='quotes/assets/img/maupassant.jpg', crop=(0.5, 0.5, 1.0), text='Hayat, görüyorsunuz ya, hiçbir zaman sanıldığı kadar ne iyi ne de kötüdür.', original="La vie, voyez-vous, ça n'est jamais si bon ni si mauvais qu'on croit."),
    dict(id='goethe_an', batch=4, title='Dur biraz, ne güzelsin! | Goethe, Faust', author='Johann Wolfgang von Goethe', source='Faust', image='quotes/assets/img/goethe2.jpg', crop=(0.5, 0.5, 1.0), text='Eğer ana bir gün:\n“Dur biraz, ne güzelsin!” dersem…', original="Werd' ich zum Augenblicke sagen: / Verweile doch! du bist so schön!"),
    dict(id='schiller_kardes', batch=4, title='Bütün insanlar kardeş olur | Schiller, Neşeye Övgü', author='Friedrich Schiller', source='Neşeye Övgü', image='quotes/assets/img/schiller.jpg', crop=(0.5, 0.5, 1.0), text='Bütün insanlar kardeş olur\nYumuşak kanadının dinlendiği yerde.', original='Alle Menschen werden Brüder, / Wo dein sanfter Flügel weilt.'),
    dict(id='heine_kitap', batch=4, title='Kitapların yakıldığı yerde… | Heinrich Heine', author='Heinrich Heine', source='Almansor', image='quotes/assets/img/heine.jpg', crop=(0.5, 0.5, 1.0), text='Bu yalnızca bir başlangıçtı; kitapların yakıldığı yerde, sonunda insanlar da yakılır.', original='Das war ein Vorspiel nur, dort wo man Bücher / Verbrennt, verbrennt man auch am Ende Menschen.'),
    dict(id='holderlin_tehlike', batch=4, title='Tehlikenin olduğu yerde kurtaran da büyür | Hölderlin', author='Friedrich Hölderlin', source='Patmos', image='quotes/assets/img/holderlin.jpg', crop=(0.5, 0.5, 1.0), text='Ama tehlikenin olduğu yerde\nKurtaran da büyür.', original='Wo aber Gefahr ist, wächst / Das Rettende auch.'),
    dict(id='nietzsche_yildiz', batch=4, title='Dans eden bir yıldız doğurmak için | Nietzsche', author='Friedrich Nietzsche', source='Böyle Buyurdu Zerdüşt', image='quotes/assets/img/nietzsche2.jpg', crop=(0.5, 0.5, 1.0), text='Size diyorum ki: Dans eden bir yıldız doğurabilmek için insanın içinde kaos olmalı.', original='Ich sage euch: man muss noch Chaos in sich haben, um einen tanzenden Stern gebären zu können.'),
    dict(id='kafka_dava', batch=4, title='Bir sabah tutuklandı… | Kafka, Dava', author='Franz Kafka', source='Dava', image='quotes/assets/img/kafka3.jpg', crop=(0.45, 0.30, 0.55), text='Biri Josef K. hakkında iftira etmiş olmalıydı, çünkü kötü hiçbir şey yapmadığı hâlde bir sabah tutuklandı.', original='Jemand mußte Josef K. verleumdet haben, denn ohne daß er etwas Böses getan hätte, wurde er eines Morgens verhaftet.'),
    dict(id='rilke_panter', batch=4, title='Binlerce parmaklığın ardında… | Rilke, Panter', author='Rainer Maria Rilke', source='Panter', image='quotes/assets/img/rilke2.jpg', crop=(0.5, 0.5, 1.0), text='Ona sanki binlerce parmaklık var gibi gelir ve binlerce parmaklığın ardında hiçbir dünya yok.', original='Ihm ist, als ob es tausend Stäbe gäbe / und hinter tausend Stäben keine Welt.'),
    dict(id='shakespeare_olmak', batch=4, title='Olmak ya da olmamak | Shakespeare, Hamlet', author='William Shakespeare', source='Hamlet', image='quotes/assets/img/shakespeare2.jpg', crop=(0.5, 0.5, 1.0), text='Olmak ya da olmamak, işte bütün mesele bu.', original='To be, or not to be, that is the question'),
    dict(id='byron_gercek', batch=4, title='Gerçek, kurgudan da tuhaftır | Lord Byron', author='Lord Byron', source='Don Juan', image='quotes/assets/img/byron.jpg', crop=(0.5, 0.5, 1.0), text='Tuhaf ama gerçek; çünkü gerçek hep tuhaftır, kurgudan da tuhaf.', original="'Tis strange — but true; for truth is always strange; / Stranger than fiction"),
    dict(id='keats_guzellik', batch=4, title='Güzel bir şey sonsuza dek sevinçtir | John Keats', author='John Keats', source='Endymion', image='quotes/assets/img/keats2.jpg', pad=0.0, text_cy=1250, text='Güzel bir şey, sonsuza dek bir sevinçtir: güzelliği artar; asla hiçliğe karışmaz.', original='A thing of beauty is a joy for ever: / Its loveliness increases; it will never / Pass into nothingness'),
    dict(id='blake_kum', batch=4, title='Bir kum tanesinde bir dünya | William Blake', author='William Blake', source='Masumiyet Kehanetleri', image='quotes/assets/img/blake.jpg', crop=(0.5, 0.5, 1.0), text='Bir kum tanesinde bir dünya görmek,\nBir kır çiçeğinde bir cennet,\nSonsuzluğu avucunda tutmak\nVe bir saatte ebediyeti.', original='To see a World in a Grain of Sand / And a Heaven in a Wild Flower / Hold Infinity in the palm of your hand / And Eternity in an hour'),
    dict(id='wilde_baskalari', batch=4, title='Çoğu insan başka insanlardır | Oscar Wilde', author='Oscar Wilde', source='De Profundis', image='wilde/assets/img/sarony_seated.jpg', crop=(0.55, 0.40, 0.75), text='Çoğu insan başka insanlardır. Düşünceleri başkalarının fikirleri, hayatları bir taklit, tutkuları bir alıntıdır.', original="Most people are other people. Their thoughts are some one else's opinions, their lives a mimicry, their passions a quotation."),
    dict(id='dickens_oliver', batch=4, title='Lütfen efendim, biraz daha istiyorum | Oliver Twist', author='Charles Dickens', source='Oliver Twist', image='quotes/assets/img/dickens2.jpg', crop=(0.5, 0.5, 1.0), text='Lütfen efendim, biraz daha istiyorum.', original='Please, sir, I want some more.'),
    dict(id='poe_kuzgun', batch=4, title='Dedi Kuzgun: Asla bir daha | Edgar Allan Poe', author='Edgar Allan Poe', source='Kuzgun', image='quotes/assets/img/poe2.jpg', crop=(0.5, 0.5, 1.0), text='Dedi Kuzgun: “Asla bir daha.”', original='Quoth the Raven, “Nevermore.”'),
    dict(id='thoreau_umutsuzluk', batch=4, title='Sessiz bir umutsuzluk | Thoreau, Walden', author='Henry David Thoreau', source='Walden', image='quotes/assets/img/thoreau.jpg', crop=(0.5, 0.5, 1.0), text='İnsanların çoğu, sessiz bir umutsuzluk içinde yaşar.', original='The mass of men lead lives of quiet desperation.'),
    dict(id='maryshelley_korkusuz', batch=4, title='Korkusuzum ve bu yüzden güçlüyüm | Frankenstein', author='Mary Shelley', source='Frankenstein', image='quotes/assets/img/mary_shelley.jpg', crop=(0.5, 0.5, 1.0), text='Dikkatli ol; çünkü korkusuzum ve bu yüzden güçlüyüm.', original='Beware; for I am fearless, and therefore powerful.'),
    dict(id='kipling_eger', batch=4, title='Eğer… | Rudyard Kipling', author='Rudyard Kipling', source='Eğer', image='quotes/assets/img/kipling.jpg', crop=(0.5, 0.5, 1.0), text='Eğer herkes aklını kaybederken\nVe suçu sana yüklerken\nSen aklını koruyabiliyorsan…', original='If you can keep your head when all about you / Are losing theirs and blaming it on you,'),
    dict(id='doyle_imkansiz', batch=4, title='İmkânsızı eledikten sonra… | Sherlock Holmes', author='Arthur Conan Doyle', source='Dörtlerin İmzası', image='quotes/assets/img/doyle.jpg', pad=-0.1, text_cy=1250, text='İmkânsızı eledikten sonra geriye ne kalırsa, ne kadar olasılık dışı olursa olsun, gerçek odur.', original='when you have eliminated the impossible, whatever remains, however improbable, must be the truth'),
    dict(id='woolf_zihin', batch=4, title='Zihnimin özgürlüğüne kilit vurulamaz | Virginia Woolf', author='Virginia Woolf', source='Kendine Ait Bir Oda', image='quotes/assets/img/woolf2.jpg', crop=(0.5, 0.5, 1.0), text_cy=1120, text='Kütüphanelerinizi kilitleyin isterseniz; ama zihnimin özgürlüğüne vurabileceğiniz ne bir kapı, ne bir kilit, ne de bir sürgü vardır.', original='Lock up your libraries if you like; but there is no gate, no lock, no bolt that you can set upon the freedom of my mind.'),
    dict(id='dante_ask', batch=4, title='Güneşi ve yıldızları döndüren aşk | Dante', author='Dante Alighieri', source='İlahi Komedya: Cennet', image='quotes/assets/img/dante.jpg', crop=(0.5, 0.5, 1.0), text='Güneşi ve öbür yıldızları döndüren aşk.', original="l'amor che move il sole e l'altre stelle"),
    dict(id='cervantes_kalem', batch=4, title='Kalem, ruhun dilidir | Cervantes, Don Kişot', author='Miguel de Cervantes', source='Don Kişot', image='quotes/assets/img/cervantes.jpg', crop=(0.5, 0.5, 1.0), text='Kalem, ruhun dilidir.', original='la pluma es lengua del alma'),
    dict(id='pessoa_deger', batch=4, title='Ruh küçük değilse her şeye değer | Pessoa', author='Fernando Pessoa', source='Mesaj', image='quotes/assets/img/pessoa.jpg', crop=(0.5, 0.5, 1.0), text='Her şeye değer,\nYeter ki ruh küçük olmasın.', original='Tudo vale a pena / Se a alma não é pequena.'),
    dict(id='kierkegaard_hayat', batch=4, title='Hayat geriye bakılarak anlaşılır… | Kierkegaard', author='Søren Kierkegaard', source='Günlükler, 1843', image='quotes/assets/img/kierkegaard.jpg', crop=(0.5, 0.5, 1.0), text='Hayat ancak geriye bakılarak anlaşılır; ama ileriye bakılarak yaşanmalıdır.', original='Livet maa forstaaes baglænds. […] det maa leves forlænds.'),
    dict(id='tagore_yildiz', batch=4, title='Güneş için ağlarsan yıldızları kaçırırsın | Tagore', author='Rabindranath Tagore', source='Başıboş Kuşlar', image='quotes/assets/img/tagore.jpg', crop=(0.5, 0.5, 1.0), text='Güneşi özlediğin için gözyaşı dökersen, yıldızları da kaçırırsın.', original='If you shed tears when you miss the sun, you also miss the stars.'),
    dict(id='sabahattinali_kiyamadigim', batch=4, title='Seyrine doyamadığım… | Sabahattin Ali, Kıyamadığım', author='Sabahattin Ali', source='Kıyamadığım', image='sabahattinali/assets/img/portrait.jpg', crop=(0.335, 0.45, 0.36), text='Hey bir zaman bakıp bakıp\nSeyrine doyamadığım!\nŞimdi gurbette bırakıp\nSesini duyamadığım!'),
    dict(id='orhanveli_istanbul', batch=4, title="İstanbul'u dinliyorum, gözlerim kapalı | Orhan Veli", author='Orhan Veli', source="İstanbul'u Dinliyorum", image='quotes/assets/img/orhanveli.jpg', crop=(0.5, 0.5, 1.0), text="İstanbul'u dinliyorum, gözlerim kapalı\nÖnce hafiften bir rüzgar esiyor;\nYavaş yavaş sallanıyor\nYapraklar ağaçlarda;", pad=-0.04, text_cy=1250),
    dict(id='orhanveli_kitabe', batch=4, title='Hiçbir şeyden çekmedi dünyada… | Orhan Veli', author='Orhan Veli', source='Kitabe-i Seng-i Mezar', image='quotes/assets/img/orhanveli.jpg', crop=(0.5, 0.5, 1.0), text='Hiçbir şeyden çekmedi dünyada\nNasırdan çektiği kadar\nHatta çirkin yaratıldığından bile\nO kadar müteessir değildi;', pad=-0.04, text_cy=1250),
    dict(id='ahmethasim_merdiven', batch=4, title='Ağır ağır çıkacaksın bu merdivenlerden | Ahmet Haşim', author='Ahmet Haşim', source='Merdiven', image='quotes/assets/img/hasim.jpg', pad=0.0, text_cy=1250, text='Ağır ağır çıkacaksın bu merdivenlerden\nEteklerinde güneş rengi bir yığın yaprak\nVe bir zaman bakacaksın semaya ağlayarak'),
    dict(id='akif_canakkale', batch=4, title="Âsım'ın nesli… | Mehmet Akif Ersoy, Çanakkale Şehitlerine", author='Mehmet Akif Ersoy', source='Çanakkale Şehitlerine', image='quotes/assets/img/akif.jpg', pad=0.0, text_cy=1250, text="Âsım'ın nesli… diyordum ya… nesilmiş gerçek:\nİşte çiğnetmedi nâmûsunu, çiğnetmeyecek."),
    dict(id='namikkemal_hurriyet', batch=4, title='Ne efsunkâr imişsin ah ey didâr-ı hürriyet | Namık Kemal', author='Namık Kemal', source='Hürriyet Kasidesi', image='quotes/assets/img/namikkemal2.jpg', crop=(0.5, 0.5, 1.0), text='Ne efsunkâr imişsin ah ey didâr-ı hürriyet\nEsîr-i aşkın olduk gerçi kurtulduk esâretten', note='Bugünkü Türkçeyle: Ey hürriyetin yüzü, ne büyüleyiciymişsin! Esaretten kurtulduk ama bu kez senin aşkının esiri olduk.'),
    dict(id='cemalsureya_ozlemek', batch=5, title='Özlemek ölmekten sadece iki harf fazla be çocuk | Cemal Süreya', author='Cemal Süreya', source='', image='quotes/assets/img/siskiyol.jpg', crop=(0.62, 0.5, 1.0), text_cy=1220, text='Özlemek ölmekten sadece iki harf\nfazla be çocuk.', credit='Fotoğraf: Simon Berger (CC0), Wikimedia Commons.'),
    # ---- 6. parti: @felsefeizi kanalında görülen sözler, bizim tarzımızda (kaynağı olmayanlarda eser adı yok)
    dict(id='nietzsche_ucurum', title='Uçuruma uzun süre bakarsan… | Friedrich Nietzsche', author='Friedrich Nietzsche', source='İyinin ve Kötünün Ötesinde', image='quotes/assets/img/nietzsche2.jpg', crop=(0.5, 0.5, 1.0), text='Canavarlarla savaşan, bu sırada kendisinin de bir canavara dönüşmemesine dikkat etsin. Bir uçuruma uzun süre bakarsan, uçurum da senin içine bakar.', original='Wer mit Ungeheuern kämpft, mag zusehn, dass er nicht dabei zum Ungeheuer wird. Und wenn du lange in einen Abgrund blickst, blickt der Abgrund auch in dich hinein.', batch=6),
    dict(id='sabahattinali_seytan', title='İçimizde şeytan yok… | Sabahattin Ali, İçimizdeki Şeytan', author='Sabahattin Ali', source='İçimizdeki Şeytan', image='sabahattinali/assets/img/portrait.jpg', crop=(0.335, 0.45, 0.36), text='İçimizde şeytan yok… İçimizde aciz var… Tembellik var… İradesizlik var… Bilgisizlik var… Ve bunların hepsinden daha korkunç bir şey var: Hakikatleri görmekten kaçmak itiyadı var…', batch=6),
    dict(id='mevlana_dunle', title='Dünle beraber gitti cancağızım… | Mevlânâ', author='Mevlânâ', source='Divan-ı Kebir', image='quotes/assets/img/rumi_shams.jpg', crop=(0.5, 0.5, 1.0), text='Dünle beraber gitti cancağızım, ne kadar söz varsa düne ait. Şimdi yeni şeyler söylemek lâzım.', batch=6),
    dict(id='browning_yaslan', title='Benimle birlikte yaşlan! | Robert Browning', author='Robert Browning', source='Rabbi Ben Ezra', image='quotes/assets/img/browning.jpg', crop=(0.5, 0.42, 1.0), text='Benimle birlikte yaşlan!\nEn güzeli daha gelecek.', original='Grow old along with me!\nThe best is yet to be.', batch=6),
    dict(id='austen_duygular', title='Duygularımı bastıramıyorum | Jane Austen, Aşk ve Gurur', author='Jane Austen', source='Aşk ve Gurur', image='quotes/assets/img/austen.jpg', pad=0.0, text_cy=1300, text='Boşuna direndim. Olmuyor. Duygularımı bastıramıyorum. Size ne kadar tutkuyla hayran olduğumu ve sizi ne kadar sevdiğimi söylememe izin vermelisiniz.', original='In vain I have struggled. It will not do. My feelings will not be repressed. You must allow me to tell you how ardently I admire and love you.', batch=6),
    dict(id='aristoteles_dost', title='Dostlar olmadan kimse yaşamayı seçmezdi | Aristoteles', author='Aristoteles', source="Nikomakhos'a Etik", image='quotes/assets/img/aristoteles.jpg', crop=(0.5, 0.42, 1.0), text='Dostları olmadan, geri kalan bütün iyiliklere sahip olsa bile, kimse yaşamayı seçmezdi.', original='ἄνευ γὰρ φίλων οὐδεὶς ἕλοιτ᾽ ἂν ζῆν, ἔχων τὰ λοιπὰ ἀγαθὰ πάντα', batch=6),
    dict(id='fromm_sevgi', title='Sevgi her şeyden önce vermektir | Erich Fromm, Sevme Sanatı', author='Erich Fromm', source='Sevme Sanatı', image='quotes/assets/img/fromm.jpg', pad=0.0, text_cy=1300, text='Sevgi edilgen bir duygulanım değil, bir etkinliktir. Sevgi her şeyden önce almak değil, vermektir.', original='Love is an activity, not a passive affect… love is primarily giving, not receiving.', batch=6, credit='Görsel: Müller-May, CC BY-SA 3.0 de, Wikimedia Commons.'),
    dict(id='schopenhauer_yalnizlik', title='Büyük bir kafa yalnızlığı seçer | Arthur Schopenhauer', author='Arthur Schopenhauer', source='Yaşam Bilgeliği Üzerine Aforizmalar', image='quotes/assets/img/schopenhauer.jpg', crop=(0.5, 0.45, 1.0), text='İç dünyası zengin bir insan kendi köşesine çekilir; hele bir de büyük bir kafaysa, yalnızlığı seçer.', batch=6),
    dict(id='sokrates_bilgi', title='Tek bir iyi vardır: bilgi | Sokrates', author='Sokrates', source="Diogenes Laertios'un aktarımıyla", image='quotes/assets/img/sokrates.jpg', crop=(0.5, 0.42, 1.0), text='Tek bir iyi vardır: bilgi.\nVe tek bir kötü vardır: cehalet.', original='ἓν μόνον ἀγαθὸν εἶναι, τὴν ἐπιστήμην, καὶ ἓν μόνον κακόν, τὴν ἀμαθίαν', batch=6),
    dict(id='tolstoy_isik', title='Hayatın güzelliği gölge ile ışıktan oluşur | Tolstoy, Anna Karenina', author='Lev Tolstoy', source='Anna Karenina', image='quotes/assets/img/tolstoy_repin.jpg', crop=(0.5, 0.45, 1.0), text='Hayatın bütün çeşitliliği, bütün çekiciliği, bütün güzelliği gölge ile ışıktan oluşur.', original='Вся разнообразность, вся прелесть, вся красота жизни слагается из тени и света.', batch=6),
    dict(id='camus_yaz', title='İçimde yenilmez bir yaz | Albert Camus', author='Albert Camus', source="Tipasa'ya Dönüş", image='quotes/assets/img/camus.jpg', pad=0.0, text_cy=1260, text='Kışın ortasında, içimde yenilmez bir yaz olduğunu sonunda öğrendim.', original="Au milieu de l'hiver, j'apprenais enfin qu'il y avait en moi un été invincible.", batch=6),
    dict(id='foucault_lamba', title='Hayal kurmak için okumak gerekir | Michel Foucault', author='Michel Foucault', source='Fantastik Kütüphane', image='quotes/assets/img/foucault.jpg', pad=0.0, text_cy=1300, text='Hayal gücü kitapla lamba arasında yer alır. Hayal kurmak için gözleri kapatmak değil, okumak gerekir.', original="L'imaginaire se loge entre le livre et la lampe… Pour rêver, il ne faut pas fermer les yeux, il faut lire.", batch=6),
    dict(id='zweig_kendini', title='Kendini bir kez bulmuş olan… | Stefan Zweig', author='Stefan Zweig', source='', image='quotes/assets/img/zweig2.jpg', crop=(0.37, 0.5, 0.395), text='Kendini bir kez bulmuş olan, bu dünyada artık hiçbir şey kaybetmez. Ve kendi içindeki insanı bir kez kavramış olan, bütün insanları kavrar.', original='Wer einmal sich selbst gefunden, der kann nichts auf dieser Welt mehr verlieren. Und wer einmal den Menschen in sich begriffen, der begreift alle Menschen.', batch=6),
    dict(id='nesimi_gokyuzu', title='Kâh çıkarım gökyüzüne… | Kul Nesîmî', author='Kul Nesîmî', source='Nefes', image='quotes/assets/img/gokyuzu.jpg', crop=(0.72, 0.5, 1.0), text='Kâh çıkarım gökyüzüne\nSeyrederim âlemi\nKâh inerim yeryüzüne\nSeyreder âlem beni', batch=6, credit='Görsel: Mrvrgn, CC0, Wikimedia Commons.'),
    dict(id='hayyam_haram', title='Seninle içilen şarap helâldir | Ömer Hayyam', author='Ömer Hayyam', source='Rubailer', image='quotes/assets/img/hayyam.jpg', crop=(0.5, 0.45, 1.0), text='Kim demiş haram nedir bilmez Hayyam?\nBen haramı helâli karıştırmam:\nSeninle içilen şarap helâldir,\nSensiz içtiğimiz su bile haram.', batch=6, credit='Görsel: The original uploader was Atilin at French Wikipedia., CC BY-SA 3.0, Wikimedia Commons.'),
    dict(id='hayyam_temiz', title='Ama Tanrı kanar mı bunlara? | Ömer Hayyam', author='Ömer Hayyam', source='Rubailer', image='quotes/assets/img/hayyam.jpg', crop=(0.5, 0.4, 0.8), text='İçin temiz olmadıktan sonra\nHacı hoca olmuşsun, kaç para!\nHırka, tespih, post, seccade güzel;\nAma Tanrı kanar mı bunlara?', batch=6, credit='Görsel: The original uploader was Atilin at French Wikipedia., CC BY-SA 3.0, Wikimedia Commons.'),
    dict(id='yasarkemal_kus', title='Kuş alıp salıverecek kadar yüreği yufka… | Yaşar Kemal', author='Yaşar Kemal', source='', image='ykdizi_img/wax.jpg', crop=(0.56, 0.445, 0.3), text='Belki bir yerlerde, bir köşelerde kuş alıp salıverecek kadar yüreği yufka birkaç insan kalmıştır, kim bilir belki.', batch=6, credit="Görsel: Yaşar Kemal'in balmumu heykeli (Yılmaz Büyükerşen Balmumu Heykeller Müzesi), Wikimedia Commons."),
    dict(id='yasarkemal_ince', title='İnsanlarla oynamamalı | Yaşar Kemal', author='Yaşar Kemal', source='', image='ykdizi_img/wax.jpg', crop=(0.56, 0.445, 0.3), text='İnsanlarla oynamamalı. Bir yerleri var, bir ince yerleri, işte oraya değmemeli.', batch=6, credit="Görsel: Yaşar Kemal'in balmumu heykeli (Yılmaz Büyükerşen Balmumu Heykeller Müzesi), Wikimedia Commons."),
    dict(id='yasarkemal_degirmenci', title='Buğday bizim, ezilen biziz | Yaşar Kemal', author='Yaşar Kemal', source='', image='ykdizi_img/wax.jpg', crop=(0.56, 0.445, 0.3), text='Ne diyordu değirmenci dayı?\nBu nasıl çark ulan!\nBuğday bizim, ezilen biziz.\nUn olan biz, aç kalan biziz.\nKim ulan bu doymak bilmeyen soysuz?', batch=6, credit="Görsel: Yaşar Kemal'in balmumu heykeli (Yılmaz Büyükerşen Balmumu Heykeller Müzesi), Wikimedia Commons."),
    dict(id='ilgaz_simit', title='Biz simidi bulduk mu gık bile demeyiz | Rıfat Ilgaz', author='Rıfat Ilgaz', source='', image='quotes/assets/img/ilgaz.jpg', crop=(0.5, 0.42, 1.0), text='Fransız işçisi sofrasında şarapla biftek bulamazsa basar yaygarayı, açlıktan ölüyoruz diye. Biz simidi bulduk mu ağzımızı açıp gık bile demeyiz.', batch=6, credit='Görsel: Sureta, CC BY-SA 4.0, Wikimedia Commons.'),
    dict(id='guntekin_hayir', title='Hayır demeyi beceremeyen insanlarız | Reşat Nuri Güntekin', author='Reşat Nuri Güntekin', source='', image='quotes/assets/img/guntekin.jpg', pad=0.0, text_cy=1300, text='Biz, hayır demeyi, işim var demeyi, olmaz demeyi beceremeyen insanlarız. Yorgunluğumuz bitmez bizim.', batch=6),
    dict(id='tolstoy_rezillik', title='Ama ben edemem | Lev Tolstoy', author='Lev Tolstoy', source='', image='tolstoy/assets/img/nesterov.jpg', crop=(0.62, 0.5, 1.0), text='Her şey koca bir rezilliğin etrafında dönüp duruyor. Hepsi de memnun, böyle olması gerektiğinden eminler, ölene kadar bu şekilde devam etmeye razılar. Ama ben edemem.', batch=6),
    dict(id='yno_dindar', title='Dindar paylaşır | Yaşar Nuri Öztürk', author='Yaşar Nuri Öztürk', source='', image='quotes/assets/img/yno_mezar.jpg', crop=(0.5, 0.4, 1.0), text='Dindar, sahip olduklarını paylaşır. Dinci ise başkalarının elindekilerini kendine katmak üzere uğraşır.', batch=6, credit='Görsel: Kolhisli, CC BY 4.0, Wikimedia Commons.'),
    dict(id='yno_iyiinsan', title='İyi insan olmak | Yaşar Nuri Öztürk', author='Yaşar Nuri Öztürk', source='', image='quotes/assets/img/yno_mezar.jpg', crop=(0.5, 0.4, 1.0), text='İyi insan olmak için Müslüman olmak gerekmiyor; ama Müslüman olmak için iyi insan olmak şarttır.', batch=6, credit='Görsel: Kolhisli, CC BY 4.0, Wikimedia Commons.'),
    dict(id='yno_sembol', title='Dinin sembolü ahlak, adalet, akıl ve ilimdir | Yaşar Nuri Öztürk', author='Yaşar Nuri Öztürk', source='', image='quotes/assets/img/yno_mezar.jpg', crop=(0.5, 0.4, 1.0), text='Sizi Allah ile aldatmaya çalışanlara kanmayın. Dinin sembolü sarık, sakal, cübbe veya türban değil; ahlak, adalet, akıl ve ilimdir.', batch=6, credit='Görsel: Kolhisli, CC BY 4.0, Wikimedia Commons.'),
    dict(id='cuceloglu_merhamet', title='Mükemmel değil, merhametli çocuklar | Doğan Cüceloğlu', author='Doğan Cüceloğlu', source='', image='quotes/assets/img/cuceloglu.jpg', pad=0.0, text_cy=1300, text='Mükemmel değil, merhametli çocuklar yetiştirin. Karıncaları ezmeyen, ağaç dallarını kırmayan, çiçekleri ezip geçmeyen, sevgiyi hissetmeyi ve hissettirmeyi bilen çocuklar.', batch=6, credit='Görsel: HakanIST, CC BY-SA 4.0, Wikimedia Commons.'),
    dict(id='sems_arza', title='Susuşum sana kelâmdır | Şems-i Tebrîzî', author='Şems-i Tebrîzî', source='', image='quotes/assets/img/shams_behzad.jpg', crop=(0.5, 0.4, 1.0), text='Arza hacet yok, hâlim sana ayândır.\nDile gerek yok, sessizliğim sana beyândır.\nSöze lüzum yok, susuşum sana kelâmdır.\nKelâma ihtiyaç yok, aşk sana figândır.', batch=6),
    dict(id='sems_goz', title='Ruh, kendine benzeyeni sever | Şems-i Tebrîzî', author='Şems-i Tebrîzî', source='', image='quotes/assets/img/shams_behzad.jpg', crop=(0.5, 0.4, 1.0), text='Göz, hoşuna gideni sever; akıl, kendisini anlayanı sever; ama ruh, kendine benzeyenden başkasını sevmez.', batch=6),
    dict(id='seneca_doyumsuzluk', title='İnsandaki doyumsuzluk | Seneca', author='Seneca', source='', image='quotes/assets/img/seneca.jpg', crop=(0.5, 0.42, 1.0), text='İnsandaki doyumsuzluk hissi o denli büyüktür ki dünyalara sahip olsa bile daha fazlasını elde edememeyi kendine haksızlık sayar.', batch=6),
    # ---- 7. parti: kullanıcının istediği söz (Türkçe söz sitelerinde ve Vikisöz'de Dumas'ya atfediliyor; eser doğrulanamadı)
    dict(id='dumas_aciveren', batch=7, title='Kendisine acı veren kimseleri görmemeyi tercih ediyor | Alexandre Dumas', author='Alexandre Dumas', source='', image='dumas/assets/img/dumas1832.jpg', crop=(0.5, 0.471, 0.66), text_cy=1080, text='İnsan ne kadar iyi kalpli olursa olsun, gün geliyor kendisine acı veren kimseleri görmemeyi tercih ediyor.', credit='Portre: Achille Devéria, Wikimedia Commons, kamu malı.'),
    # ---- 8. parti: kullanıcının istediği söz (Türkçe söz sitelerinde Dostoyevski'ye, Suç ve Ceza'ya atfediliyor; romanın metninde bulunamadı, eser yazılmadı)
    dict(id='dostoyevski_cesur', batch=8, title='Bütün yumruklar namuslu insanların tepesine biner | Dostoyevski', author='Fyodor Dostoyevski', source='', image='dostoyevski/assets/img/dost1879.jpg', crop=(0.5, 0.5, 0.55), text='Cesur ve utanmaz biri oldun mu senden çekinirler! Bütün yumruklar uysal, beceriksiz ve namuslu insanların tepesine biner.'),
    # ---- 9. parti: kullanıcının istediği söz (Türkçe söz sitelerinde Dostoyevski'ye atfediliyor; hiçbir kaynak eser göstermiyor, eserlerinde bulunamadı)
    dict(id='dostoyevski_cevap', batch=9, title='Cevap vermediğim herkes kendini haklı zannetti | Dostoyevski', author='Fyodor Dostoyevski', source='', image='dostoyevski/assets/img/perov.jpg', crop=(0.45, 0.5, 0.7), text='Sırf kalp kırmamak, kendime yakışanı yapmak için cevap vermediğim herkes, kendini haklı zannetti.', credit='Portre: Vasili Perov (1872), Wikimedia Commons, kamu malı.'),
    # ---- 10. parti: kullanıcının istediği söz (Kuyucaklı Yusuf; kitaptaki hâli: "Fakat her şey geçer, her şey unutulur. Kendini bir felâketin içinde kaybetmenin mânâsı yoktur.")
    dict(id='sabahattinali_hersey', batch=10, title='Her şey geçer, her şey unutulur | Sabahattin Ali, Kuyucaklı Yusuf', author='Sabahattin Ali', source='Kuyucaklı Yusuf', image='sabahattinali/assets/img/portrait.jpg', crop=(0.385, 0.5, 0.4), text='Her şey geçer, her şey unutulur. Kendini bir felâketin içinde kaybetmenin mânâsı yoktur.'),
    # ---- 11. parti: kullanıcının istediği şiir (söz sitelerinde ve bir gazete yazısında Özdemir Asaf'a atfediliyor; kitabı bulunamadı, eser yazılmadı)
    dict(id='ozdemirasaf_kadinlar', batch=11, title='Bazı kadınlar makyaj yapmaz, gamzesi vardır | Özdemir Asaf', author='Özdemir Asaf', source='', image='quotes/assets/img/vangogh_badem.jpg', crop=(0.55, 0.5, 0.442), max_lines=8, text='Bazı kadınlar makyaj yapmaz,\ngamzesi vardır.\nBazı kadınlar mücevher takmaz,\ngözleri vardır.\nBazı kadınlar söze ihtiyaç duymaz,\nbakışları vardır.\nBazı kadınlar silah kullanmaz,\ngülüşleri vardır…', credit='Görsel: Vincent van Gogh, Badem Çiçekleri (1890), Wikimedia Commons, kamu malı.'),
    # ---- 12. parti: YouTube'da çok izlenen alıntı Shorts'larından, kaynağı eserin metninde doğrulananlar.
    #      Yanlış atıflar düzeltildi: borç sözü Wilde'ın değil Hamlet'in, "Âdem yüzlü İblis" Şems'in değil Mesnevî'nin.
    dict(id='dostoyevski_duvar', batch=12, title='Taş duvarla barışacak değilim | Dostoyevski, Yeraltından Notlar', author='Fyodor Dostoyevski', source='Yeraltından Notlar', image='dostoyevski/assets/img/dost1878.jpg', crop=(0.5, 0.5, 0.58), text='Elbette, gerçekten gücüm yetmiyorsa böyle bir duvarı kafamla yıkamam; ama sırf karşımda taştan bir duvar var ve gücüm yetmedi diye onunla barışacak da değilim.', original='Разумеется, я не пробью такой стены лбом, если и в самом деле сил не будет пробить, но я и не примирюсь с ней потому только, что у меня каменная стена и у меня сил не хватило.', credit='Portre: N. Lorenkoviç (1878), Wikimedia Commons, kamu malı.'),
    dict(id='dostoyevski_sefalet', batch=12, title='Yoksulluk ayıp değildir, ama sefalet… | Dostoyevski, Suç ve Ceza', author='Fyodor Dostoyevski', source='Suç ve Ceza', image='dostoyevski/assets/img/dost1872.jpg', crop=(0.48, 0.5, 0.75), text='Yoksulluk ayıp değildir, bu bir hakikat… Ama sefalet, muhterem efendim, sefalet ayıptır. Yoksullukta doğuştan gelen duygularınızın asaletini hâlâ korursunuz; sefalette ise hiç kimse, hiçbir zaman.', original='Бедность не порок, это истина. … Но нищета, милостивый государь, нищета — порок-с. В бедности вы еще сохраняете свое благородство врожденных чувств, в нищете же никогда и никто.', note="(Marmeladov'un meyhanede Raskolnikov'a söyledikleri.)", credit='Portre: V. Lauffert (1872), Wikimedia Commons, kamu malı.'),
    dict(id='dostoyevski_gidecekyer', batch=12, title='Her insanın gidebileceği bir yer olmalı | Dostoyevski, Suç ve Ceza', author='Fyodor Dostoyevski', source='Suç ve Ceza', image='quotes/assets/img/dostoyevski2.jpg', crop=(0.5, 0.45, 0.8), text='Her insanın hiç değilse gidebileceği bir yer olmalı. Çünkü öyle zamanlar olur ki, insanın mutlaka bir yere gitmesi gerekir!', original='Ведь надобно же, чтобы всякому человеку хоть куда-нибудь можно было пойти. Ибо бывает такое время, когда непременно надо хоть куда-нибудь да пойти!', note="(Marmeladov'un meyhanede Raskolnikov'a söyledikleri.)"),
    dict(id='dostoyevski_nastenka', batch=12, title='Senin elin soğuk, benimki ateş gibi | Dostoyevski, Beyaz Geceler', author='Fyodor Dostoyevski', source='Beyaz Geceler', image='dostoyevski/assets/img/dost1847.jpg', crop=(0.5, 0.5, 0.75), text='Böyle bir aşktan, Nastenka, insanın yüreği kimi zaman üşür, ruhu ağırlaşır. Senin elin soğuk, benimki ateş gibi. Ne kadar körsün, Nastenka!', original='От этакой любви, Настенька, в иной час холодеет на сердце и становится тяжело на душе. Твоя рука холодная, моя горячая, как огонь. Какая слепая ты, Настенька!..', credit='Portre: Konstantin Trutovski (1847), Wikimedia Commons, kamu malı.'),
    dict(id='wilde_sinav', batch=12, title='Sınavlarda aptallar soru sorar… | Oscar Wilde', author='Oscar Wilde', source='Gençler İçin Sözler ve Felsefeler', image='wilde/assets/img/sarony_01.jpg', crop=(0.5, 0.42, 0.7), text='Sınavlarda aptallar, bilgelerin cevaplayamayacağı sorular sorar.', original='In examinations the foolish ask questions that the wise cannot answer.', credit='Portre: Napoleon Sarony (1882), Wikimedia Commons, kamu malı.'),
    dict(id='shakespeare_borc', batch=12, title='Ne borç alan ol ne borç veren | Shakespeare, Hamlet', author='William Shakespeare', source='Hamlet', image='quotes/assets/img/shakespeare.jpg', crop=(0.5, 0.4, 0.7), text='Ne borç alan ol ne borç veren; çünkü verilen borç çoğu kez hem kendini hem dostu yitirir, borç almak da tutumluluğu köreltir.', original='Neither a borrower nor a lender be; / For loan oft loses both itself and friend, / And borrowing dulls the edge of husbandry.', note="(Polonius'un oğlu Laertes'e öğüdü. Sosyal medyada sık sık Oscar Wilde'a atfedilir.)"),
    dict(id='cehov_yikim', batch=12, title='Hepinizin içinde bir yıkım şeytanı var | Çehov, Vanya Dayı', author='Anton Çehov', source='Vanya Dayı', image='quotes/assets/img/chekhov2.jpg', pad=-0.03, text_cy=1180, text='Hepinizin içinde bir yıkım şeytanı var. Ne ormanlara acıyorsunuz ne kuşlara, ne kadınlara ne de birbirinize.', original='Во всех вас сидит бес разрушения. Вам не жаль ни лесов, ни птиц, ни женщин, ни друг друга.', note="(Yelena Andreyevna'nın Voynitski'ye söyledikleri.)"),
    dict(id='mevlana_iblis', batch=12, title='Âdem yüzlü nice İblis var | Mevlânâ, Mesnevî', author='Mevlânâ', source='Mesnevî', image='quotes/assets/img/rumi_shams.jpg', crop=(0.5, 0.5, 0.42), text='Âdem yüzlü nice İblis var;\no hâlde her ele el vermemeli.', original='چون بسی ابلیس آدم‌روی هست / پس به هر دستی نباید داد دست', note="(Mesnevî, 1. cilt, 316. beyit. Sosyal medyada sık sık Şems-i Tebrîzî'ye atfedilir.)", credit="Görsel: Mevlânâ ile Şems'in karşılaşması (minyatür), Wikimedia Commons, kamu malı."),
    dict(id='tolstoy_hazirlik', batch=12, title='İnsan bir yıllık hazırlık yapıyor… | Tolstoy, İnsan Ne İle Yaşar', author='Lev Tolstoy', source='İnsan Ne İle Yaşar', image='tolstoy/assets/img/barefoot.jpg', crop=(0.5, 0.32, 1.0), text='İnsan bir yıllık hazırlık yapıyor, oysa akşama kadar yaşamayacağını bilmiyor.', original='Человек на год запасается, а не знает, что не будет жив до вечера.', note="(Ölüm meleğini gören Mihail'in, bir yıl dayanacak çizme ısmarlayan zengin adam için düşündükleri.)", credit='Portre: İlya Repin, Yalınayak Tolstoy (1901), Wikimedia Commons, kamu malı.'),
    dict(id='cervantes_kendini', batch=12, title='Kendini tanımak en zor bilgidir | Cervantes, Don Kişot', author='Miguel de Cervantes', source='Don Kişot', image='quotes/assets/img/cervantes.jpg', pad=-0.075, text_cy=1200, trim_bottom=0.1, text='Gözünü kim olduğuna dik ve kendini tanımaya çalış; bu, akla gelebilecek en zor bilgidir. Kendini tanırsan, öküze denk olmak isteyen kurbağa gibi şişinmezsin.', original='Has de poner los ojos en quien eres, procurando conocerte a ti mismo, que es el más difícil conocimiento que puede imaginarse. Del conocerte saldrá el no hincharte como la rana que quiso igualarse con el buey.', note="(Don Kişot'un, vali olmaya giden Sancho'ya öğütlerinden.)"),
    dict(id='sabahattinali_ruhum', batch=12, title='Benim bir de ruhum olduğunu öğrettin | Sabahattin Ali, Kürk Mantolu Madonna', author='Sabahattin Ali', source='Kürk Mantolu Madonna', image='sabahattinali/assets/img/portrait.jpg', crop=(0.385, 0.5, 0.39), text='Tesadüf seni önüme çıkarmasaydı, gene aynı şekilde, fakat her şeyden habersiz, yaşayıp gidecektim. Sen bana, dünyada başka türlü bir hayatın da mevcut olduğunu, benim bir de ruhum bulunduğunu öğrettin.'),
    # ---- 13. parti: kullanıcının istediği dizeler. Sosyal medyada Nazım Hikmet'e (ayrıca Pablo Neruda'ya, Cenap Şahabettin'e)
    # atfediliyor; hiçbir kaynak hangi şiirde ya da kitapta geçtiğini göstermiyor. Bu yüzden videoda yazar adı yok.
    dict(id='siir_bensizlik', batch=13, title='Bir gün bensizlik çalar kapını… | Yazarı kim?', author='', source='', image='quotes/assets/img/hammershoi_kapi1905.jpg', crop=(0.37, 0.5, 1.0), text_cy=1170, fade=0.34, text='Bir gün bensizlik çalar kapını.\nBenli dünleri düşünür, avunursun…\nSanma ki yalanlar içinde,\nben gibi bir doğru bulursun…', note='Bu dizeler sosyal medyada başta Nazım Hikmet olmak üzere farklı şairlere atfediliyor, ama hangi şiirde ya da kitapta geçtiği bilinmiyor; yazarı belirsiz. Yazarını biliyorsanız yorumlarda paylaşabilirsiniz.', credit='Görsel: Vilhelm Hammershøi, Açık Kapılar (1905), Wikimedia Commons, kamu malı.'),
    # ---- 14. parti: kullanıcının istediği söz. Monte Kristo Kontu, 17. bölüm ("La chambre de l'abbé"): "Si vous voulez
    # découvrir le coupable, cherchez d'abord celui à qui le crime commis peut être utile!" (80. bölümde de tekrarlanır)
    dict(id='dumas_suclu', batch=14, title='Suçluyu bulmak istiyorsanız… | Dumas, Monte Kristo Kontu', author='Alexandre Dumas', source='Monte Kristo Kontu', image='dumas/assets/img/faria.jpg', crop=(0.445, 0.5, 1.0), upright=True, text='Suçluyu bulmak istiyorsanız,\nönce işlenen suçun kime\nyaradığını araştırın.',
         note=(  # kullanıcı uzun açıklama istedi
             "Bu öğüt Monte Kristo Kontu'nun 17. bölümünde, If Şatosu'nun zindanında veriliyor. Genç denizci Edmond Dantès, "
             "Firavun gemisine kaptan olacağı ve sevdiği Mercédès'le evleneceği gün, isimsiz bir ihbar mektubuyla Bonapartçı "
             "ajan olmakla suçlanıp tutuklanır. Savcı yardımcısı Villefort onu yargılamadan zindana kapattırır. Dantès "
             "yıllarca, neden orada olduğunu bilmeden yaşar.\n\n"
             "Bir gün hücresinin taşları arasından bir adam çıkar: yıllardır kaçmak için tünel kazan, herkesin deli sandığı "
             "Rahip Faria. Faria, Dantès'in hikâyesini dinler ve ona bu ilkeyi öğretir: Senin ortadan kaybolman kimin işine "
             "yarardı?\n\n"
             "Cevaplar birer birer ortaya çıkar. Gemideki muhasebeci Danglars, Dantès'in kaptan olmasını çekemiyordu. "
             "Fernand, Mercédès'e âşıktı. Villefort ise Dantès'in Elba Adası'ndan getirdiği mektubun kendi babası Noirtier'ye "
             "yazıldığını görünce kariyerini korumak için mektubu yakmış, mektubun kime yazıldığını bilen Dantès'i de bu "
             "yüzden zindana göndermişti. Faria ona bunları anlattığına pişman olur, çünkü Dantès'in yüreğine yeni bir tutku "
             "ektiğini anlar: intikam.\n\n"
             "Bu düşünce Dumas'dan çok daha eski. Romalı hatip Cicero, ünlü yargıç Lucius Cassius'un davalarda hep "
             "“Cui bono?”, yani “Kimin işine yaradı?” diye sorduğunu anlatır. Bu soru bugün de polisiye romanlardan gerçek "
             "soruşturmalara kadar en çok sorulan sorulardan biri. Dumas da aynı ilkeye romanın ilerleyen bölümlerinde, "
             "Villefort'un evindeki zehirlenmelerin ardındaki kişi aranırken yeniden başvurur.\n\n"
             "Dumas, Monte Kristo Kontu'nu 1844-1846 yılları arasında bir gazetede tefrika olarak yayımladı. Dantès 14 yıl "
             "zindanda kalır; Faria'dan diller, tarih ve bilim öğrenir. Faria ölünce onun cesedinin yerine çuvala girip "
             "denize atılarak kaçar ve Faria'nın sırrını verdiği hazineyle Monte Kristo Kontu olarak geri döner. Rahip "
             "Faria'nın adı da gerçek bir kişiden geliyor: hipnoz çalışmalarının öncülerinden, Goa doğumlu rahip José "
             "Custódio de Faria.\n\n"
             "Romanın son sayfasındaki şu söz de en az bu öğüt kadar ünlüdür: “İnsan bilgeliğinin tamamı şu iki kelimede "
             "saklıdır: Beklemek ve umut etmek!”\n\n"
             "Sizce suçluyu bulmanın en güvenilir yolu bu mu? Düşüncelerinizi yorumlarda paylaşabilirsiniz. Edebiyatın "
             "unutulmaz sözleri ve yazarların hayat hikâyeleri için kanala abone olabilirsiniz."),
         credit='Görsel: Rahip Faria ve Edmond Dantès, Monte Kristo Kontu için gravür, Wikimedia Commons, kamu malı.'),
    # ---- 15. parti: @keremkayval kanalının alıntı Shorts'larından (ilk sayfadaki 48 video), kaynağı eserin metninde
    #      doğrulananlar, bizim tarzımızda. Kanalda yanlış kişiye atfedilen ya da eserde bulunmayan sözlerde gerçek
    #      kaynaktaki metin kullanıldı ve açıklamada belirtildi. Doğrulanamayanlar (Bukowski, Jung, Hölderlin, Steinbeck,
    #      Lao Tzu, Buda, Twain'e atfedilen sözler vb.) alınmadı.
    dict(id='epiktetos_hakaret', batch=15, title='Seni kızdıran, kendi yargındır | Epiktetos, El Kitabı', author='Epiktetos', source='El Kitabı',
         image='quotes/assets/img/epiktetos.jpg', crop=(0.6, 0.46, 0.7),
         text='Unutma: Sana hakaret eden, sana söven ya da seni döven kişi değildir; bunları hakaret sayan yargındır. '
              'Biri seni kızdırdığında bil ki seni kızdıran, kendi düşüncendir.',
         original='Μέμνησο, ὅτι οὐχ ὁ λοιδορῶν ἢ ὁ τύπτων ὑβρίζει, ἀλλὰ τὸ δόγμα τὸ περὶ τούτων ὡς ὑβριζόντων. '
                  'ὅταν οὖν ἐρεθίσῃ σέ τις, ἴσθι, ὅτι ἡ σή σε ὑπόληψις ἠρέθικε.',
         note="(El Kitabı, 20. bölüm. Sosyal medyada Marcus Aurelius'a atfedilen “Bir hakaretin sizi rahatsız ettiği ya da bir "
              "övgünün sizi sevindirdiği anda hâlâ bir kölesiniz” sözü Marcus Aurelius'un Düşünceler'inde geçmiyor. Aynı "
              "düşünce, Marcus Aurelius'un da okuduğu Epiktetos'ta var.)",
         credit="Görsel: El Kitabı'nın 1715 Oxford baskısındaki Epiktetos gravürü, Wikimedia Commons, kamu malı."),
    dict(id='marcus_ovgu', batch=15, title='Övülen şey daha iyi olmaz | Marcus Aurelius, Düşünceler', author='Marcus Aurelius', source='Düşünceler',
         image='quotes/assets/img/marcus_aurelius.jpg', crop=(0.5, 0.45, 0.9),
         text='Herhangi bir biçimde güzel olan her şey kendiliğinden güzeldir ve kendi içinde tamamlanır; övgü onun bir parçası değildir. '
              'Övülen şey, övüldüğü için ne daha kötü olur ne de daha iyi.',
         original='Πᾶν τὸ καὶ ὁπωσοῦν καλὸν ἐξ ἑαυτοῦ καλόν ἐστι καὶ ἐφ᾽ ἑαυτὸ καταλήγει, οὐκ ἔχον μέρος ἑαυτοῦ τὸν ἔπαινον· '
                  'οὔτε γοῦν χεῖρον ἢ κρεῖττον γίνεται τὸ ἐπαινούμενον.',
         note="(Düşünceler, 4. kitap, 20. bölüm. Sosyal medyada “İnsanların seni kötülemesi seni daha kötü biri yapmaz, seni "
              "övmeleri de daha iyi yapmaz” diye dolaşan sözün kaynağı bu bölüm; Marcus Aurelius burada övgüden söz ediyor.)",
         credit='Görsel: Marcus Aurelius büstü, Glyptothek, Münih; Wikimedia Commons, kamu malı.'),
    dict(id='marcus_yasamak', batch=15, title='Ölümden değil, hiç yaşamamaktan kork | Marcus Aurelius', author='Marcus Aurelius', source='Düşünceler',
         image='quotes/assets/img/marcus_aurelius.jpg', crop=(0.5, 0.3, 0.6),
         text='Bir gün yaşamaya son vereceğin için değil de doğaya uygun yaşamaya hiç başlamamış olmaktan korkarsan, '
              'seni var eden evrene layık bir insan olursun.',
         original='…μὴ τὸ παύσασθαί ποτε τοῦ ζῆν φοβηθῇς, ἀλλὰ τὸ μηδέποτε ἄρξασθαι κατὰ φύσιν ζῆν, '
                  'ἔσῃ ἄνθρωπος ἄξιος τοῦ γεννήσαντος κόσμου…',
         note="(Düşünceler, 12. kitap, 1. bölüm. Sosyal medyada Marcus Aurelius'a atfedilen “Düşman olan ölüm değildir, boşa "
              "harcanmış bir yaşamdır” sözü Düşünceler'de bu biçimde geçmiyor; ona en yakın yer bu cümle.)",
         credit='Görsel: Marcus Aurelius büstü, Glyptothek, Münih; Wikimedia Commons, kamu malı.'),
    dict(id='freud_olum', batch=15, title='Kimse kendi ölümüne inanmaz | Sigmund Freud', author='Sigmund Freud', source='Savaş ve Ölüm Üzerine, 1915',
         image='quotes/assets/img/freud.jpg', crop=(0.5, 0.5, 1.0),
         text='Aslında hiç kimse kendi ölümüne inanmaz; başka bir deyişle, bilinçdışında her birimiz ölümsüz olduğumuza inanırız.',
         original='Im Grunde glaube niemand an seinen eigenen Tod, oder, was dasselbe ist: '
                  'im Unbewußten sei jeder von uns von seiner Unsterblichkeit überzeugt.',
         note="(“Savaş ve Ölüm Üzerine Güncel Düşünceler”, 1915. Sosyal medyada Freud'a atfedilen “İnsan öleceğini bilerek "
              "yaşamıyor, yaşayacağını sanarak ölüyor” sözü Freud'un eserlerinde geçmiyor. Ona en yakın düşünce, Freud'un "
              "Birinci Dünya Savaşı başladıktan altı ay sonra yazdığı bu denemede.)",
         credit='Portre: Max Halberstadt, Wikimedia Commons, kamu malı.'),
    dict(id='cioran_surmene', batch=15, title='Hiçbir şey başaramadan, tükenmiş olarak ölmek | Cioran', author='Emil Cioran', source='',
         image='quotes/assets/img/millet_capali.jpg', crop=(0.5, 0.5, 0.45),
         text='Hiçbir şey başaramamış olmak ve aşırı çalışmaktan tükenmiş olarak ölmek.',
         original="N'avoir rien accompli et mourir en surmené.",
         note="(Romanya doğumlu Fransız düşünür Emil Cioran'ın aforizmalarından.)",
         credit="Görsel: Jean-François Millet, Çapalı Adam (1860–62), Wikimedia Commons, kamu malı."),
    dict(id='kant_yildizli', batch=15, title='Üstümde yıldızlı gök, içimde ahlak yasası | Kant', author='Immanuel Kant', source='Pratik Aklın Eleştirisi',
         image='quotes/assets/img/kant.jpg', crop=(0.5, 0.5, 1.0),
         text='İki şey, üzerlerinde ne kadar sık ve uzun düşünürsem, içimi o kadar yeni ve artan bir hayranlık ve saygıyla '
              'dolduruyor: üstümdeki yıldızlı gök ve içimdeki ahlak yasası.',
         original='Zwei Dinge erfüllen das Gemüt mit immer neuer und zunehmender Bewunderung und Ehrfurcht, je öfter und '
                  'anhaltender sich das Nachdenken damit beschäftigt: der bestirnte Himmel über mir und das moralische Gesetz in mir.',
         note="(Pratik Aklın Eleştirisi'nin “Sonuç” bölümünün ilk cümlesi, 1788.)",
         credit='Portre: Johann Gottlieb Becker, Wikimedia Commons, kamu malı.'),
    dict(id='seneca_ikisey', batch=15, title='Kesip atman gereken iki şey | Seneca', author='Seneca', source="Lucilius'a Mektuplar",
         image='quotes/assets/img/seneca.jpg', crop=(0.55, 0.547, 0.62),
         text='Şu iki şeyi kesip atmak gerekir: gelecekteki acının korkusunu ve geçmişteki acının hatırasını. '
              'Geçmişteki artık beni ilgilendirmiyor, gelecekteki ise henüz ilgilendirmiyor.',
         original='Circumcidenda ergo duo sunt, et futuri timor et veteris incommodi memoria: hoc ad me iam non pertinet, illud nondum.',
         note="(78. mektup. Seneca bu satırları hastalığa ve acıya katlanmak üzerine yazıyor.)",
         credit='Görsel: Andries Vaillant, Seneca büstü gravürü (1680), Wikimedia Commons, kamu malı.'),
    dict(id='seneca_ates', batch=15, title='Ateş altını sınar | Seneca', author='Seneca', source='De Providentia',
         image='quotes/assets/img/seneca.jpg', crop=(0.5, 0.35, 0.62),
         text='Ateş altını sınar, sıkıntı da yiğit insanları.',
         original='Ignis aurum probat, miseria fortes viros.',
         note="(De Providentia, 5. bölüm. Seneca bu kısa denemede, ilahi bir düzen varsa iyi insanların başına neden kötü "
              "şeyler geldiğini tartışıyor.)",
         credit='Görsel: Andries Vaillant, Seneca büstü gravürü (1680), Wikimedia Commons, kamu malı.'),
    dict(id='nietzsche_orman', batch=15, title='Karanlığımdan korkmayan gülleri bulur | Nietzsche', author='Friedrich Nietzsche', source='Böyle Buyurdu Zerdüşt',
         image='dostoyevski/assets/img/nietzsche.jpg', crop=(0.45, 0.5, 1.0),
         text='Ben bir ormanım, karanlık ağaçlarla dolu bir geceyim: ama karanlığımdan korkmayan, '
              'servilerimin altında gül yamaçları da bulur.',
         original='Ich bin ein Wald und eine Nacht dunkler Bäume: doch wer sich vor meinem Dunkel nicht scheut, '
                  'der findet auch Rosenhänge unter meinen Cypressen.',
         note="(“Dans Şarkısı” bölümünde Zerdüşt'ün, ormanda dans eden kızlara söyledikleri.)",
         credit='Portre: Gustav-Adolf Schultze (1882), Wikimedia Commons, kamu malı.'),
    dict(id='descartes_cehalet', batch=15, title='Öğrendikçe cehaletimi keşfettim | Descartes', author='René Descartes', source='Yöntem Üzerine Konuşma',
         image='quotes/assets/img/descartes.jpg', crop=(0.52, 0.46, 0.6),
         text='Öyle çok şüphe ve yanılgı içinde buluyordum ki kendimi, öğrenmeye çalışmaktan tek kazancım, '
              'cehaletimi gitgide daha çok keşfetmek olmuş gibi geliyordu bana.',
         original="Car je me trouvais embarrassé de tant de doutes et d'erreurs, qu'il me semblait n'avoir fait autre profit, "
                  "en tâchant de m'instruire, sinon que j'avais découvert de plus en plus mon ignorance.",
         note="(Yöntem Üzerine Konuşma'nın ilk bölümü, 1637: Descartes okul yıllarını anlatıyor.)",
         credit="Portre: Frans Hals'e atfedilen tablo, Wikimedia Commons, kamu malı."),
    dict(id='pascal_guc', batch=15, title='Güçlü olanı adil kıldık | Pascal, Düşünceler', author='Blaise Pascal', source='Düşünceler',
         image='quotes/assets/img/pascal.jpg', crop=(0.5, 0.42, 0.8),
         text='Adil olanı güçlü kılamadığımız için, güçlü olanı adil kıldık.',
         original='Et ainsi, ne pouvant faire que ce qui est juste fût fort, on a fait que ce qui est fort fût juste.'),
    dict(id='cicero_hafiza', batch=15, title='Ölülerin hayatı yaşayanların hafızasındadır | Cicero', author='Cicero', source='Philippica IX',
         image='quotes/assets/img/cicero.jpg', crop=(0.5, 0.5, 0.55),
         text='Çünkü ölülerin hayatı, yaşayanların hafızasına emanettir.',
         original='Vita enim mortuorum in memoria est posita vivorum.',
         note="(Cicero bunu MÖ 43'te, Antonius'a elçi olarak gönderildiği sırada ölen Servius Sulpicius için Senato'dan "
              "bir heykel dikilmesini isterken söylüyor.)",
         credit='Görsel: Cicero büstü, Capitolini Müzeleri, Roma (fotoğraf: Wilfredo Rodríguez); Wikimedia Commons, CC0.'),
    dict(id='tolstoy_degismek', batch=15, title='Kimse kendini değiştirmeyi düşünmüyor | Tolstoy', author='Lev Tolstoy', source='Üç Reform Yöntemi, 1900',
         image='tolstoy/assets/img/prokudin_study.jpg', crop=(0.45, 0.47, 0.4),
         text='Oysa dünyamızda herkes insanlığı değiştirmeyi düşünüyor, ama kimse kendini değiştirmeyi düşünmüyor.',
         note="(Tolstoy'un “Üç Reform Yöntemi” adlı denemesinden. Söz sosyal medyada çoğunlukla “Herkes dünyayı değiştirmeyi "
              "düşünüyor” diye dolaşıyor; Tolstoy'un cümlesinde “dünya” değil “insanlık” geçiyor.)",
         credit="Çeviri: Yazarım Kimdir (denemenin 1900 tarihli İngilizce yayımından). "
                "Görsel: Sergey Prokudin-Gorski, Tolstoy çalışma odasında (1908), Wikimedia Commons, kamu malı."),
    dict(id='voltaire_hakli', batch=15, title='Haklı olmak bazen tehlikelidir | Voltaire', author='Voltaire', source='XIV. Louis Çağı',
         image='quotes/assets/img/voltaire.jpg', crop=(0.5, 0.42, 0.8),
         text='İtibarlı kişilerin yanıldığı konularda haklı olmak tehlikelidir.',
         original="Il est dangereux d'avoir raison dans des choses où des hommes accrédités ont tort.",
         note="(Söz sosyal medyada çoğu zaman “Hükümet haksız olduğunda haklı olmak tehlikelidir” diye dolaşıyor; "
              "Voltaire'in cümlesinde hükümet değil, “itibarlı kişiler” geçiyor.)",
         credit='Portre: Nicolas de Largillière atölyesi, Wikimedia Commons, kamu malı.'),
    # ---- 16. parti: YouTube'da çok izlenen alıntı Shorts'larından (bu sözlerin videoları 42 bin ile 424 bin arası
    #      izlendi), kaynağı eserin metninde doğrulananlar. Videolarda yanlış ya da eksik aktarılan sözlerde eserdeki metin kullanıldı ve
    #      açıklamada belirtildi. Kaynağı bulunamayanlar (Hugo'ya atfedilen "Ağlamak için gözden yaş mı akmalı",
    #      Kafka'nın "on bin aptal", Goethe'nin "yapayalnız hissettiren insanlar" sözleri vb.) alınmadı.
    dict(id='dostoyevski_bilinc', batch=16, title='Fazla bilinçli olmak bir hastalıktır | Dostoyevski, Yeraltından Notlar',
         author='Fyodor Dostoyevski', source='Yeraltından Notlar',
         image='dostoyevski/assets/img/dost1863.jpg', crop=(0.56, 0.48, 0.5),
         text='Yemin ederim baylar, fazla bilinçli olmak bir hastalıktır; gerçek, tam anlamıyla bir hastalık. '
              'İnsanın gündelik hayatı için sıradan bir insan bilinci fazlasıyla yeterdi.',
         original='Клянусь вам, господа, что слишком сознавать — это болезнь, настоящая, полная болезнь. '
                  'Для человеческого обихода слишком было бы достаточно обыкновенного человеческого сознания…',
         note="(Yeraltından Notlar, birinci bölüm, II. Söz sosyal medyada çoğu zaman “fazla anlamak” üzerine bir söz "
              "olarak paylaşılıyor; Dostoyevski'nin cümlesinde “fazla bilinçli olmak” geçiyor.)",
         credit='Portre: Dostoyevski, 1863 fotoğrafı, Wikimedia Commons, kamu malı.'),
    dict(id='dostoyevski_vicdan', batch=16, title='Vicdanı olan acı çeker | Dostoyevski, Suç ve Ceza',
         author='Fyodor Dostoyevski', source='Suç ve Ceza',
         image='dostoyevski/assets/img/perov.jpg', crop=(0.46, 0.46, 0.62),
         text='Vicdanı olan, hatasını anladığında acı çeker. Bu onun cezasıdır, kürek cezasının yanı sıra.',
         original='Кто имеет совесть, тот страдает, сознавая ошибку. Это наказание ему, — опричь каторги.',
         note="(Suç ve Ceza, üçüncü bölüm, 5. kısım; Raskolnikov'un sözü. Sosyal medyada “İnsanın vicdanı varsa, "
              "hatasının cezasını çeker. Hapishane burasıdır işte.” diye dolaşıyor; “Hapishane burasıdır işte” kısmı "
              "romanda yok.)",
         credit='Portre: Vasili Perov (1872), Tretyakov Galerisi; Wikimedia Commons, kamu malı.'),
    dict(id='tolstoy_itiraf', batch=16, title='İyi olmak istedim, alay ettiler | Tolstoy, İtiraflarım',
         author='Lev Tolstoy', source='İtiraflarım',
         image='quotes/assets/img/tolstoy_repin.jpg', crop=(0.5, 0.42, 0.9),
         text='Ne zaman en içten isteğimi, ahlaken iyi bir insan olmak istediğimi göstermeye çalıştıysam, aşağılama ve '
              'alayla karşılaştım; kendimi çirkin tutkulara bıraktığım anda ise övüldüm, cesaretlendirildim.',
         original='Всякий раз, когда я пытался выказывать то, что составляло самые задушевные мои желания, — то, что я '
                  'хочу быть нравственно хорошим, я встречал презрение и насмешки; а как только я предавался гадким '
                  'страстям, меня хвалили и поощряли.',
         note="(İtiraflarım, II. bölüm. Tolstoy bu kitabı 1879–1880'de, elli yaşlarındayken yaşadığı derin bir "
              "bunalımın içinde yazdı.)",
         credit='Portre: İlya Repin (1887), Wikimedia Commons, kamu malı.'),
    dict(id='cehov_yalnizlik', batch=16, title='Yalnızlıktan korkuyorsanız evlenmeyin | Çehov', author='Anton Çehov',
         source='Not Defteri', image='quotes/assets/img/chekhov2.jpg', pad=-0.03, text_cy=1180,
         text='Yalnızlıktan korkuyorsanız evlenmeyin.',
         original='Если боитесь одиночества, то не женитесь.',
         note="(Çehov'un birinci not defterinden. Sosyal medyada Çehov'a atfedilen “Ben kırk sekiz yaşında evlendim… "
              "hiç evlenmemem gerekirmiş” sözü ise ona ait değil: Çehov 1901'de, 41 yaşında evlendi ve 44 yaşında öldü.)",
         credit='Portre: Çehov, 1889 fotoğrafı, Wikimedia Commons, kamu malı.'),
    dict(id='wilde_yasamak', batch=16, title='Çoğu insan yalnızca var olur | Oscar Wilde', author='Oscar Wilde',
         source='Sosyalizm Altında İnsanın Ruhu',
         image='wilde/assets/img/sarony_seated.jpg', crop=(0.55, 0.45, 0.75),
         text='Yaşamak, dünyadaki en nadir şeydir. Çoğu insan var olur, o kadar.',
         original='To live is the rarest thing in the world. Most people exist, that is all.',
         note='(Sosyalizm Altında İnsanın Ruhu, 1891.)',
         credit='Portre: Napoleon Sarony (1882), Wikimedia Commons, kamu malı.'),
    dict(id='wilde_dikkatsizlik', batch=16, title='İkisini birden kaybetmek dikkatsizliktir | Oscar Wilde',
         author='Oscar Wilde', source='Önemli Olan Ciddi Olmak',
         image='wilde/assets/img/sarony_01.jpg', pad=-0.03, trim_bottom=0.13, text_cy=1180,
         text='Anne babanızdan birini kaybetmek, Bay Worthing, bir talihsizlik sayılabilir; ikisini birden kaybetmek ise '
              'dikkatsizliğe benziyor.',
         original='To lose one parent, Mr. Worthing, may be regarded as a misfortune; to lose both looks like carelessness.',
         note="(Önemli Olan Ciddi Olmak, 1. perde. Annesini de babasını da kaybettiğini söyleyen Jack Worthing'e "
              "Lady Bracknell'in cevabı; oyunun en çok alıntılanan repliklerinden biri.)",
         credit='Portre: Napoleon Sarony (1882), Wikimedia Commons, kamu malı.'),
    dict(id='seneca_iyilik', batch=16, title='Veren unutmalı, alan unutmamalı | Seneca', author='Seneca',
         source='İyilikler Üzerine', image='quotes/assets/img/seneca.jpg', crop=(0.5, 0.40, 0.8),
         text='İki kişi arasındaki iyiliğin yasası şudur: Biri verdiğini hemen unutmalı, öteki aldığını asla unutmamalı.',
         original='Haec enim beneficii inter duos lex est: alter statim oblivisci debet dati, alter accepti numquam.',
         note="(De Beneficiis, yani İyilikler Üzerine, 2. kitap, 10. bölüm. Sosyal medyada “İyilik yapmanın yasası "
              "basittir: Veren unutmalı, alan ömür boyu hatırlamalıdır.” diye dolaşıyor.)",
         credit='Görsel: Andries Vaillant, Seneca büstü gravürü (1680), Wikimedia Commons, kamu malı.'),
    dict(id='seneca_ozgurluk', batch=16, title="Özgürlük nedir? | Seneca, Lucilius'a Mektuplar", author='Seneca',
         source="Lucilius'a Mektuplar", image='quotes/assets/img/seneca_rubens.jpg', crop=(0.5, 0.20, 0.30),
         text='Özgürlük nedir, diye mi soruyorsun? Hiçbir şeyin, hiçbir zorunluluğun, hiçbir rastlantının kölesi '
              'olmamak; talihle eşit koşullarda yüzleşmek.',
         original='Quaeris quid sit libertas? Nulli rei servire, nulli necessitati, nulli casui, fortunam in aequum deducere.',
         note="(Lucilius'a Mektuplar, 51. mektup. Sosyal medyada Seneca'ya atfedilen “Gerçek özgürlük, hiçbir şeye muhtaç "
              "olmamaktır” sözü bu cümlenin serbest bir yorumu; Seneca'nın kendi tanımı yukarıdaki.)",
         credit="Görsel: Peter Paul Rubens, Ölen Seneca (yaklaşık 1615), Alte Pinakothek, Münih; Wikimedia Commons, kamu malı."),
    dict(id='schopenhauer_arzu', batch=16, title='Gerçekleşen her dileğe karşılık on dilek | Schopenhauer',
         author='Arthur Schopenhauer', source='İsteme ve Tasarım Olarak Dünya',
         image='quotes/assets/img/schopenhauer.jpg', crop=(0.5, 0.45, 1.0),
         text='Gerçekleşen her dileğe karşılık en az on dilek gerçekleşmeden kalır. Üstelik arzu uzun sürer, istekler '
              'sonsuza uzanır; doyum ise kısa ve kıttır.',
         original='Jedoch gegen einen Wunsch, der erfüllt wird, bleiben wenigstens zehn versagt: ferner, das Begehren '
                  'dauert lange, die Forderungen gehen ins Unendliche; die Erfüllung ist kurz und kärglich gemessen.',
         note='(İsteme ve Tasarım Olarak Dünya, 1. cilt, § 38.)',
         credit='Portre: J. Schäfer (1859), Wikimedia Commons, kamu malı.'),
    dict(id='schopenhauer_deha', batch=16, title='En çok acı çeken dâhidir | Schopenhauer',
         author='Arthur Schopenhauer', source='İsteme ve Tasarım Olarak Dünya',
         image='quotes/assets/img/schopenhauer_ruhl.jpg', crop=(0.5, 0.40, 1.0), text_cy=1200,
         text='Bilgi netleştikçe, bilinç yükseldikçe acı da artar. İnsan ne kadar açık görüyor, ne kadar zekiyse o kadar '
              'çok acı çeker: İçinde dehanın yaşadığı kişi, en çok acı çekendir.',
         original='In dem Maaße also, wie die Erkenntniß zur Deutlichkeit gelangt, das Bewußtseyn sich steigert, wächst '
                  'auch die Quaal … je deutlicher erkennend, je intelligenter der Mensch ist: der, in welchem der Genius '
                  'lebt, leidet am meisten.',
         note="(İsteme ve Tasarım Olarak Dünya, 1. cilt, § 56. Sosyal medyada bu söze eklenen “Bilgisini artıran, acısını "
              "da artırır” kısmı Schopenhauer'in değil; Eski Ahit'teki Vaiz kitabından, 1:18.)",
         credit='Portre: Ludwig Sigismund Ruhl, genç Schopenhauer (1815), Wikimedia Commons, kamu malı.'),
    dict(id='nietzsche_yalnizlik', batch=16, title='Birinin yalnızlığı hastanın kaçışıdır | Nietzsche, Zerdüşt',
         author='Friedrich Nietzsche', source='Böyle Buyurdu Zerdüşt',
         image='dostoyevski/assets/img/nietzsche.jpg', crop=(0.45, 0.5, 1.0),
         text='Birinin yalnızlığı hastanın kaçışıdır; ötekinin yalnızlığı ise hastalardan kaçış.',
         original='Des einen Einsamkeit ist die Flucht des Kranken; des andern Einsamkeit die Flucht vor den Kranken.',
         note='(Böyle Buyurdu Zerdüşt, üçüncü kitap, “Zeytin Dağında” bölümü.)',
         credit='Portre: Gustav-Adolf Schultze (1882), Wikimedia Commons, kamu malı.'),
    dict(id='marcus_komsu', batch=16, title='Başkalarının aklından geçeni kollama | Marcus Aurelius',
         author='Marcus Aurelius', source='Düşünceler',
         image='quotes/assets/img/marcus_aurelius.jpg', crop=(0.5, 0.45, 0.9),
         text='Her şeyin çevresinde dönüp dolaşan, komşularının ruhundan geçeni tahminlerle bulmaya çalışan, ama '
              'içindeki tanrısal ruha yönelmenin ve ona içtenlikle hizmet etmenin yettiğini fark etmeyen insandan daha '
              'zavallısı yoktur.',
         original='Οὐδὲν ἀθλιώτερον τοῦ πάντα ἐν κύκλῳ ἐκπεριερχομένου … καὶ τὰ ἐν ταῖς ψυχαῖς τῶν πλησίον διὰ '
                  'τεκμάρσεως ζητοῦντος, μὴ αἰσθομένου δέ, ὅτι ἀρκεῖ πρὸς μόνῳ τῷ ἔνδον ἑαυτοῦ δαίμονι εἶναι καὶ '
                  'τοῦτον γνησίως θεραπεύειν.',
         note="(Düşünceler, 2. kitap, 13. bölüm. Marcus Aurelius'un Pindaros'tan aktardığı kısa bir dize çıkarıldı.)",
         credit='Görsel: Marcus Aurelius büstü, Glyptothek, Münih; Wikimedia Commons, kamu malı.'),
]
