#!/usr/bin/env python3
# v5: artes de aplicação das peças Alta Proteína montadas com as CAMADAS do KV aberto (FRI_414 v4),
# extraídas do PSD em Downloads/bordon-alta-proteina/camadas: latas inteiras com fundo transparente,
# lanche na moldura, logo, título sem o selo, selo e fundo da academia. Nada de recorte retangular da prévia.
#   python3 fonte/artes_ap.py
import pathlib
from PIL import Image, ImageDraw, ImageFilter
Image.MAX_IMAGE_PIXELS = None
C = pathlib.Path('/Volumes/hd caique becker/Mac Caique/Downloads/bordon-alta-proteina/camadas')
P = pathlib.Path(__file__).resolve().parent.parent / 'assets' / 'ap'

def rgba(n): im = Image.open(C / n).convert('RGBA'); return im.crop(im.getchannel('A').getbbox())
logo, tit, lanche = rgba('lay-Logo_Bordon.png'), rgba('titulo-sem-selo.png'), rgba('lanche-moldura.png')
latas = rgba('latas-trio.png')
frango, carne, alm = rgba('lata-frango.png'), rgba('lata-carne.png'), rgba('lata-almondegas.png')
selo = Image.open(P / 'kv5-selo.webp').convert('RGBA')
fundo_kv = Image.open(C / 'fundo-sem-latas.jpg').convert('RGB')

def fundo(w, h, foto=False):
    g = Image.new('RGB', (w, h)); d = ImageDraw.Draw(g)
    for y in range(h):
        t = y / h; d.line((0, y, w, y), fill=(int(150 - 80 * t), int(8 - 6 * t), int(16 - 10 * t)))
    if foto:  # a parede vermelha da academia, só a parte de cima (sem as latas da cena)
        f = fundo_kv.crop((0, 0, fundo_kv.width, int(fundo_kv.height * .55)))
        s = max(w / f.width, h / f.height); f = f.resize((int(f.width * s) + 1, int(f.height * s) + 1), Image.LANCZOS)
        f = f.crop(((f.width - w) // 2, 0, (f.width - w) // 2 + w, h))
        m = Image.linear_gradient('L').resize((w, h)).point(lambda v: 255 - v)
        g.paste(f, (0, 0), m)
    return g

def cola(base, im, x, y, w=None, h=None, sombra=True):
    s = (w / im.width) if w else (h / im.height)
    im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    if sombra:
        a = im.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * .55)
        sh = Image.new('RGBA', im.size, (0, 0, 0, 255)); sh.putalpha(a); base.paste(sh, (x + 6, y + 14), sh)
    base.paste(im, (x, y), im)
    return im.size

def faixa(c): ImageDraw.Draw(c).rectangle((0, c.height - int(c.height * .045), c.width, c.height), fill=(225, 37, 27))
def cx(c, w): return (c.width - w) // 2

# capa de palete: face 120 x 100 cm
c = fundo(1440, 1200, True).convert('RGBA')
cola(c, logo, 60, 50, w=420); cola(c, selo, 1170, 46, w=210, sombra=False)
cola(c, tit, 540, 90, w=600, sombra=False)
cola(c, lanche, 50, 380, h=740); cola(c, latas, 620, 640, w=780); faixa(c)
c.convert('RGB').save(P / 'arte-capa-palete.jpg', quality=88)

# display de linha: 60 x 160 cm (cabeçalho + painel)
c = fundo(720, 1920, True).convert('RGBA')
cola(c, logo, cx(c, 520), 60, w=520); cola(c, tit, 50, 440, w=620, sombra=False)
cola(c, selo, cx(c, 230), 760, w=230, sombra=False)
cola(c, lanche, cx(c, 520), 1040, w=520); cola(c, latas, 20, 1500, w=680); faixa(c)
c.convert('RGB').save(P / 'arte-display.jpg', quality=88)

# balcão de degustação replotado: frente 70 x 95 cm
c = fundo(1120, 1520, True).convert('RGBA')
cola(c, logo, cx(c, 460), 40, w=460); cola(c, lanche, 90, 330, h=760)
cola(c, selo, 830, 360, w=230, sombra=False)
cola(c, tit, 70, 1110, w=640, sombra=False); cola(c, alm, 760, 1110, w=300); faixa(c)
c.convert('RGB').save(P / 'arte-balcao.jpg', quality=88)

# display de balcão: PS frontal 26 x 39 cm (proporção 2:3) com as três latas
c = fundo(800, 1200, True).convert('RGBA')
cola(c, logo, cx(c, 460), 50, w=460); cola(c, tit, 50, 360, w=700, sombra=False)
cola(c, latas, 20, 760, w=760); faixa(c)
c.convert('RGB').save(P / 'arte-display-balcao.jpg', quality=88)

# wobbler Ø 16 cm: o selo sobre o círculo vermelho
W = 800; c = Image.new('RGBA', (W, W), (0, 0, 0, 0)); m = Image.new('L', (W, W), 0); ImageDraw.Draw(m).ellipse((0, 0, W, W), fill=255)
f = fundo(W, W).convert('RGBA'); cola(f, selo, 110, 90, w=580, sombra=False); c.paste(f, (0, 0), m)
c.save(P / 'arte-wobbler.png')

# stopper 18 x 30 cm
c = fundo(720, 1200, True).convert('RGBA')
cola(c, logo, cx(c, 480), 50, w=480); cola(c, tit, 40, 400, w=640, sombra=False)
cola(c, frango, 40, 760, w=330); cola(c, carne, 350, 760, w=330); faixa(c)
c.convert('RGB').save(P / 'arte-stopper.jpg', quality=88)

sh = Image.new('RGB', (1900, 720), (235, 235, 235)); x = 10
for n in ['arte-capa-palete.jpg', 'arte-display.jpg', 'arte-balcao.jpg', 'arte-display-balcao.jpg', 'arte-wobbler.png', 'arte-stopper.jpg']:
    im = Image.open(P / n).convert('RGBA'); im.thumbnail((380, 700)); sh.paste(im, (x, 10), im); x += im.width + 12
sh.save('/tmp/ap_artes.jpg' if False else str(pathlib.Path(__file__).resolve().parent / 'ap_artes_prova.jpg'), quality=82)
print('artes ok')
