import os, sys, tempfile, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'whatif-studyo', 'araclar'))
import pytest
from PIL import Image
import kapak

FONTS = glob.glob('/usr/share/fonts/**/*Bold*.ttf', recursive=True)


def test_kisa_yazi_tek_satir():
    assert kapak.satirlar("IT WON'T") == ["IT WON'T"]


def test_uzun_yazi_iki_satir():
    assert kapak.satirlar("IT WON'T OPEN TODAY") == ["IT WON'T", "OPEN TODAY"]


@pytest.mark.skipif(not FONTS, reason='font yok')
def test_kapak_dosyasi_ayni_boyutta():
    with tempfile.TemporaryDirectory() as t:
        src, out = os.path.join(t, 'k.png'), os.path.join(t, 'c.jpg')
        Image.new('RGB', (540, 960), (90, 60, 40)).save(src)
        boy = kapak.kapak(src, out, 'IT WON\'T OPEN', 'top', FONTS[0])
        assert Image.open(out).size == (540, 960) and boy >= 60
