#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Alta Proteína em 3D: quadros (giro e montagem), fotos, recortes e QR das peças aprovadas, e as telas de peça (um padrão só).
Fonte: renders do MODO (modo cleitinho) da pasta de trabalho; latas e artes aprovadas pelo Mauricio em 03/12/2026.
Rodar da pasta v3: python3 fonte/ap3d.py [--html]   (--html: só refaz o HTML, sem converter imagens)"""
import os, sys, glob, json, io
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(R, 'assets', 'ap3d'); os.makedirs(A, exist_ok=True)
SCR = '/private/tmp/claude-501/s/257955698611/scratchpad'
WS = SCR + '/ws'; FIN = WS + '/fin'
DRV = ('/Users/mauriciooliveira/Library/CloudStorage/GoogleDrive-mauricio@75lab.com.br/.shortcut-targets-by-id/1dGtGunNXK5DPPNnKWXcqw8IZIQuaQlVk/'
       '75 LAB | GERAL/75 LAB | 2026/FRIBOI/FRI002 | 2026 | FRIBOI • BORDON ENLATADOS/01. CRIAÇÃO/PEÇAS PROTEÍNAS')
AR = 'https://projetos.75lab.com.br/ar/bordon-alta-proteina/'
SO_HTML = '--html' in sys.argv

_g = {}
def estudio(W, H):
    """fundo de estúdio cinza claro (contexto cinza e vazio), igual em todo quadro"""
    if (W, H) not in _g:
        y, x = np.mgrid[0:H, 0:W]
        r = np.clip(np.sqrt(((x - W * .5) / (W * .75)) ** 2 + ((y - H * .42) / (H * .85)) ** 2), 0, 1)[..., None] ** 1.6
        c0 = np.array([242, 240, 236.]); c1 = np.array([206, 201, 194.])
        _g[(W, H)] = Image.fromarray((c0 * (1 - r) + c1 * r).astype(np.uint8)).convert('RGBA')
    return _g[(W, H)].copy()

def quadro(src, dst, size=None, q=76):
    if os.path.exists(dst) and os.path.getmtime(dst) > os.path.getmtime(src): return
    im = Image.open(src).convert('RGBA')
    if size and im.size != size: im = im.resize(size, Image.LANCZOS)
    bg = estudio(*im.size); bg.alpha_composite(im); bg.convert('RGB').save(dst, 'WEBP', quality=q, method=5)

def recorte(src, dst, alt=520):
    im = Image.open(src).convert('RGBA'); px = np.asarray(im).copy(); a = px[..., 3]
    som = a < 250; px[..., 3] = np.where(som, (a * .42).astype(np.uint8), a); im = Image.fromarray(px)   # sombra mais leve no fundo escuro
    ys, xs = np.nonzero(a >= 250)
    c = im.crop((max(0, xs.min() - 6), max(0, ys.min() - 6), min(im.size[0], xs.max() + 6), min(im.size[1], ys.max() + 6)))
    s = alt / c.size[1]; c = c.resize((max(1, int(c.size[0] * s)), alt), Image.LANCZOS); c.save(dst, 'WEBP', quality=86, method=6)
    return c.size

def melhor(*cands):
    for c in cands:
        if c and os.path.exists(c): return c
    return None

def fin(p, nome):            # final em alta, senão a prévia aprovada
    return melhor(FIN + '/final_%s/%s.png' % (p, nome))

PREV = {'capa': WS + '/prev_cp4', 'chao': WS + '/prev_ch4', 'degrau': WS + '/prev_dg5', 'gravit': WS + '/prev_gv4'}
def foto(p, nome): return melhor(fin(p, nome), PREV.get(p, '') + '/%s.png' % nome)

# ---------------- peças ----------------
PECAS = [
 dict(k='capa', arq='s02e-ap3d-capa', n='01', nome='Capa pallet', em='o lançamento na pilha de volume.',
      grupo='Pesada', resolve='Ser vista de longe',
      txt='A luva leva o KV oficial nas quatro faces. Em cima, uma cruz baixa divide quatro quadrantes de latas e as pontas saem do pallet como stoppers gigantes, com a proteína de cada sabor. A testeira com o logo saltado sobe do centro.',
      dl=[('Medida', '121 x 101 cm, 1,29 m de altura'), ('Material', 'Papelão ondulado impresso, aplique do logo em PS 3 mm'), ('Capacidade', '576 latas em 3 camadas, com chapas entre elas'), ('Montagem', 'Só encaixe: luva, cruz em X, calços, latas e aplique'), ('Onde', 'Atacarejo e hiper, na área de volume')],
      giro=(FIN + '/anim_capa/giro_CP1_abastecida', 'g', 72), mont=(FIN + '/anim_capa/mont', 'f', 120),
      etapas=[('Luva', 0), ('Tampa', .08), ('Cruz em X', .17), ('Latas e chapas', .46), ('Aplique', .86)],
      fotos=[('capa', 'CAPA-CP1-ABASTECIDA'), ('capa', 'CAPA-CP2-ABASTECIDA'), ('capa', 'CAPA-CP3-ABASTECIDA'), ('capa', 'CAPA-CP5-ABASTECIDA'), ('capa', 'CAPA-CPX-EXPLODIDA'), ('capa', 'CAPA-XS-ABASTECIDA'), ('capa', 'CAPA-XF-ABASTECIDA'), ('capa', 'CAPA-XT-ABASTECIDA')],
      recorte=('capa', 'CAPA-CP1-ABASTECIDA'), ar='capa'),
 dict(k='chao', arq='s02f-ap3d-chao', n='02', nome='Display de chão e ilha', em='o ponto extra da linha.',
      grupo='Pesada', resolve='Ser vista e comprada junto',
      txt='Três níveis em xadrez: cada nicho abre para um lado, e o hexágono da proteína fica no box fechado do sabor. Aberto em cima, com a testeira e o logo saltado. Dois displays de costas viram a ilha, com a marca nos quatro lados.',
      dl=[('Medida', '62 x 31 cm, 1,47 m de altura (ilha 62 x 62 cm)'), ('Material', 'Papelão ondulado ou polionda, aplique em PS 3 mm'), ('Capacidade', '288 latas por display, 576 na ilha'), ('Montagem', 'Casco, divisória, pisos encaixados e testeira'), ('Onde', 'Corredor de mercearia, cabeceira e entrada de loja')],
      giro=(FIN + '/anim_chao/giro_CH1_abastecida', 'g', 72), ilha=(FIN + '/anim_chao/giro_IL1_ilha', 'g', 72), mont=(FIN + '/anim_chao/mont', 'f', 120),
      etapas=[('Casco', 0), ('Frente', .24), ('Pisos e latas', .41), ('Testeira', .84)],
      fotos=[('chao', 'CHAO-CH1-ABASTECIDA'), ('chao', 'CHAO-IL1-ILHA'), ('chao', 'CHAO-CH2-ABASTECIDA'), ('chao', 'CHAO-CH3-ABASTECIDA'), ('chao', 'CHAO-IL2-ILHA'), ('chao', 'CHAO-CH4-ABASTECIDA'), ('chao', 'CHAO-CH1-VAZIA'), ('chao', 'CHAO-XN-ABASTECIDA')],
      recorte=('chao', 'CHAO-CH1-ABASTECIDA'), ar='chao', ar2='ilha'),
 dict(k='gravit', arq='s02g-ap3d-gravit', n='03', nome='Display de balcão gravitacional', em='a lata desce sozinha.',
      grupo='Média', resolve='Ser escolhida no caixa',
      txt='Aramado preto com três frentes, uma por sabor, e o PS recortado no contorno da arte. Abastece por cima: quando o shopper tira a lata da frente, a de trás rola e toma o lugar. Sempre cheio, sem promotor.',
      dl=[('Medida', '31 x 39 cm, 47 cm de altura'), ('Material', 'Aramado com pintura eletrostática preta, PS 3 mm recortado'), ('Capacidade', '30 latas, 10 por frente'), ('Montagem', 'Pronto: o PS encaixa em 4 presilhas, sem ferramenta'), ('Onde', 'Caixa, balcão de frios e kit do distribuidor')],
      giro=(FIN + '/anim_gravit/giro_D1_abastecida', 'g', 72), mont=(WS + '/anim_gv/fr', 'f', 289, 2),
      etapas=[('Cheio', 0), ('Tira uma', .12), ('A de trás rola', .3), ('Abastece por cima', .62), ('Cheio de novo', .92)], mont_nome='Funcionamento',
      fotos=[('gravit', 'GRAVIT-D1-ABASTECIDA'), ('gravit', 'GRAVIT-D2-ABASTECIDA'), ('gravit', 'GRAVIT-D3-ABASTECIDA'), ('gravit', 'GRAVIT-D4-ABASTECIDA'), ('gravit', 'GRAVIT-D1-VAZIA'), ('gravit', 'GRAVIT-X2-ABASTECIDA'), ('gravit', 'GRAVIT-X4-ABASTECIDA')],
      recorte=('gravit', 'GRAVIT-D1-ABASTECIDA'), ar='gravit'),
 dict(k='degrau', arq='s02h-ap3d-degrau', n='04', nome='Display de balcão de degraus', em='a linha inteira em 3 degraus.',
      grupo='Média', resolve='Explicar a linha',
      txt='Uma faca de casco e uma de miolo, em papelão ou polionda. As laterais levam o selo em faca especial, cada degrau tem a testeirinha no formato do logo e seis travas seguram tudo, sem cola e sem grampo.',
      dl=[('Medida', '32 x 46 cm, 36 cm de altura'), ('Material', 'Papelão ondulado ou polionda, 2 facas'), ('Capacidade', '12 latas, 4 de frente por degrau'), ('Montagem', 'Casco, miolo dobrado e 6 travas, sem cola'), ('Onde', 'Balcão, caixa e farma de vizinhança')],
      giro=(FIN + '/anim_degrau/giro_DG1_abastecida', 'g', 72), mont=(FIN + '/anim_degrau/mont', 'f', 96),
      etapas=[('Fundo', 0), ('Laterais', .08), ('Abas', .22), ('Degraus', .30), ('Travas', .44), ('Latas', .55)],
      fotos=[('degrau', 'DEGRAU-DG1-ABASTECIDA'), ('degrau', 'DEGRAU-DG2-ABASTECIDA'), ('degrau', 'DEGRAU-DG3-ABASTECIDA'), ('degrau', 'DEGRAU-DG4-ABASTECIDA'), ('degrau', 'DEGRAU-DG5-ABASTECIDA'), ('degrau', 'DEGRAU-DG1-VAZIA'), ('degrau', 'DEGRAU-XL-ABASTECIDA'), ('degrau', 'DEGRAU-XN-ABASTECIDA')],
      recorte=('degrau', 'DEGRAU-DG1-ABASTECIDA'), ar='degrau'),
 dict(k='balcao', arq='s02i-ap3d-balcao', n='05', nome='Balcão de degustação', em='prova na hora, leva sem demora.',
      grupo='Pesada', resolve='Ser provada',
      txt='O balcão que a Friboi já tem, replotado em vinil com a arte do lançamento na frente e nas laterais, quinas no raio dos blocos do KV. O tampo preto fica livre para a degustação, e a testeira dupla face sobe em dois tubos de alumínio.',
      dl=[('Medida', 'Tampo 90 x 50 cm, 2,25 m com a testeira'), ('Material', 'Vinil fosco laminado, testeira em PVC 5 mm, tubos de alumínio'), ('Degustação', 'Cooktop, panela e copinhos com as almôndegas'), ('Montagem', 'Replotagem do balcão existente, testeira encaixada'), ('Onde', 'Ao lado do ponto extra, em fim de semana')],
      giro=(FIN + '/anim_balcao/giro_B1_degustacao', 'g', 72),
      fotos=[('bal', 'BALCAO-B1'), ('bal', 'BALCAO-B2'), ('bal', 'BALCAO-B3'), ('bal', 'BALCAO-B4'), ('bal', 'BALCAO-B5'), ('bal', 'BALCAO-B6')],
      recorte=('bal', 'BALCAO-B1'), ar='balcao'),
]
GOND = [  # kit de gôndola: fotos aprovadas (R01)
 ('stopper', 'Stopper', 'STOPPER/ESTUDOS/PREVIAS-R01', ['STOPPER-ST1-ABASTECIDA', 'STOPPER-ST3-ABASTECIDA', 'STOPPER-ST1-VAZIA'], 'Faca única 17 x 32 cm, frente e verso, na canaleta, na junta do bloco Bordon.'),
 ('wobbler', 'Wobbler', 'WOBBLER/ESTUDOS/PREVIAS-R01', ['WOBBLER-WB3-ABASTECIDA', 'WOBBLER-WB4-ABASTECIDA', 'WOBBLER-WB1-VAZIA'], 'Selo "Com proteína de verdade" de 18 x 19 cm, no centro do bloco.'),
 ('organizador', 'Stopper organizador', 'FAIXA COM STOPPER/ESTUDOS/PREVIAS-R01', ['ORGANIZADOR-OG1-ABASTECIDA', 'ORGANIZADOR-OG2-ABASTECIDA', 'ORGANIZADOR-SO3-DEMO', 'ORGANIZADOR-SO1-SOLTAF'], 'PS 2 mm em faca "h": separa os sabores e mostra a proteína de cada um, 14 cm para o corredor.'),
 ('regua', 'Régua de gôndola', 'RÉGUA DE GÔNDOLA/ESTUDOS/PREVIAS-R01', ['REGUA-RG2-ABASTECIDA', 'REGUA-RG4-ABASTECIDA', 'REGUA-RG1-VAZIA'], 'Faixa de 40 x 4 cm colada na frente da canaleta, centrada no bloco.'),
]

def src_foto(p, nome):
    if p == 'bal': return DRV + '/BALCÃO DEGUSTAÇÃO/ESTUDOS/PREVIAS-R01/%s.png' % nome
    return foto(p, nome)

def converte():
    log = {}
    for P in PECAS:
        d = os.path.join(A, P['k']); os.makedirs(d, exist_ok=True); inf = {}
        for chave in ('giro', 'ilha', 'mont'):
            if chave not in P: continue
            pasta, pre, n = P[chave][:3]; passo = P[chave][3] if len(P[chave]) > 3 else 1
            fs = sorted(glob.glob(os.path.join(pasta, pre + '*.png')))
            if len(fs) < n: inf[chave] = 'faltam %d de %d' % (n - len(fs), n); continue
            fs = fs[::passo]; letra = {'giro': 'g', 'ilha': 'i', 'mont': 'm'}[chave]
            for i, f in enumerate(fs): quadro(f, os.path.join(d, '%s%03d.webp' % (letra, i)), (900, 720))
            inf[chave] = len(fs)
        for i, (p, nome) in enumerate(P['fotos']):
            s = src_foto(p, nome)
            if not s: inf['foto%d' % i] = 'sem ' + nome; continue
            im = Image.open(s).convert('RGBA'); im = im.resize((1200, 960), Image.LANCZOS)
            bg = estudio(1200, 960); bg.alpha_composite(im); bg.convert('RGB').save(os.path.join(d, 'f%d.webp' % i), 'WEBP', quality=82, method=5)
            bg.convert('RGB').resize((240, 192), Image.LANCZOS).save(os.path.join(d, 'f%d-p.webp' % i), 'WEBP', quality=78)
        p, nome = P['recorte']; s = src_foto(p, nome)
        if s: inf['recorte'] = recorte(s, os.path.join(A, P['k'] + '-recorte.webp'))
        log[P['k']] = inf
    for nome, s_ in (('ilha', foto('chao', 'CHAO-IL1-ILHA')), ('organizador', DRV + '/FAIXA COM STOPPER/ESTUDOS/PREVIAS-R01/ORGANIZADOR-SO1-SOLTAF.png')):
        if s_ and os.path.exists(s_): log['recorte-' + nome] = recorte(s_, os.path.join(A, nome + '-recorte.webp'))
    d = os.path.join(A, 'gondola'); os.makedirs(d, exist_ok=True)
    for k, nome, pasta, fs, txt in GOND:
        for i, f in enumerate(fs):
            s = os.path.join(DRV, pasta, f + '.png')
            im = Image.open(s).convert('RGBA').resize((1200, 960), Image.LANCZOS); bg = estudio(1200, 960); bg.alpha_composite(im)
            bg.convert('RGB').save(os.path.join(d, '%s-%d.webp' % (k, i)), 'WEBP', quality=82, method=5)
            bg.convert('RGB').resize((240, 192), Image.LANCZOS).save(os.path.join(d, '%s-%d-p.webp' % (k, i)), 'WEBP', quality=78)
    # QR do AR (SVG nítido)
    import qrcode, qrcode.image.svg
    for k in ['', 'capa', 'ilha', 'chao', 'gravit', 'degrau', 'balcao']:
        url = AR + ('?modelo=' + k if k else '')
        q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=1); q.add_data(url); q.make(fit=True)
        q.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(os.path.join(A, 'qr-%s.svg' % (k or 'ar')))
    print(json.dumps(log, ensure_ascii=False, indent=1))

def n_quadros(k, letra):
    return len(glob.glob(os.path.join(A, k, '%s[0-9][0-9][0-9].webp' % letra)))

def html_peca(P, idx, total):
    k = P['k']; ng = n_quadros(k, 'g'); ni = n_quadros(k, 'i'); nm = n_quadros(k, 'm')
    modos = []
    if ng: modos.append(('giro', 'Giro 360', 'g', ng))
    if ni: modos.append(('ilha', 'Ilha 360', 'i', ni))
    if nm: modos.append(('mont', P.get('mont_nome', 'Montagem'), 'm', nm))
    modos.append(('fotos', 'Fotos', '', len(P['fotos'])))
    nf = len([1 for i in range(len(P['fotos'])) if os.path.exists(os.path.join(A, k, 'f%d.webp' % i))])
    bts = ''.join('<button class="m6-bt%s" data-modo="%s">%s</button>' % (' on' if i == 0 else '', m, nome) for i, (m, nome, l, n) in enumerate(modos))
    seqs = ''.join('<div class="m6-seq" data-modo="%s" data-base="assets/ap3d/%s/%s" data-n="%d"%s></div>' % (m, k, l, n, ' data-loop' if m in ('giro', 'ilha') else '') for m, nome, l, n in modos if l)
    et = ''
    if nm and P.get('etapas'):
        et = '<div class="m6-mont"><button class="m6-play" aria-label="Montar"><svg viewBox="0 0 24 24"><path d="M7 4l13 8-13 8z"/></svg><span>Montar</span></button>' \
             '<div class="m6-trilho"><input type="range" min="0" max="%d" value="%d" aria-label="Linha do tempo da montagem"><div class="m6-et">%s</div></div></div>' % (
                 nm - 1, nm - 1, ''.join('<button style="--x:%.4f" data-t="%.4f">%s</button>' % (t * .9, t * .9, n_) for n_, t in P['etapas']))
    ths = ''.join('<button class="m6-th%s" data-src="assets/ap3d/%s/f%d.webp"><img src="assets/ap3d/%s/f%d-p.webp" alt="" loading="lazy"></button>' % (' on' if i == 0 else '', k, i, k, i) for i in range(nf))
    dl = ''.join('<dt>%s</dt><dd>%s</dd>' % (a, b) for a, b in P['dl'])
    ar2 = ''
    if P.get('ar2'):
        ar2 = '<a class="m6-ar2" href="%s?modelo=%s" target="_blank" rel="noopener">Ilha em AR <svg><use href="#i-seta"/></svg></a>' % (AR, P['ar2'])
    g0 = 'assets/ap3d/%s/g000.webp' % k if ng else 'assets/ap3d/%s/f0.webp' % k
    roteiro = '%s. %s %s' % (P['nome'], P['txt'], ' '.join('%s: %s.' % (a, b[0].lower() + b[1:]) for a, b in P['dl'][:3]))
    return f'''
  <!-- Alta Proteína em 3D · {P['nome']} (gerada por fonte/ap3d.py) -->
  <section class="tela ap ap3d" data-tela="ap-{k}" data-titulo="Alta Proteína · {P['nome']}" data-capitulo="Alta Proteína · peças">
    <div class="marcas"><div class="par"><img class="bd" src="assets/img/logo-bordon.png" alt="Logo Bordon"><span class="x">×</span><img class="lab" src="assets/logos/logo-lime.png" alt="Logo 75 LAB"></div><span class="ap-tag">Peça {P['n']} de {total:02d}</span></div>
    <div class="m6-palco anima d1" data-palco>
      <img class="m6-img" src="{g0}" alt="{P['nome']} Bordon Alta Proteína em 3D" draggable="false">
      {seqs}
      <div class="m6-fotos">{ths}</div>
      <div class="m6-dica"><svg viewBox="0 0 24 24"><path d="M21 12a9 9 0 1 1-3-6.7M21 4v5h-5"/></svg>Arraste para girar</div>
      {et}
      <div class="m6-modos">{bts}</div>
      <div class="m6-carga"><i></i></div>
    </div>
    <div class="m6-info">
      <span class="m6-gr anima">{P['grupo']} · Resolve: {P['resolve'].lower()}</span>
      <h2 class="anima d1">{P['nome']}, <em>{P['em']}</em></h2>
      <p class="anima d2">{P['txt']}</p>
      <dl class="m6-dl anima d3">{dl}</dl>
      <div class="m6-ar anima d4"><img src="assets/ap3d/qr-{P['ar']}.svg" alt="QR code do AR: {P['nome']} em tamanho real"><div><b>Veja em tamanho real</b><span>Aponte a câmera do celular: a peça aparece no seu espaço, em realidade aumentada.</span><a href="{AR}?modelo={P['ar']}" target="_blank" rel="noopener">Abrir o AR <svg><use href="#i-seta"/></svg></a>{ar2}</div></div>
    </div>
    <p class="fonte">3D do projeto em escala real, com as latas e as artes aprovadas. Medidas confirmadas no projeto executivo.</p>
    <aside class="roteiro" hidden>{roteiro}</aside>
  </section>
'''

def html_gondola():
    abas = ''.join('<button class="aba">%s</button>' % nome for k, nome, pasta, fs, txt in GOND)
    pns = ''
    for k, nome, pasta, fs, txt in GOND:
        ths = ''.join('<button class="p1-th%s" data-src="assets/ap3d/gondola/%s-%d.webp"><img src="assets/ap3d/gondola/%s-%d-p.webp" alt="" loading="lazy"></button>' % (' on' if i == 0 else '', k, i, k, i) for i in range(len(fs)))
        pns += f'''
      <div class="painel g6-p"><div class="pz-midia g6-midia"><img class="p1-main" src="assets/ap3d/gondola/{k}-0.webp" alt="{nome} Bordon Alta Proteína na gôndola" data-amplia><div class="pz-ths">{ths}</div></div>
        <div class="g6-txt"><h3>{nome}</h3><p>{txt}</p></div></div>'''
    return f'''
  <!-- Alta Proteína em 3D · kit de gôndola (gerada por fonte/ap3d.py) -->
  <section class="tela ap ap3d-g" data-tela="ap-gondola" data-titulo="Alta Proteína · kit de gôndola" data-capitulo="Alta Proteína · peças">
    <div class="marcas"><div class="par"><img class="bd" src="assets/img/logo-bordon.png" alt="Logo Bordon"><span class="x">×</span><img class="lab" src="assets/logos/logo-lime.png" alt="Logo 75 LAB"></div><span class="ap-tag">Peça 06 de 06</span></div>
    <div class="miolo" data-abas>
      <div class="g6-topo"><span class="m6-gr anima">Leves · Resolve: ser escolhida na prateleira</span><h2 class="anima d1">Kit de gôndola, <em>o bloco Bordon que se destaca.</em></h2>
        <p class="anima d2">Stopper, wobbler, organizador e régua só no bloco da marca: três ou quatro frentes por sabor, o resto da gôndola segue com o concorrente.</p></div>
      <div class="abas-bts anima d2">{abas}</div>
      <div class="anima d3">{pns}
      </div>
    </div>
    <p class="fonte">3D na gôndola padrão em escala real. Latas cinza representam o restante da categoria.</p>
    <aside class="roteiro" hidden>O kit de gôndola fecha o enxoval. O stopper vai na canaleta, na junta do bloco Bordon. O wobbler com o selo Com proteína de verdade fica no centro do bloco. O stopper organizador separa os sabores e mostra a proteína de cada um, e a régua fecha a frente da prateleira. Tudo concentrado no bloco da marca, para a Bordon se destacar do resto da categoria.</aside>
  </section>
'''


ENX = [  # enxoval em escala real (altura em cm)
 ('ap-capa', 'capa', 'Capa pallet', '121 x 101 cm', '576 latas', 129),
 ('ap-chao', 'ilha', 'Display de chão e ilha', '62 x 31 cm, ilha 62 x 62', '288 latas por display', 147),
 ('ap-balcao', 'balcao', 'Balcão de degustação', 'tampo 90 x 50 cm', 'prova ao lado da lata', 225),
 ('ap-gravit', 'gravit', 'Gravitacional', '31 x 39 cm', '30 latas', 47),
 ('ap-degrau', 'degrau', 'Degraus', '32 x 46 cm', '12 latas', 36),
 ('ap-gondola', 'organizador', 'Kit de gôndola', 'stopper, wobbler, organizador, régua', 'bloco da marca', 32),
]
def html_enxoval():
    k = 430.0 / 225.0
    ps = ''
    for i, (tela, rec, nome, med, cap, h) in enumerate(ENX):
        ps += '<button class="e6-p" data-ir="%s" style="--h:%.0f"><img src="assets/ap3d/%s-recorte.webp" alt="%s em escala"><span class="e6-leg"><i>%02d</i><b>%s</b><span>%s · %s</span></span></button>' % (tela, h * k, rec, nome, i + 1, nome, med, cap)
    return f'''
  <!-- Alta Proteína em 3D · o enxoval em escala real (gerada por fonte/ap3d.py) -->
  <section class="tela ap ap-enx" data-tela="ap-enxoval" data-titulo="Alta Proteína · o enxoval" data-capitulo="Alta Proteína · peças">
    <div class="marcas"><div class="par"><img class="bd" src="assets/img/logo-bordon.png" alt="Logo Bordon"><span class="x">×</span><img class="lab" src="assets/logos/logo-lime.png" alt="Logo 75 LAB"></div><span class="ap-tag">Lançamento 2027</span></div>
    <div class="miolo">
      <span class="ap-eb anima">O enxoval do lançamento</span>
      <h2 class="anima d1">Seis peças, do atacarejo ao caixa, <em>lado a lado e em escala real.</em></h2>
    </div>
    <div class="e6-chao anima d2"><div class="e6-linha"></div><div class="e6-pecas">{ps}</div>
      <div class="e6-reg" style="--h:{k * 100:.0f}"><span>1 metro</span><i></i></div></div>
    <div class="e6-num anima d3"><div><b>3</b><span>sabores em toda peça, na ordem da proteína</span></div><div><b>100%</b><span>papelão, polionda e PS</span></div><div><b>0</b><span>metalon, cola ou ferramenta</span></div></div>
    <p class="fonte" style="bottom:14px">Clique em uma peça para abrir a tela dela. Alturas proporcionais entre as peças; latas e artes aprovadas.</p>
    <aside class="roteiro" hidden>Este é o enxoval do lançamento, com as seis peças lado a lado na mesma escala. A capa pallet e o display de chão, que vira ilha, fazem volume no atacarejo e no corredor. O balcão de degustação faz provar. O gravitacional e o display de degraus vendem no caixa e no balcão. E o kit de gôndola destaca o bloco da marca na prateleira. Tudo em papelão, polionda e PS, sem metalon, sem cola e sem ferramenta. Vamos ver uma por uma.</aside>
  </section>
'''

def html_montagem():
    cs = ''
    for k, nome, passos in (('capa', 'Capa pallet', 'luva, cruz, latas'), ('chao', 'Display de chão', 'casco, pisos, latas'), ('degrau', 'Degraus', 'casco, miolo, travas')):
        P = [p for p in PECAS if p['k'] == k][0]; n = n_quadros(k, 'm')
        cs += '<figure class="mt6-c" data-base="assets/ap3d/%s/m" data-n="%d" data-et=\'%s\'><img src="assets/ap3d/%s/m%03d.webp" alt="%s montado"><span class="mt6-et"></span><figcaption><b>%s</b><span>%d etapas · %s</span></figcaption></figure>' % (
            k, n, json.dumps([[a, b] for a, b in P['etapas']], ensure_ascii=False), k, max(0, n - 1), nome, nome, len(P['etapas']), passos)
    return f'''
  <!-- Alta Proteína em 3D · montagem: a engenharia simples (gerada por fonte/ap3d.py) -->
  <section class="tela ap ap-mont6" data-tela="ap-montagem" data-titulo="Alta Proteína · montagem" data-capitulo="Alta Proteína · peças">
    <div class="marcas"><div class="par"><img class="bd" src="assets/img/logo-bordon.png" alt="Logo Bordon"><span class="x">×</span><img class="lab" src="assets/logos/logo-lime.png" alt="Logo 75 LAB"></div><span class="ap-tag">Lançamento 2027</span></div>
    <div class="miolo">
      <span class="ap-eb anima">Engenharia simples</span>
      <h2 class="anima d1">Chega planificado, monta na loja, <em>só com encaixe.</em></h2>
    </div>
    <div class="mt6-g anima d2">{cs}</div>
    <div class="mt6-pr anima d3"><div><b>Só papelão, polionda e PS</b><span>Leve no frete e reciclável no fim da campanha.</span></div><div><b>Sem metalon e sem cola</b><span>Travas e fendas seguram tudo; nada de ferramenta.</span></div><div><b>Uma faca, frente e verso</b><span>O verso espelha a frente: menos faca, menos custo.</span></div><div><b>Montagem guiada pelo QR</b><span>O promotor segue o passo a passo no celular.</span></div></div>
    <aside class="roteiro" hidden>Aqui está a engenharia, que é simples de propósito. As peças chegam planificadas e montam na loja só com encaixe. A capa pallet: luva, a cruz em X, as camadas de latas com as chapas entre elas. O display de chão: casco, pisos encaixados e as latas. O display de degraus: casco, miolo e seis travas, sem cola e sem grampo. Só papelão, polionda e PS, sem metalon, e cada faca serve frente e verso.</aside>
  </section>
'''

def html_ar():
    cs = ''
    for k, rec, nome in (('capa', 'capa', 'Capa pallet'), ('ilha', 'ilha', 'Ilha'), ('chao', 'chao', 'Display de chão'), ('balcao', 'balcao', 'Balcão de degustação'), ('gravit', 'gravit', 'Gravitacional'), ('degrau', 'degrau', 'Degraus')):
        cs += '<a class="a6-c" href="%s?modelo=%s" target="_blank" rel="noopener"><span class="a6-im"><img src="assets/ap3d/%s-recorte.webp" alt=""></span><b>%s</b><img class="a6-qr" src="assets/ap3d/qr-%s.svg" alt="QR code do AR: %s"><span>Abrir o AR</span></a>' % (AR, k, rec, nome, k, nome)
    return f'''
  <!-- Alta Proteína em 3D · AR: cada peça em tamanho real (gerada por fonte/ap3d.py) -->
  <section class="tela ap ap-ar6" data-tela="ap-ar" data-titulo="Alta Proteína · realidade aumentada" data-capitulo="Alta Proteína · peças">
    <div class="marcas"><div class="par"><img class="bd" src="assets/img/logo-bordon.png" alt="Logo Bordon"><span class="x">×</span><img class="lab" src="assets/logos/logo-lime.png" alt="Logo 75 LAB"></div><span class="ap-tag">Lançamento 2027</span></div>
    <div class="miolo">
      <span class="ap-eb anima">Realidade aumentada</span>
      <h2 class="anima d1">Antes de produzir, <em>coloque cada peça na loja.</em></h2>
      <p class="lead anima d2">Aponte a câmera do celular para o QR: a peça aparece no corredor, em tamanho real, para conferir espaço, altura e leitura com o time da loja.</p>
    </div>
    <div class="a6-g anima d3">{cs}</div>
    <div class="a6-pe anima d4"><img src="assets/ap3d/qr-ar.svg" alt="QR code da página com todas as peças em AR"><div><b>Todas as peças numa página</b>iPhone e Android, sem aplicativo: projetos.75lab.com.br/ar/bordon-alta-proteina</div></div>
    <aside class="roteiro" hidden>Todas as peças estão em realidade aumentada. É só apontar a câmera do celular para o QR: a peça aparece no seu espaço, em tamanho real, sem aplicativo, no iPhone e no Android. Serve para conferir espaço e altura na loja antes de produzir, e para o comprador da rede ver a peça no próprio corredor.</aside>
  </section>
'''

if __name__ == '__main__':
    if not SO_HTML: converte()
    S = os.path.join(R, 'src')
    for i, P in enumerate(PECAS):
        open(os.path.join(S, P['arq'] + '.html'), 'w', encoding='utf-8').write(html_peca(P, i, 6))
    open(os.path.join(S, 's02j-ap3d-gondola.html'), 'w', encoding='utf-8').write(html_gondola())
    # enxoval em escala saiu do deck a pedido do Mauricio (04/12); fica guardado em _fora
    open(os.path.join(S, '_fora', 's02d-ap3d-enxoval.html'), 'w', encoding='utf-8').write(html_enxoval())
    open(os.path.join(S, 's02k-ap3d-montagem.html'), 'w', encoding='utf-8').write(html_montagem())
    open(os.path.join(S, 's02l-ap3d-ar.html'), 'w', encoding='utf-8').write(html_ar())
    print('telas de peça escritas')
