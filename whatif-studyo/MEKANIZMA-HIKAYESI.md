# Mekanizma hikâyesi: Shorts yönü (0.5.0)

Bu dosya 2026-11-30'da kanal sahibinin kararıyla gelen yönü tarif eder. TARZ-REHBERI ve
SHORTS-FORMULU ile çeliştiği her yerde **bu dosya geçerlidir**: konu, ana karakter, iskelet,
altyazı, kurgu ve kontrol listesi. Kurallar, referans kanalın (Ricks Clips) 4 Short'unun kodla
ölçülmesinden çıktı. Tekniği al, içeriği alma: onların hikâyesi, repliği, karakteri ve set düzeni
kopyalanmaz.

## 1 · Konu: gerçek mekanizma, kurgu hikâye

- Kişiler ve olaylar uydurmadır (bir aşçı ve korsanlar, çaylak bir astronot, rakip bir lunapark
  ustası). "You see," anında açıklanan şey ise **gerçek ve az bilinen bir mekanizmadır**.
  Kalıp: biri saçma görünen bir şey yapar, alay edilir, gerçek mekanizma onu haklı çıkarır.
- **Mekanizma asla uydurulmaz (sert kural).** Açıklanan bilgi, içindeki her sayı ve hikâyede
  yol açtığı sonuç gerçek olmalı ve gösterildiği gibi fiziksel ya da tarihsel olarak mümkün
  olmalı. En az 2 güvenilir kaynak (ansiklopedi, üniversite, müze, kurum, büyük gazete).
  Efsane, "rivayete göre" ve tartışmalı iddialar elenir.
- Kurgu kişi, yer ve diyalog uydurabilir; **sahte bilgi, sahte istatistik, sahte çalışma ya da
  "bu gerçekten yaşandı" iddiası uyduramaz.** Tarih yok, "gerçek hikâye" yok, gerçek gibi duran
  isim yok.
- Bölüm notunda **BİLGİ TABLOSU**: her bilgi cümlesi → kaynak URL; hikâye vuruşları "kurgu"
  diye işaretlenir. Konu önerisi mekanizmayı, kaynaklarını ve bir güveni yazar (sağlam / kontrol);
  senaryoya yalnız "sağlam" gider.
- Aynı fikirle çekilmiş bir Short zaten varsa yapılmaz (önce "fikir + short" diye ara).
- Gerçek kişi, marka, kurum adı yok; siyaset ve silah yok; suç ve kumar yöntem öğretmez.

## 2 · Kalıcı ana karakter yok

Her hikâyenin kendi kahramanı vardır ("He"/"She" + bir meslek). Kanal kimliği görünüş, anlatıcı
sesi ve altyazıdır. Yan karakterler kostümden tanınır (kostüm = kimlik).

## 3 · Kanca (ilk 3 sn, 9–14 kelime)

Garip şeyi söyleyen ve **nedenini saklayan** tek cümle. Ölçülen iki biçim:

- Süren garip eylem: korsanlar yaklaşırken denize yağ döken bir aşçı.
- Koşullu iddia: "If you plant a tree beside an empty road, cars steer right into it."

Giriş yok, tarih yok, "bir zamanlar" yok, izleyiciye soru yok. İlk kare zaten hareket eder.

## 4 · Yedi vuruş

1. **Kanca** (yukarıda).
2. **Kurulum:** kim, nerede, TEK net sayı, ne tehlikede.
3. **Alaycı:** tırnak içinde kısa, iğneli bir replik.
4. **Kahraman:** sakin kalır, açıklamaz.
5. **Tırmanma:** üç kez daha garipleşir, alaycı her seferinde daha kendinden emin olur.
6. **"You see,":** gerçek mekanizma BİR KEZ, izleyicinin yaptığı gündelik bir şey üzerinden
   anlatılır (çorbaya üflemek, virajda araba); 3–5 kısa cümle.
7. **Ödül:** mekanizma son bir görüntüde alaycının üstüne iner. SON cümle en büyük ortaya
   çıkıştır; ondan sonra hiçbir şey yok: ders yok, veda yok, çağrı yok. Video son kelimeden
   0,1–0,5 sn sonra biter.

## 5 · Anlatım (ölçülen)

- Bir çocuğun arkadaşına anlattığı gibi: düz konuşma dili, kısa cümle, jargon yok.
- Üçüncü kişi, **şimdiki zaman** ("His captain grabs him…").
- 60–65 sn, ≈ 210–230 kelime, **3,3–3,6 kelime/sn**. Duraklama ≤ 0,4 sn; yalnız ödülden önce bir
  nefes (≤ 0,8 sn).
- Ses yavaşsa: sessizlikleri kırp (`silenceremove … stop_duration=0.3`), sonra `atempo` (≤ 1,2)
  ile hızlandır, hizalamayı en son yap.
