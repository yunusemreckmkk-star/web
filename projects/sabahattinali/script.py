# -*- coding: utf-8 -*-
"""Sabahattin Ali şiir Shorts'ları (tools/poem_short.py).

Metinler: siir.gen.tr ve antoloji.com karşılaştırılarak alındı; iki kaynak arasında yalnızca dizgi hataları
ayıklandı. Sabahattin Ali 1948'de öldüğü için şiirleri Türkiye'de 2019'dan beri kamu malıdır.
"""
BEATS = []
NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"
PRONOUNCE_WITH_MULTILINGUAL = True
PRONOUNCE = {}

POEMS = [
    {"id": "aldirma_gonul", "title": "Aldırma Gönül", "subtitle": "Hapishane Şarkısı · 5",
     "image": "kogus", "cue": "gazel", "focus": 0.22,
     "stanzas": [
         ["Başın öne eğilmesin", "Aldırma gönül, aldırma", "Ağladığın duyulmasın,", "Aldırma gönül, aldırma"],
         ["Dışarda deli dalgalar", "Gelip duvarları yalar;", "Seni bu sesler oyalar,", "Aldırma gönül, aldırma"],
         ["Görmesen bile denizi,", "Yukarıya çevir gözü:", "Deniz gibidir gökyüzü;", "Aldırma gönül, aldırma"],
         ["Dertlerin kalkınca şaha", "Bir küfür yolla Allah'a", "Görecek günler var daha;", "Aldırma gönül, aldırma"],
         ["Kurşun ata ata biter", "Yollar gide gide biter;", "Ceza yata yata biter;", "Aldırma gönül, aldırma"],
     ],
     "yt_title": "Aldırma Gönül – Sabahattin Ali | Sinop Cezaevi'nde yazılan şiir 🌊",
     "yt_desc": "Sabahattin Ali'nin Sinop Cezaevi'nde yazdığı Hapishane Şarkısı 5, bugün Aldırma Gönül adıyla biliniyor.",
     "tags": ["#SabahattinAli", "#AldırmaGönül", "#şiir", "#edebiyat"]},
    {"id": "hapishane_sarkisi_1", "title": "Hapishane Şarkısı", "subtitle": "1",
     "image": "cell_doors", "cue": "grief", "focus": 0.42, "voice": "fallback",  # William 1. ve 5. dörtlüğü Türkçe okuyamıyor
     "stanzas": [
         ["Göklerde kartal gibiydim.", "Kanatlarımdan vuruldum;", "Mor çiçekli dal gibiydim,", "Bahar vaktinde kırıldım."],
         ["Yar olmadı bana devir,", "Her günüm bir başka zehir;", "Hapishanelerde demir", "Parmaklıklara sarıldım."],
         ["Coşkundum pınarlar gibi,", "Sarhoştum rüzgarlar gibi;", "İhtiyar çınarlar gibi", "Bir gün içinde devrildim."],
         ["Ekmeğim bahtımdan katı,", "Bahtım düşmanımdan kötü;", "Böyle kepaze hayatı", "Sürüklemekten yoruldum."],
         ["Kimseye soramadığım,", "Doyunca saramadığım,", "Görmesem duramadığım", "Nazlı yarimden ayrıldım."],
     ],
     "yt_title": "Göklerde kartal gibiydim… | Sabahattin Ali – Hapishane Şarkısı 1 🦅",
     "yt_desc": "Sabahattin Ali'nin hapishane yıllarından kalan şiirlerinden biri.",
     "tags": ["#SabahattinAli", "#şiir", "#edebiyat", "#HapishaneŞarkısı"]},
    {"id": "kiyamadigim", "title": "Kıyamadığım", "subtitle": "",
     "image": "portrait", "cue": "exile", "focus": 0.3, "shift": 400,
     "stanzas": [
         ["Hey bir zaman bakıp bakıp", "Seyrine doyamadığım!", "Şimdi gurbette bırakıp", "Sesini duyamadığım!"],
         ["Evde kapanıp kaldın mı?", "Seyrana çıkıp güldün mü?", "Başkalarının oldun mu?", "\"Benimsin!\" diyemediğim!"],
         ["Akıtıp gözüm yaşını", "Hatırlarım gülüşünü;", "Kıvırcık saçlı başını", "Göğsüme koyamadığım!"],
         ["Dik yamaçların selisin,", "Sen benden daha delisin,", "Şimdi kimlerin kulusun?", "Başını eğemediğim!"],
         ["Nasıl vurgunum bilirdin,", "Niçin benden yüz çevirdin?", "Kimlerin koynuna girdin?", "Öpmeğe kıyamadığım!"],
     ],
     "yt_title": "Kıyamadığım – Sabahattin Ali | Gurbetten bir aşk şiiri 💔",
     "yt_desc": "Sabahattin Ali'nin en dokunaklı aşk şiirlerinden biri: Kıyamadığım.",
     "tags": ["#SabahattinAli", "#Kıyamadığım", "#aşkşiiri", "#şiir"]},
    {"id": "daglar", "title": "Dağlar", "subtitle": "",
     "image": "taurus1973", "cue": "yayla", "focus": 0.6,
     "stanzas": [
         ["Başım dağ, saçlarım kardır,", "Deli rüzgarlarım vardır,", "Ovalar bana çok dardır,", "Benim meskenim dağlardır."],
         ["Şehirler bana bir tuzak;", "İnsan sohbetleri yasak;", "Uzak olun benden, uzak,", "Benim meskenim dağlardır."],
         ["Kalbime benzer taşları,", "Heybetli öter kuşları,", "Göğe yakındır başları;", "Benim meskenim dağlardır."],
         ["Yarimi ellere verin;", "Sevdamı yellere verin;", "Yelleri bana gönderin;", "Benim meskenim dağlardır."],
         ["Bir gün kadrim bilinirse,", "İsmim ağza alınırsa,", "Yerim soran bulunursa:", "Benim meskenim dağlardır."],
     ],
     "yt_title": "Benim meskenim dağlardır… | Sabahattin Ali – Dağlar 🏔️",
     "yt_desc": "Sabahattin Ali dağlara yazıyor: Benim meskenim dağlardır.",
     "tags": ["#SabahattinAli", "#Dağlar", "#şiir", "#edebiyat"]},
]
