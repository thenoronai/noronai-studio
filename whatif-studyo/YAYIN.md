# Kapak ve yayın (0.5.0)

## 1 · Kapak: her videoya üç kapak (kural)

- Her video için **3 kapak adayı** üretilir; kullanıcı birini seçer.
- Taban: altyazısız bir dünya karesi (`--props='{"caps":false}'`). Kanca anı ya da ödül anı; yüz
  ifadesi ve kahraman nesne net.
- Üstüne 2–3 kelimelik yazı, kanal altyazı tarzında: Archivo Black, beyaz, kalın siyah kontur ve
  gölge. Yazı **4:5 orta bandın içinde** durur (YouTube ana sayfa ve Instagram ızgarası bu bandı
  keser).
- Araç: [`araclar/kapak.py`](araclar/kapak.py)
  `python3 araclar/kapak.py <kare.png> <kapak.jpg> "IT WON'T OPEN" top|bottom <font.ttf>`
- Not: YouTube Shorts'a özel kapak yalnız masaüstü Studio'dan ve YouTube İş Ortağı Programı +
  doğrulanmış hesapla konabiliyor; zamanlama araçları Shorts kapağını desteklemeyebilir. Kapak
  Instagram'da ve uzun videoda kesin kullanılır.

## 2 · Takvim

İzleyicinin çoğu ABD'de olduğu için saatler New York saatiyle tutulur; zamanlama aracında saat
dilimi **America/New_York** seçilir, yaz saati geçişini araç kendisi yapar.

| Ne | Ne zaman (New York) | Neden |
| --- | --- | --- |
| Shorts (YouTube + Instagram, aynı anda) | Her gün 17:00 | Shorts için en iyi saatler ikindi–akşam; düzenlilik kesin saatten önemli |
| Haftanın en güçlü Short'u | Cuma 17:00 | Shorts için en iyi gün cuma |
| Uzun video (haftada 1) | Pazar 10:00 | Uzun videoda en iyi zaman pazar sabahı |

2–3 hafta sonra YouTube Studio'daki "izleyicilerin YouTube'da olduğu zamanlar" grafiğine göre
saatler kanalın kendi izleyicisine ayarlanır.

## 3 · Otomasyon (Buffer)

- Shorts için Buffer: YouTube + Instagram kanalları bağlanır; her kanalda saat dilimi New York,
  haftada 7 hedef, her gün 05:00 PM slotu. Ayarlar **kanal başına** tutulur; ikisi de yapılır.
- Ücretsiz plan: 3 kanal, kanal başına aynı anda en çok 10 kuyrukta gönderi (yayınlandıkça boşalır,
  aylık sınır yok); gönderilere Buffer imzası eklenir. API ücretsiz planda da var.
- Buffer YouTube uzun videoyu desteklemez: uzun video YouTube Studio'dan zamanlanır.
- Gönderi alanları: YouTube başlığı, "made for kids: No", kategori; Instagram'da Reel ve paylaşım
  şekli **Automatic** (Notification seçiliyse paylaşımı kullanıcı elle yapar).
- Asistan Buffer bağlantısıyla gönderi kurabilir; yayınlama kullanıcının açık onayıyla başlar
  (SKILL.md "Sınırlar"). İlk gönderi her zaman bir test gönderisidir.

## 4 · Gönderi metni

- Başlık: MEKANIZMA-HIKAYESI 5'teki kalıplardan biri.
- Açıklama ≤ 3 satır: bir "Send this to someone who…" satırı + `#<kanal> #animation` + 1–2 konu
  etiketi.
- Sabitlenmiş yorum: tartışma sorusu.

## 5 · Yapay zekâ etiketi

- YouTube: gerçekçi olmayan animasyon ve gerçek bir kişiyi taklit etmeyen TTS için bildirim
  gerekmez.
- Instagram (Meta): gerçekçi yapay zekâ seslendirmeli Reel için etiket istenir; açılması önerilir.
  Karar kullanıcınındır.
