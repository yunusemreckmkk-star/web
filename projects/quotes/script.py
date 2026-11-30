"""Quote Shorts: 10-second vertical videos, a faded sepia portrait of the author and one quote on it.

Rendered by tools/quote_short.py. No sound: the channel adds its own music when uploading.
Russian and French quotes are our own translations from the original texts (no translator's copyright).
Every author here is in the public domain.

image: path under projects/   crop: (centre x, centre y, width) as fractions of the image; the 9:16 window is cut there
"""
BEATS = []
HANDLE = "@yazarimkimdir"     # shown under every quote; change here and re-render if the handle differs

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
]
