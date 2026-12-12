# -*- coding: utf-8 -*-
"""Bu Sözü O Söylemedi: yanlış kişiye mal edilmiş ünlü sözler, beş Short (yardımcılar: tools/beats.py).

Her Short aynı kalıpta:
  1. Kanca (ilk 2 saniye): çelişki tek cümlede ("48 yaşında evlenmiş, 44 yaşında ölmüş").
     İlk karede viral sözün kartı ve kırmızı damga (SAHTE / YANLIŞ İSİM), damga sesiyle.
  2. Viral söz, sonra kanıt: sözün asıl kaynağı ya da hiç var olmadığı.
  3. Ödül: yazarın gerçekte yazdığı cümle (yeşil GERÇEK damgalı kart).
  4. Kapanış cümlesi, Short başa dönünce kancaya bağlanır (bitiş kartı yok).
Kartlar cards.py ile çizilir. Short'lar ayrı ayrı kesilir; bölümler arasındaki sessizlikler,
bir bölümün müziği ötekine taşmasın diye konuldu.

Kaynaklar (doğrulama):
  Çehov: 25 Mayıs 1901'de Olga Knipper'le evlendi, 15 Temmuz 1904'te 44 yaşında öldü.
         Suvorin'e mektup, Melihovo, 23 Mart 1895 (Constance Garnett çevirisi, Project Gutenberg #6408).
  Goethe: söz, World's Greatest Dad (2009, yazan ve yöneten Bobcat Goldthwait) filminde Robin Williams'ın
          canlandırdığı Lance Clayton'ın repliği. Gerçek dizeler: Wilhelm Meisters Lehrjahre, 2. kitap,
          13. bölüm, arpçının şarkısı "Wer sich der Einsamkeit ergibt" (1795).
  Wilde: Hamlet, 1. perde 3. sahne, Polonius'un Laertes'e öğüdü. "These tedious old fools!" 2. perde
         2. sahne; "How now! a rat?" 3. perde 4. sahne.
  Shakespeare: "I always feel happy..." eserlerinde yok (Snopes: False; PolitiFact: Pants on Fire, 2019;
               AAP FactCheck). Gerçek dizeler: All's Well That Ends Well, 2. perde 1. sahne (Helena).
  Aristoteles: "We are what we repeatedly do..." Will Durant, The Story of Philosophy (1926), 2. bölüm.
               Gerçek cümle: Nikomakhos'a Etik II.1 (1103a33-b2); kırlangıç: I.7 (1098a18).
"""
from beats import *  # noqa: F401,F403


def nlines():
    return sum(1 for b in BEATS if b["kind"] in ("line", "quote"))


SPAN = {}


def segment(key, card):
    """Gap that keeps the previous short's music out, then the opening card and its stamp."""
    SIL(2.0)
    MUSIC("deadline", gain=0.9)
    V(card, move="in", zoom=1.05)
    SIL(2.6)
    SFX("stamp", offset=-0.30, gain=1.3)
    SPAN[key] = [nlines(), None]


def close(key):
    SPAN[key][1] = nlines() - 1


# ---------------------------------------------------------------- 1. Çehov: "48 yaşında evlendim"
segment("cehov", "card_cehov")
L("Çehov, 'Ben kırk sekiz yaşında evlendim' demiş. Küçük bir sorun var: Çehov kırk dört yaşında öldü.", pause=0.35)
L("Yüz binlerce kez izlenen bu sözün devamı şöyle: 'Ne geç kalmıştım ne acele etmiştim; hiç evlenmemem gerekirmiş.'", pause=0.4)
V("cehov_olga", move="right", zoom=1.4, focus=(0.5, 0.42))
L("Oysa Çehov, 1901'de, kırk bir yaşında, oyuncu Olga Knipper'le evlendi.")
V("seagull", move="in", focus=(0.42, 0.45), zoom=1.22)
L("Eşi Olga, Moskova'da tiyatroda oynuyordu.")
V("yalta", move="in", focus=(0.3, 0.5), zoom=1.15)
L("Verem hastası Çehov ise Yalta'daydı. Evlilikleri yüzlerce mektupla geçti.")
V("chekhov1889", move="in", zoom=1.08)
L("Peki Çehov evlilik hakkında gerçekte ne yazdı? 1895'te, dostu Suvorin'e gönderdiği bir mektupta:", pause=0.3)
MUSIC("reveal")
V("real_cehov", move="in", zoom=1.05)
Q("Size harika bir koca olacağıma söz veriyorum; ama bana öyle bir eş verin ki, ay gibi, gökyüzümde her gün görünmesin.",
  pause=0.5)
