# Dünya motoru: 3B çizgi film dünyası + 2B karakter (0.5.0)

Shorts'lar bir "Dünya" motoruyla yapılır: Three.js + `@react-three/fiber` 9 + React 19 + Remotion 4.
Düz 2B kesme karakterler, ışıklı 3B çizgi film setlerinin içinde durur. Bu dosya motorun bu
stüdyoya nasıl bağlandığını ve her videoda izlenen yolu anlatır. Motorun kendisi kullanıcının
kendi kitinden gelir; repoda yalnız bu stüdyonun yazdığı parçalar durur (`motor/`).

## 1 · Bilinen tuzak: son işlem siyah kare veriyor

`@react-three/postprocessing` fiber 9 + Remotion ile **siyah kare** render eder. Kaldır, geri
ekleme. Yerine [`motor/WorldComposer.tsx`](motor/WorldComposer.tsx): `postprocessing` paketinin
`EffectComposer`'ını doğrudan kurar; Pass'ler ve Effect grupları (her grup bir `EffectPass`) sırayla
eklenir, `useFrame(…, 1)` ile render edilir. Zincir sırası: AO → bloom → mürekkep çizgisi → lens →
ton/renk/grade/gren. Her geçidin tek tek kapatılabildiği bayraklar sorun ayıklamayı hızlandırır.

## 2 · Kompozisyonlar ve hikâye klasörü

- Kompozisyonlar (30 fps): `World` 2160×3840, **`WorldHD` 1080×1920 (finaller)**, `WorldPreview`
  540×960 (bulut önizleme).
- Her video bir klasör: `src/world-videos/<slug>/`, örnek klasörden kopyalanır.
  - `timeline.ts`: `[shot]` işaretli anlatım + kelime zamanlarından araçla üretilir; çekimler ve
    altyazı grupları burada.
  - `stage.ts`: kim, karenin neresinde, ne yapıyor (hareket, ifade, bakış, ter, arka plan yürüyeni).
  - `takes.ts`: kamera anahtarları (an, konu, boy, azimut, yükseklik, fov, hareket).
    Konu bir kişi, kişinin kolları ya da adlandırılmış bir eşya (`prop:<ad>`) olabilir.
  - `set.tsx`: set, eşyalar, ses dosyası. `look.ts`: günün saati, iç mekân çekimleri, gece ruhu.
  - `solids.ts`: denetleyicinin bildiği katı cisimler.
- Video, ortam değişkeniyle (`VIDEO=<slug>`) ve bir webpack takma adıyla (`@story`) seçilir.
- Her iyileştirme ORTAK motora girer, tek videonun kopyasına değil. Yeni setler aynı tarzda yeni
  kit olarak kurulur (düz çizgi film malzemeleri, yordamsal dokular, mürekkep kenarlar).

## 3 · Kapılar: kodla, her karede, her render'dan önce

- Mantık: kişi kişinin/duvarın/rafın/arabanın içinden geçmez, el sapın üstünde, eşya havada ya da
  zeminin içinde değil.
- Kadraj: kare kenarı kafayı kesmez; kamera geometrinin içinde ya da görünen bir kafaya < 0,5 m
  değil; konu ≥ 5 kare gizlenmez; ön plandaki kişi konuyu örtmez.
- Bir kapı kalırken render yok; muafiyet yalnız sahibin kabul ettiği bir gerekçeyle.
- **Kapılar yalnız `solids.ts` içindekini bilir.** Oraya yazılmamış bir eşya (bank, tezgâh) kameranın
  içine girebilir ve kapılar görmez. Bu yüzden: her yeni eşyayı solids'e yaz VE önizlemenin TAMAMINDAN
  ~0,5 sn'de bir temas sayfası çıkarıp bak. "Bitti" bu bakıştan sonra denir.
- Her sürümü sakla (v1, v2, …); önce/sonra karşılaştırması hep aynı andan.

## 4 · Karakter çiziminde ders

Yüz parçaları birbirine çok yakın: bıyık ağzın altına, dar ve alçak çizilir; yoksa yakın çekimde
gözlere değer. Yeni yüz aksesuarı (bıyık, maske, gözlük) her zaman yakın çekimde denetlenir.

## 5 · Render

- Bulutta yalnız durağan kare ve kısa önizleme (`WorldPreview`, `--gl=swangle`).
  Bir kez paketle (`npx remotion bundle`), sonra kareleri `remotion still` ile çek;
  `--props='{"caps":false}'` altyazısız kare verir (kapak için).
- Final kullanıcının bilgisayarında `WorldHD` ile, `--concurrency=2 --crf=18`.
- **Uzaktan kabuk yoksa bekçi yöntemi:** kullanıcı bir kez `bekle-render-<slug>.cmd` dosyasına çift
  tıklar. Dosya kendini düşük öncelikte ve küçültülmüş açar, `out\<slug>-READY.txt` dosyası belirene
  kadar bekler, sonra render betiğini çalıştırır ve log yazar. Asistan dosyaları gönderip en son
  READY'yi yazar; böylece kullanıcı bilgisayar başında olmasa da render yarım dosyalarla başlamaz.
- Gönderilen her dosyanın boyutunu/içeriğini sonradan doğrula: bir kez eski sürüm yazıldı.

## 6 · Ses zinciri

1. Anlatım TTS ile.
2. Sessizlik kırpma (`silenceremove … stop_duration=0.3`) + `atempo` → 3,3–3,6 kelime/sn.
3. Kelime hizalama (ör. pocketsphinx) → `words.json` → `timeline.ts`.
4. Efektler numpy ile sentezlenir (her biri 3 varyasyon), olaylara bağlı ipuçları `cues.json`'da.
5. Karışım: anlatım + müzik yatağı (~13 dB altta) + ortam + efekt → −14 LUFS master, tepe ≤ −1 dBFS.

## 7 · Teslimden önce

1080×1920, 30 fps; süre anlatımla aynı; −14 LUFS; donma ve siyah kare 0; `.srt`; kapaklar
([YAYIN.md](YAYIN.md)).
