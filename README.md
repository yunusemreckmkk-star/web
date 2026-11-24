# Belgesel video üretim hattı

Türkçe YouTube biyografi belgeselleri; her video tamamen kodla üretilir: senaryo, seslendirme,
özgün müzik ve efektler, görüntü kurgusu, altyazı, kapak görseli ve YouTube açıklaması.

| Proje | Süre | Klasör |
|---|---|---|
| Dostoyevski: Ölümün Eşiğinden Dönen Adam | 24:08 | `projects/dostoyevski` |
| Alexandre Dumas: Hayatı Bir Romandı | 16:28 | `projects/dumas` |

## Yapı

- `tools/`: ortak araçlar (`DOC_PROJECT` ortam değişkeniyle hangi projede çalışacakları seçilir)
  - `beats.py`: senaryo dili (`L`, `V`, `Q`, `CH`, `MUSIC`, `SFX`, `MAP`...)
  - `fetch_images.py`: Wikimedia Commons'tan kamu malı görseller (standart küçük resim boyutlarıyla)
  - `tts.py`: Microsoft Edge neural sesleriyle seslendirme; projedeki `PRONOUNCE` sözlüğüyle yabancı
    isimlerin doğru okunması (ekranda/altyazıda özgün yazım kalır)
  - `synth.py`: müzik ve ses efektleri numpy ile sıfırdan sentezlenir (telif/Content ID riski yok)
  - `timeline.py`, `render.py`, `mix.py`, `thumbnail.py`: zaman çizelgesi, görüntü, ses miksajı + SRT,
    kapak + açıklama
- `projects/<ad>/script.py`: senaryo ve proje ayarları (başlık, harita, kapak, YouTube metinleri,
  duraklama sıklığı)
- `projects/<ad>/assets/images.json`: kullanılan görseller; `credits.json` künyeleri

## Bir projeyi üretmek

```bash
pip install edge-tts opencv-python-headless pillow numpy scipy soundfile requests global-land-mask
sudo apt-get install -y ffmpeg fonts-ebgaramond fonts-linuxlibertine
export DOC_PROJECT=dumas
python3 tools/fetch_images.py
python3 tools/tts.py
python3 tools/timeline.py
python3 tools/mix.py
python3 tools/render.py --chunks 4 --out projects/$DOC_PROJECT/build/video.mp4
python3 tools/thumbnail.py
ffmpeg -i projects/$DOC_PROJECT/build/video.mp4 -i projects/$DOC_PROJECT/build/mix.wav -map 0:v -map 1:a \
       -c:v copy -c:a aac -b:a 192k -movflags +faststart projects/$DOC_PROJECT/output/$DOC_PROJECT.mp4
```

Yeni bir belgesel için `projects/` altına yeni bir klasör açıp `script.py` ve `assets/images.json`
yazmak yeterli.