V("cehov_olga", move="in", zoom=1.3, focus=(0.47, 0.36))
L("Altı yıl sonra, tam da böyle bir evlilik yaşadı.", pause=0.3)
close("cehov")

# ---------------------------------------------------------------- 2. Goethe: "yapayalnız hissettiren insanlar"
segment("goethe", "card_goethe")
L("Goethe'nin en çok paylaşılan sözü, Goethe öldükten yüz yetmiş yedi yıl sonra yazıldı.", pause=0.35)
L("Hani şu söz: 'Eskiden derdim ki, insanın başına gelebilecek en kötü şey yapayalnız kalmaktır. Öğrendim ki en kötüsü, "
  "insanı yapayalnız hissettiren insanlarla yaşamaktır.'", pause=0.4)
V("robin", move="in", zoom=1.08)
L("Bu cümle 2009'da bir Amerikan filmi için yazıldı. Filmde bu repliği Robin Williams söylüyor.")
V("goethe_campagna", move="in", focus=(0.27, 0.32), zoom=1.35)
L("Peki Goethe yalnızlık hakkında gerçekte ne yazdı? 1795'te yayımlanan bir romanında, yaşlı bir arpçının şarkısında:",
  pause=0.3)
MUSIC("reveal")
V("real_goethe", move="in", zoom=1.05)
Q("Kendini yalnızlığa veren, ah, çok geçmeden yapayalnız kalır. Herkes yaşar, herkes sever; onu acısıyla baş başa bırakır.",
  pause=0.5)
V("goethe", move="in", zoom=1.08)
L("İki söz de yalnızlığı anlatıyor. Ama o ünlü olanı, Goethe'nin değil.", pause=0.3)
close("goethe")

# ---------------------------------------------------------------- 3. Wilde → Shakespeare: borç öğüdü
segment("wilde", "card_wilde")
L("Oscar Wilde'ın bu sözü, Wilde doğmadan iki yüz elli yıldan fazla önce yazılmıştı.", pause=0.35)
L("Hani şu öğüt: 'Ne borç verin ne de borç alın. Çünkü borç veren, çoğu zaman hem parasını hem arkadaşını kaybeder.'", pause=0.4)
MUSIC("reveal")
V("real_wilde", move="in", zoom=1.05)
L("Bu öğüt, Shakespeare'in Hamlet oyununda geçiyor. Hem de neredeyse kelimesi kelimesine.")
V("polonius", move="in", zoom=1.08)
L("Asıl ilginç olan, Shakespeare'in bu öğüdü kimin ağzına koyduğu: Polonius.")
V("polonius", move="in", focus=(0.3, 0.2), zoom=1.6)
L("Kendini çok bilge sanan, lafı hiç bitmeyen bir saray adamı. Hamlet onun arkasından 'Bu sıkıcı ihtiyar budalalar!' "
  "diye söyleniyor.")
V("hamlet_stabs", move="in", focus=(0.30, 0.40), zoom=1.25)  # Short panel ends on curtain + sword + Hamlet
L("Sonu da meşhur: Perdenin arkasına saklanıp gizlice dinlerken, Hamlet 'Bir fare mi?' diye bağırıp kılıcını perdeye "
  "saplıyor.")
V("shakespeare", move="in", zoom=1.08)
L("Yani bu öğüt, Shakespeare'in alay ettiği bir adamın ağzından çıkıyor.", pause=0.3)
close("wilde")

# ---------------------------------------------------------------- 4. Shakespeare: "Ben hep mutluyum"
segment("shakespeare", "card_shakespeare")
L("Shakespeare'in en çok paylaşılan sözlerinden biri, Shakespeare'in hiçbir eserinde geçmiyor.", pause=0.35)
L("'Ben hep mutluyum, neden biliyor musun? Çünkü hiç kimseden bir şey beklemiyorum.'", pause=0.4)
V("first_folio", move="in", zoom=1.1)
L("Bu cümle ne oyunlarında var ne sonelerinde. Doğruluk kontrolü yapan siteler de, Shakespeare uzmanları da aynı sonuca "
  "vardı.")
V("droeshout", move="in", zoom=1.12)
L("Sözün devamı da ele veriyor: 'Hayat kısa, gülümsemeye devam et.' Bu, dört yüz yıl önceki İngilizce değil; bugünün "
  "motivasyon dili.")
