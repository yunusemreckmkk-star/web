"""Quote Shorts: 10-second vertical videos, a faded sepia portrait of the author and one quote on it.

Rendered by tools/quote_short.py. No sound: the channel adds its own music when uploading.
Russian and French quotes are our own translations from the original texts (no translator's copyright).
Every author here is in the public domain.

image: path under projects/   crop: (centre x, centre y, width) as fractions of the image; the 9:16 window is cut there
"""
BEATS = []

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
]
