# Dostoyevski: Ölümün Eşiğinden Dönen Adam (YouTube belgeseli)

Fyodor Mihayloviç Dostoyevski'nin hayatını anlatan, yaklaşık 24 dakikalık Türkçe belgesel videonun
kaynak dosyaları ve üretim hattı. Video tamamen bu betiklerle, kod üzerinden üretilir.

## Çıktılar (`output/`)

| Dosya | Açıklama |
|---|---|
| `dostoyevski_belgesel_1080p.mp4` | YouTube'a yüklenecek sürüm: 1920×1080, 30 fps, H.264 + AAC, ses −14 LUFS |
| `dostoyevski_belgesel_720p.mp4` | Hafif önizleme kopyası |
| `dostoyevski.tr.srt` | Türkçe altyazı (YouTube Studio → Altyazılar bölümünden yüklenir) |
| `thumbnail.jpg` | 1280×720 kapak görseli |
| `youtube_aciklama.txt` | Başlık, bölüm zaman damgalı açıklama, etiketler, görsel kaynakları |

MP4 dosyaları boyutları nedeniyle git'e eklenmez; aşağıdaki komutlarla yeniden üretilir.

## Yapı

- `script.py`: senaryo ve kurgu planı (anlatım cümleleri, her cümlede hangi görselin nasıl hareket edeceği,
  müzik geçişleri, ses efektleri, alıntı kartları, yer/tarih yazıları)
- `assets/images.json`: Wikimedia Commons'tan alınan kamu malı tablo, fotoğraf ve el yazmaları
- `tools/fetch_images.py`: görselleri indirir, `assets/credits.json` künyelerini yazar
- `tools/tts.py`: Microsoft Edge neural sesleriyle seslendirme (anlatıcı: `tr-TR-AhmetNeural`,
  Anna Grigoryevna'nın sözleri: `tr-TR-EmelNeural`)
- `tools/synth.py`: müzik ve ses efektlerinin tamamı numpy ile sıfırdan sentezlenir (piyano, yaylı ve koro
  dokuları, davul, at nalı, rüzgâr, zincir, rulet, çan, alkış…), bu yüzden telif/Content ID riski yoktur
- `tools/timeline.py`: senaryo + seslendirme sürelerinden zaman çizelgesi
- `tools/render.py`: OpenCV ile görüntü üretimi (Ken Burns hareketleri, geçişler, film greni, vinyet,
  kar efekti, bölüm kartları, Sibirya yolu haritası, alıntı kartları)
- `tools/mix.py`: anlatım + müzik + efekt miksajı, konuşma altında müziğin otomatik kısılması, loudness
  normalizasyonu ve SRT altyazı
- `tools/thumbnail.py`: kapak görseli ve YouTube açıklaması

## Yeniden üretme

```bash
pip install edge-tts opencv-python-headless pillow numpy scipy soundfile requests
sudo apt-get install -y ffmpeg
cd video
python3 tools/fetch_images.py     # görseller
python3 tools/tts.py              # seslendirme (HTTPS proxy varsa HTTPS_PROXY ortam değişkeni kullanılır)
python3 tools/timeline.py         # zaman çizelgesi
python3 tools/mix.py              # ses + altyazı
python3 tools/render.py --chunks 4 --out build/video.mp4
python3 tools/thumbnail.py
ffmpeg -i build/video.mp4 -i build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k \
       -movflags +faststart output/dostoyevski_belgesel.mp4
```

Senaryoda bir cümleyi değiştirmek için `script.py` dosyasını düzenleyip yukarıdaki adımları
`tts.py`'den itibaren tekrar çalıştırmak yeterli (değişmeyen cümleler önbellekten gelir).

## Notlar

- Görseller: Wikimedia Commons, kamu malı. Tek istisna Tikhvin Mezarlığı'ndaki mezar fotoğrafı
  (CC BY 4.0); künyesi `youtube_aciklama.txt` içinde yer alır, açıklamada kalmalıdır.
- Seslendirme Microsoft Edge'in "Sesli Oku" servisinden alınan neural seslerdir. Kanal para kazanıyorsa,
  aynı sesler ticari lisansla Azure AI Speech üzerinden de üretilebilir (ses adları aynıdır).