V("helena", move="in", zoom=1.1)
L("Peki Shakespeare beklenti hakkında gerçekte ne yazdı? Sonu İyi Biten İyidir oyununda Helena şöyle der:", pause=0.3)
MUSIC("reveal")
V("real_shakespeare", move="in", zoom=1.05)
Q("Beklenti çoğu zaman boşa çıkar; en çok da en çok vaat ettiği yerde. Ve çoğu zaman, umudun en soğuk, umutsuzluğun en "
  "haklı göründüğü yerde gerçekleşir.", pause=0.5)
V("allswell", move="in", zoom=1.12)
L("Sizce hangisi daha doğru: sahte söz mü, gerçeği mi? Yorumlarda bize yazın.", pause=0.3)
close("shakespeare")

# ---------------------------------------------------------------- 5. Aristoteles → Will Durant
segment("aristo", "card_aristo")
L("Aristoteles'in en ünlü sözü, Aristoteles'ten yirmi iki asır sonra yazıldı.", pause=0.35)
L("'Biz, tekrar tekrar yaptığımız şeyiz. O hâlde mükemmellik bir eylem değil, bir alışkanlıktır.'", pause=0.4)
V("durant1929", move="in", focus=(0.62, 0.45), zoom=1.2)
L("Bu cümleyi, Amerikalı tarihçi Will Durant 1926'da yazdı.")
V("durant1967", move="in", zoom=1.08)
L("Durant, Felsefenin Öyküsü kitabında Aristoteles'in düşüncesini kendi cümleleriyle özetliyordu. Okurlar bu özeti, "
  "Aristoteles'in sözü sandı.")
V("plato_aristotle", move="in", focus=(0.66, 0.35), zoom=1.3)
L("Aristoteles'in kendi cümleleri ise daha somut:", pause=0.3)
MUSIC("reveal")
V("real_aristo", move="in", zoom=1.05)
Q("İnsanlar ev yaparak yapı ustası, lir çalarak lir çalgıcısı olur. Biz de adil davranarak adil, ölçülü davranarak "
  "ölçülü, cesur davranarak cesur oluruz.", pause=0.5)
V("swallow", move="in", zoom=1.12)
L("Bizdeki 'Bir çiçekle bahar olmaz' sözünün bir benzeri de onun kitabında geçer: Bir kırlangıçla bahar gelmez.", pause=0.3)
close("aristo")
SIL(2.0)
END()


# ---------------------------------------------------------------- proje ayarları
PAUSE_SCALE = 0.55
SHOT_MAX = 30.0           # kartlar bölünüp yeniden çerçevelenmesin (geçişte yazı çift görünüyordu)
CLIP_TAIL = 0.06
UNGRADED = [f"{k}_{s}" for k in ("card", "real") for s in ("cehov", "goethe", "wilde", "shakespeare", "aristo")]

# Short'lar: bitiş kartı yok (döngü doğrudan kancaya döner), kanca yazısı ilk karede, belgesel bağlantısı yok.
SHORTS_END_CARD = 0
SHORTS_HOOK_FADE = 0
SHORTS_LEAD = 0.45        # ilk kelimeden önce damga sesine yer
SHORTS_FADE_IN = 0.06
SHORTS_DESC_SUFFIX = ""
YOUTUBE = {"file": "soylemedi"}

# William yabancı isimleri kendi dillerinde okur. Buraya yalnızca okunuş düzeltmeleri girer;
# ekrandaki ve altyazıdaki yazım değişmez.
PRONOUNCE = {"1901'de": "bin dokuz yüz birde", "1895'te": "bin sekiz yüz doksan beşte", "2009'da": "iki bin dokuzda",
             "1795'te": "bin yedi yüz doksan beşte", "1926'da": "bin dokuz yüz yirmi altıda"}
# Foreign names keep the plain capital I in uppercase captions (WILDE, not WİLDE).
LATIN_CAPS = ["Wilde", "Robin", "Williams", "Wilhelm", "Meister", "Knipper", "Polonius", "Will", "William"]

