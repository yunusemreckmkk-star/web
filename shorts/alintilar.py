"""En sevilen alıntılar seti: tek sabit görsel (kitap sayfası), sessiz.

Çalıştırma:  python3 make_shorts.py --set=alintilar

Hepsi kamu malı eserlerden. Dostoyevski, Hugo, Kafka ve Zweig alıntıları
bu proje için Türkçeye çevrilmiştir.
"""

_BASE = {"theme": "page", "music": None, "per_word": 0.34, "hold": 5.5, "size": 76, "seed": 4}

VIDEOS = [
    dict(_BASE, slug="01_sait_faik_bir_insani_sevmek", label="Kitaptan Alıntı",
         author="Sait Faik Abasıyanık", work="Alemdağ'da Var Bir Yılan",
         text="Yalnızlık dünyayı\ndoldurmuş.\nSevmek,\n*bir insanı sevmekle*\n*başlar her şey.*"),
    dict(_BASE, slug="02_orhan_veli_istanbulu_dinliyorum", label="Şiir",
         author="Orhan Veli Kanık", work="İstanbul'u Dinliyorum", size=64, max_w=900, pace=1.0, final_hold=5.5,
         stanzas=[["İstanbul'u dinliyorum, *gözlerim kapalı;*", "Önce hafiften bir rüzgâr esiyor;",
                   "Yavaş yavaş sallanıyor", "Yapraklar, ağaçlarda;"]]),
    dict(_BASE, slug="03_dostoyevski_cehennem_nedir", label="Kitaptan Alıntı",
         author="Fyodor Dostoyevski", work="Karamazov Kardeşler", per_word=0.42,
         text="Cehennem nedir?\nArtık *sevememenin*\n*acısıdır.*"),
    dict(_BASE, slug="04_victor_hugo_sevmek", label="Kitaptan Alıntı",
         author="Victor Hugo", work="Sefiller",
         text="Sevmek\nya da sevmiş olmak;\n*bu yeter.*\nArdından başka hiçbir\nşey istemeyin."),
    dict(_BASE, slug="05_kafka_kitap_balta", label="Alıntı",
         author="Franz Kafka", work="Oskar Pollak'a Mektup, 1904",
         text="Bir kitap,\n*içimizdeki donmuş denizi*\n*kıran bir balta*\nolmalıdır."),
    dict(_BASE, slug="06_zweig_bilinmeyen_bir_kadin", label="Kitaptan Alıntı",
         author="Stefan Zweig", work="Bilinmeyen Bir Kadının Mektubu",
         text="Sana bütün hayatımı\nanlatmak istiyorum;\n*seni tanıdığım gün*\n*başlayan* hayatımı."),
]
