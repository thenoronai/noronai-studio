"""Kapak görseli: altyazısız bir dünya karesi + kanal altyazı tarzında 2-3 kelimelik yazı.

python3 kapak.py <kare.png> <kapak.jpg> "YAZI" [top|bottom] <font.ttf>

Yazı 4:5 orta bandın içinde durur (YouTube ana sayfa / Instagram ızgarası); beyaz, kalın siyah
kontur ve gölge. Her video için üç aday üretilir (YAYIN.md 1).
"""
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFont


def satirlar(yazi):
    """11 karaktere kadar tek satır, uzunsa kelimeleri ikiye böler (üst satır uzun ya da eşit)."""
    if len(yazi) <= 11:
        return [yazi]
    k = yazi.split()
    yarim = len(k) // 2 + len(k) % 2
    return [' '.join(k[:yarim]), ' '.join(k[yarim:])]


def kapak(kaynak, cikti, yazi, konum, font):
    im = Image.open(kaynak).convert('RGB')
    W, H = im.size
    im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.08)).enhance(1.12)
    d = ImageDraw.Draw(im)
    sat = satirlar(yazi)
    boy = int(W * 0.15)
    while True:
        F = ImageFont.truetype(font, boy)
        if max(d.textlength(s, font=F) for s in sat) <= W * 0.86 or boy < 60:
            break
        boy -= 4
    bant0, bant1 = (H - W * 1.25) / 2, (H + W * 1.25) / 2
    lh = boy * 1.08
    y0 = bant0 + W * 0.07 if konum == 'top' else bant1 - W * 0.07 - lh * len(sat)
    sw = max(8, boy // 9)
    for i, s in enumerate(sat):
        x = (W - d.textlength(s, font=F)) / 2
        y = y0 + i * lh
        d.text((x + boy * 0.05, y + boy * 0.07), s, font=F, fill=(0, 0, 0), stroke_width=sw, stroke_fill=(0, 0, 0))
        d.text((x, y), s, font=F, fill=(255, 255, 255), stroke_width=sw, stroke_fill=(0, 0, 0))
    im.save(cikti, quality=92)
    return boy


if __name__ == '__main__':
    if len(sys.argv) < 6:
        sys.exit(__doc__)
    print(sys.argv[2], kapak(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]))