CREDIT = {
    "cehov": "Görseller (Wikimedia Commons): Anton Çehov ve Olga Knipper, 1901 (kamu malı); Çehov Martı'yı Moskova "
             "Sanat Tiyatrosu oyuncularına okuyor, Pyotr Pavlov, 1898 (kamu malı); Yalta'daki Beyaz Daça, JanManu "
             "(CC BY-SA 3.0); Çehov, 1889 (kamu malı); Osip Braz, Çehov portresi, 1898 (kamu malı).",
    "goethe": "Görseller (Wikimedia Commons): Joseph Karl Stieler, Goethe, 1828 (kamu malı); J. H. W. Tischbein, "
              "Goethe Roma Campagna'sında, 1787 (kamu malı); Robin Williams, 2008, Steve Jurvetson (CC BY 2.0).",
    "wilde": "Görseller (Wikimedia Commons): Napoleon Sarony, Oscar Wilde, 1882 (kamu malı); Jehan Georges Vibert, "
             "Perde arkasındaki Polonius, 1868 (kamu malı); Coke Smyth, Hamlet Polonius'u perdenin arkasından vuruyor, "
             "Folger Shakespeare Library (kamu malı); John Taylor'a atfedilen Shakespeare portresi (kamu malı).",
    "shakespeare": "Görseller (Wikimedia Commons): John Taylor'a atfedilen Shakespeare portresi (kamu malı); First Folio "
                   "kapağı, 1623 (kamu malı); Martin Droeshout, Shakespeare, Yale Center for British Art (CC0); "
                   "John Masey Wright, Helena ve Kontes, Folger Shakespeare Library (CC BY-SA 4.0); G. S. Facius / "
                   "Boydell, Sonu İyi Biten İyidir 5. perde, 1794, Folger Shakespeare Library (CC BY-SA 4.0).",
    "aristo": "Görseller (Wikimedia Commons): Lysippos'tan kopya Aristoteles büstü, Altemps (kamu malı); Murch S. Morris, "
              "Will Durant kitap imzalıyor, 1929, Grand Rapids Public Library (kamu malı); Bill Murphy, Will Durant, "
              "1967, Los Angeles Times / UCLA Library (CC BY 4.0); Raffaello, Atina Okulu (ayrıntı), 1509 (kamu malı); "
              "Alvesgaspar, kırlangıç yavruları (CC BY-SA 3.0).",
}