- Başlık kalıpları: "The [object] That [surprising act]", "Why [group] [did odd thing]",
  "What the [object] Really Meant", "How a [object] [unexpected result]",
  "The [person-by-job] Who [odd act]".

## 6 · Altyazı (TARZ-REHBERI 2A'nın yerine)

- Archivo Black, 1080 genişlikte 74 px; beyaz; 11 px siyah kontur (`paintOrder: 'stroke fill'`);
  gölge `0 4px 0 rgba(0,0,0,.5)`.
- **Konuşulduğu gibi büyük/küçük harf**, noktalama korunur (küçük harf yanlıştı; ölçüldü).
- Grupların ≈ %75'i TEK kelime; kısa çiftler iki kelime; asla fazlası değil. Her biri ≈ 0,3 sn,
  kelime zamanlarından.
- Merkez yüksekliğin %70,3'ünde; sert geçiş; grubun son kelimesinden 0,6 sn sonra ya da sonraki
  grupta kapanır. Ek yazı DÜNYANIN İÇİNDE durur (tabela, manşet, etiket). .srt yine teslim edilir.

## 7 · Kamera dili (1–1,5 sn kesme kuralının yerine)

- Ölçülen: video başına ≈ 1 sert kesme, ortalama çekim 3,4–5 sn (hedef ≈ 4 sn), kamera zamanın
  ≥ %70'inde hareket eder ve hiç tam durmaz.
- Çekim içinde kamera konudan konuya **yolculuk eder**: varsayılan hareket push-in (≈ %50) ve
  anlatımdaki kelimenin (isim/fiil) üstüne iner; geri çekilme ortaya çıkarmadır (≈ %20);
  tilt/vinç eylemi izler; yay/pan bir sonraki kişiye döner.
- Hareketler 0,6–1,0 sn, hız tepesi ≈ %40'ta, yumuşak başlangıç ve uzun oturma; hızlı harekette
  hareket bulanıklığı.
- Kurgu yalnız yer/zaman değişiminde ya da espride: orada 3–6 karelik çapraz geçiş; sert kesme
  yalnız tepki ya da ruh hâli değişimi için; whip yalnız kaçınılmaz bir sahneleme değişikliğini
  gizlemek için.

## 8 · Işık ve görüntü hedefleri (ölçülen)

| Ölçü | Referans | Bizim ilk değerimiz |
| --- | --- | --- |
| Ortalama parlaklık | ≈ 40/100 | 60–76 |
| Gölge alanı (L < 0,25) | ≈ %30 | %7–9 |
| Doygunluk | ≈ %50 | %12–24 |
| Kontrast | ≈ 20–24 | |

En büyük açık gölge alanı: önce onu düzelt. Yöntem: ~20 bizim, ~20 referans karesi aynı kodla
tek tabloda; yalnız en çok sapan sütunu düzelt, yeniden ölç. Sorun sürerse düzeltmeden önce
nedenini sor.

Görüntü: 3B çizgi film dünyası + düz 2B kesme karakterler; karakter sade, kahraman nesne en
detaylı ve en parlak şey; zengin setler; karelerin ~%90'ında bir şey hareket eder. Palet: sıcak
turuncu/kırmızı karşısında camgöbeği/mavi, orta parlaklık, ezilmiş siyah yok.

## 9 · Ses

−14 LUFS master, tek anlatıcı, hiç durmayan bir müzik/ortam yatağı sesin 10–15 dB altında, efektler
sesin altında ve ekrandaki olaya bağlı.

## 10 · Render öncesi kontrol listesi (TARZ-REHBERI Kural seti 5'in yerine)

- [ ] Kanca 9–14 kelimelik, nedeni saklayan tek cümle; ilk kare hareket ediyor
- [ ] Yedi vuruş var; alaycı replik tırnakta; "You see," mekanizmayı bir kez, gündelik bir şeyle
      anlatıyor; son cümle ödül
- [ ] BİLGİ TABLOSU tam: her bilgi cümlesi kaynaklı; sahte bilgi/sayı/çalışma, tarih, gerçek isim
      yok; hiçbir şey "gerçek olay" diye sunulmuyor
- [ ] 145–250 kelime, ≥ 3,3 kelime/sn, > 0,4 sn duraklama yok
- [ ] Her kelime altyazılı, hiçbir altyazı yüzün üstünde değil
- [ ] Ortalama çekim ≈ 4 sn, kamera ≥ %70 hareketli, kurgu yalnız yer/zaman değişiminde ya da espride
- [ ] Kod kapıları geçti, temas sayfaları baştan sona izlendi ([DUNYA-MOTORU.md](DUNYA-MOTORU.md))
- [ ] Işık referansla ölçüldü
- [ ] Konu, yerler ve yan karakterler son 10 videodan farklı
- [ ] Kapak görselleri ve yayın paketi hazır ([YAYIN.md](YAYIN.md))
