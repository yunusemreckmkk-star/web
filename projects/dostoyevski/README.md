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

## Yeniden üretme

Araçlar depo kökündeki `tools/` klasöründedir; ayrıntılar kökteki README'de. Bu proje için:

```bash
export DOC_PROJECT=dostoyevski
python3 tools/fetch_images.py && python3 tools/tts.py && python3 tools/timeline.py && python3 tools/mix.py
python3 tools/render.py --chunks 4 --out projects/dostoyevski/build/video.mp4 && python3 tools/thumbnail.py
```

## Notlar

- Görseller: Wikimedia Commons, kamu malı. Tek istisna Tikhvin Mezarlığı'ndaki mezar fotoğrafı
  (CC BY 4.0); künyesi `youtube_aciklama.txt` içinde yer alır, açıklamada kalmalıdır.
- Seslendirme Microsoft Edge'in "Sesli Oku" servisinden alınan neural seslerdir. Kanal para kazanıyorsa,
  aynı sesler ticari lisansla Azure AI Speech üzerinden de üretilebilir (ses adları aynıdır).