SHORTS = [
    {"id": "cehov", "lines": tuple(SPAN["cehov"]), "hook": "48'inde evlenmiş, *44'ünde ölmüş*",
     "title": "Çehov 'Kırk sekiz yaşında evlendim' demiş… ama 44 yaşında öldü | Bu Sözü O Söylemedi",
     "desc": "Sosyal medyada yüz binlerce kez izlenen \"Ben kırk sekiz yaşında evlendim… hiç evlenmemem gerekirmiş\" "
             "sözü Anton Çehov'a ait değil. Çehov 1860'ta doğdu, 25 Mayıs 1901'de 41 yaşında oyuncu Olga Knipper'le "
             "evlendi ve 15 Temmuz 1904'te 44 yaşında öldü. Olga Moskova'da sahnedeydi, verem hastası Çehov Yalta'da "
             "yaşıyordu; evlilikleri yüzlerce mektupla geçti. Çehov'un evlilik üzerine gerçekten yazdığı cümle, "
             "23 Mart 1895'te Melihovo'dan dostu Aleksey Suvorin'e gönderdiği mektupta: \"Size harika bir koca "
             "olacağıma söz veriyorum; ama bana öyle bir eş verin ki, ay gibi, gökyüzümde her gün görünmesin.\"\n\n"
             "Kaynak: Çehov'un mektupları, Constance Garnett çevirisi (Project Gutenberg). ",
     "tags": ["#Çehov", "#edebiyat", "#BuSözüOSöylemedi"]},
    {"id": "goethe", "lines": tuple(SPAN["goethe"]), "hook": "Goethe'den *177 yıl sonra* yazıldı",
     "title": "Goethe'nin en çok paylaşılan sözü, ölümünden 177 yıl sonra yazıldı | Bu Sözü O Söylemedi",
     "desc": "\"Eskiden derdim ki insanın başına gelebilecek en kötü şey yapayalnız kalmaktır; öğrendim ki en kötüsü "
             "insanı yapayalnız hissettiren insanlarla yaşamaktır\" sözü Goethe'nin değil. Goethe 1832'de öldü; bu "
             "cümle 2009 yapımı Amerikan filmi World's Greatest Dad için yazıldı (senaryo ve yönetmen: Bobcat "
             "Goldthwait). Filmde repliği Robin Williams söylüyor. Goethe'nin yalnızlık üzerine gerçek dizeleri, "
             "Wilhelm Meister'in Çıraklık Yılları romanındaki (1795) arpçının şarkısında: \"Wer sich der Einsamkeit "
             "ergibt, ach! der ist bald allein…\" (Kendini yalnızlığa veren, ah, çok geçmeden yapayalnız kalır.)\n\n"
             "Kaynaklar: World's Greatest Dad (Vikipedi); LiederNet ve Oxford Lieder (Goethe'nin şiir metni). ",
     "tags": ["#Goethe", "#edebiyat", "#BuSözüOSöylemedi"]},
    {"id": "wilde", "lines": tuple(SPAN["wilde"]), "hook": "Wilde doğmadan *250 yıl önce* yazıldı",
     "title": "'Ne borç verin ne borç alın' Oscar Wilde'ın değil, Shakespeare'in | Bu Sözü O Söylemedi",
     "desc": "\"Ne borç verin ne de borç alın; çünkü borç veren çoğu zaman parasını da arkadaşını da kaybeder\" "
             "öğüdü Oscar Wilde'a (1854-1900) mal ediliyor. Oysa bu satırlar yaklaşık 1600'de yazılan Hamlet'te "
             "geçiyor (1. perde, 3. sahne): \"Neither a borrower nor a lender be; For loan oft loses both itself and "
             "friend.\" Öğüdü veren Polonius, Hamlet'in \"Bu sıkıcı ihtiyar budalalar!\" diye arkasından söylendiği, "
             "lafı bitmeyen saray adamı. 3. perde 4. sahnede perdenin arkasında gizlice dinlerken Hamlet \"Bir fare "
             "mi?\" diye bağırıp kılıcını perdeye saplar.\n\n",
     "tags": ["#OscarWilde", "#Shakespeare", "#BuSözüOSöylemedi"]},
    {"id": "shakespeare", "lines": tuple(SPAN["shakespeare"]), "hook": "Shakespeare bunu *hiç yazmadı*",
     "title": "Shakespeare 'Ben hep mutluyum, çünkü kimseden bir şey beklemiyorum' demedi | Bu Sözü O Söylemedi",
     "desc": "\"Ben hep mutluyum, neden biliyor musun? Çünkü hiç kimseden bir şey beklemiyorum\" sözü Shakespeare'in "
             "hiçbir oyununda ya da sonesinde geçmiyor. Snopes ve PolitiFact (2019) sözün Shakespeare'e ait olmadığını "
             "doğruladı, PolitiFact iddiayı \"Pants on Fire\" (tamamen yanlış) olarak derecelendirdi; Folger Shakespeare Library de sözü sık sık yanlış atfedilenler arasında "
             "sayıyor. Shakespeare'in beklenti üzerine gerçek dizeleri Sonu İyi Biten İyidir'de (2. perde, 1. sahne) "
             "Helena'nın ağzından: \"Oft expectation fails, and most oft there / Where most it promises; and oft it "
             "hits / Where hope is coldest and despair most fits.\"\n\n",
     "tags": ["#Shakespeare", "#edebiyat", "#BuSözüOSöylemedi"]},
    {"id": "aristo", "lines": tuple(SPAN["aristo"]), "hook": "Aristoteles'ten *22 asır sonra* yazıldı",
     "title": "Aristoteles'in en ünlü sözü 22 asır sonra yazıldı: Will Durant | Bu Sözü O Söylemedi",
     "desc": "\"Biz, tekrar tekrar yaptığımız şeyiz. O hâlde mükemmellik bir eylem değil, bir alışkanlıktır\" "
             "cümlesi Aristoteles'in değil. Amerikalı tarihçi ve filozof Will Durant, 1926'da yayımlanan Felsefenin "
             "Öyküsü (The Story of Philosophy) kitabında Aristoteles'in düşüncesini kendi cümleleriyle özetlerken "
             "yazdı. Aristoteles'in kendi cümleleri Nikomakhos'a Etik'te (2. kitap): \"İnsanlar ev yaparak yapı ustası, lir "
             "çalarak lir çalgıcısı olur. Biz de adil davranarak adil, ölçülü davranarak ölçülü, cesur davranarak cesur "
             "oluruz.\" \"Bir kırlangıçla bahar gelmez\" sözü de aynı eserin "
             "1. kitabında geçer.\n\n",
     "tags": ["#Aristoteles", "#felsefe", "#BuSözüOSöylemedi"]},
]
for _sh in SHORTS:
    _sh["desc"] = _sh["desc"].rstrip() + "\n\n" + CREDIT[_sh["id"]]

NARRATOR_VOICE = "en-AU-WilliamMultilingualNeural"  # ana anlatıcı
PRONOUNCE_WITH_MULTILINGUAL = True
