"""Video içerikleri. Yeni video eklemek için listeye bir sözlük ekleyin.

- Şiir için "stanzas" (kıtalar), alıntı için "text" kullanın.
- *yıldız* arasındaki kelimeler vurgu rengiyle yazılır.
- theme: rain | paper | gold | whitenight
- music: rain | paper | hicaz | musicbox

Telif notu: Seçilen eserlerin yazarları 70 yılı aşkın süre önce vefat etmiştir
(kamu malı). Tolstoy ve Dostoyevski alıntıları bu proje için çevrilmiştir.
"""

VIDEOS = [
    {
        "slug": "01_orhan_veli_anlatamiyorum",
        "label": "Şiir",
        "author": "Orhan Veli Kanık",
        "work": "Anlatamıyorum",
        "theme": "rain",
        "music": "rain",
        "seed": 3,
        "stanzas": [
            ["Ağlasam sesimi duyar mısınız,", "Mısralarımda;", "Dokunabilir misiniz,", "Gözyaşlarıma, ellerinizle?"],
            ["Bilmezdim şarkıların bu kadar güzel,", "Kelimelerinse kifayetsiz olduğunu", "Bu derde düşmeden önce."],
            ["Bir yer var, biliyorum;", "Her şeyi söylemek mümkün;", "Epeyce yaklaşmışım, duyuyorum;", "*Anlatamıyorum.*"],
        ],
    },
    {
        "slug": "02_tolstoy_anna_karenina",
        "label": "Kitaptan Alıntı",
        "author": "Lev Tolstoy",
        "work": "Anna Karenina",
        "theme": "paper",
        "music": "paper",
        "seed": 4,
        "text": "Bütün *mutlu aileler* birbirine benzer; her *mutsuz ailenin* ise kendine göre bir mutsuzluğu vardır.",
        "per_word": 0.38,
        "hold": 6.0,
        "size": 74,
    },
    {
        "slug": "03_yunus_emre_gelin_tanis_olalim",
        "label": "Şiir",
        "author": "Yunus Emre",
        "work": "Gelin Tanış Olalım",
        "theme": "gold",
        "music": "hicaz",
        "seed": 6,
        "size": 78,
        "pace": 1.55,
        "final_hold": 5.0,
        "stanzas": [
            ["Gelin tanış olalım,", "İşi kolay kılalım,", "Sevelim, sevilelim,", "*Dünya kimseye kalmaz.*"],
        ],
    },
    {
        "slug": "04_dostoyevski_beyaz_geceler",
        "label": "Kitaptan Alıntı",
        "author": "Fyodor Dostoyevski",
        "work": "Beyaz Geceler",
        "theme": "whitenight",
        "music": "musicbox",
        "seed": 8,
        "text": "Tanrım!\nKoca *bir dakikalık mutluluk!*\nBir insanın bütün ömrüne\nyetmez mi bu?",
        "per_word": 0.42,
        "hold": 5.5,
        "size": 80,
    },
]
