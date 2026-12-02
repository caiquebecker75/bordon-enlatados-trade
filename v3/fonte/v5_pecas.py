#!/usr/bin/env python3
# v5: as 10 telas de peça (src/_fora/s10z*.html) viram UMA tela com abas: tira de miniaturas em cima,
# detalhe da peça embaixo (giro/vistas, texto, medidas). As abas giram sozinhas; no PDF, uma página por peça.
#   python3 fonte/v5_pecas.py   (gera src/s11-pecas.html)
import pathlib, re, html
R = pathlib.Path(__file__).resolve().parent.parent
F = R / 'src' / '_fora'

def campo(t, pad, g=1):
    m = re.search(pad, t, re.S)
    return m.group(g).strip() if m else ''

pecas = []
for f in sorted(F.glob('s10z*.html')):
    t = f.read_text()
    p = dict(
        nome=campo(t, r'<h2[^>]*>(.*?)</h2>'),
        grupo=campo(t, r'class="pc-gr[^"]*">([^<]*)<span>'),
        gfun=campo(t, r'class="pc-gr[^"]*">[^<]*<span>([^<]*)</span>'),
        res=campo(t, r'class="resolve[^"]*">(.*?)</span>'),
        txt=campo(t, r'class="p1-txt[^"]*">(.*?)</p>'),
        dl=campo(t, r'<dl class="p1-dl[^"]*">(.*?)</dl>'),
        main=campo(t, r'class="p1-main" src="([^"]+)"'),
        alt=campo(t, r'class="p1-main" src="[^"]+" alt="([^"]*)"'),
        ths=re.findall(r'data-src="([^"]+)"', t),
        rot=campo(t, r'<aside class="roteiro" hidden>(.*?)</aside>'),
    )
    p['chave'] = re.search(r'pecas/([a-z]+)-', p['main']).group(1)
    pecas.append(p)
assert len(pecas) == 10, len(pecas)

cls = {'Pesadas': 'g1', 'Médias': 'g2', 'Leves': 'g3'}
bts, pns = [], []
for i, p in enumerate(pecas):
    g = cls.get(p['grupo'], 'g2')
    bts.append(f'<button class="aba pz-bt {g}"><img src="assets/pecas/{p["chave"]}-p.webp" alt="" loading="lazy"><span>{p["nome"]}</span></button>')
    ths = ''.join(f'<button class="p1-th{" on" if k == 0 else ""}" data-src="{s}"><img src="{s}" alt="" loading="lazy"></button>' for k, s in enumerate(p['ths']))
    pns.append(f'''<div class="painel pz">
          <div class="pz-midia"><img class="p1-main" src="{p["main"]}" alt="{p["alt"]}" data-amplia><div class="pz-ths">{ths}</div></div>
          <div class="pz-info">
            <span class="pz-gr {g}">{p["grupo"]} · {p["gfun"]}</span>
            <h3>{p["nome"]}</h3>
            <span class="resolve">{p["res"]}</span>
            <p>{p["txt"]}</p>
            <dl class="pz-dl">{p["dl"]}</dl>
          </div>
        </div>''')

rot = ('Estas são as dez peças do Ponto Pronto, já em 3D e em escala real. Elas passam sozinhas, uma por vez, e dá para clicar em '
       'qualquer uma. As pesadas atraem e fazem provar: a ilha capa pallet, a lata gigante e o balcão de degustação. As médias '
       'explicam a ocasião: o display gravitacional do checkout, o clip strip de cross, as faixas e a testeira. As leves convertem '
       'na prateleira: stopper, wobbler com o selo e precificador. Cada uma resolve uma barreira: ser vista, ser lembrada, ser provada ou ser escolhida.')

out = f'''
  <!-- v5 · as dez peças numa tela só (gerada por fonte/v5_pecas.py) -->
  <section class="tela escuro pecas5" data-tela="pecas" data-titulo="As dez peças" data-parte="4" data-capitulo="4 · Como">
    <div class="marcas"><div class="par"><img class="bd" src="assets/img/logo-bordon.png" alt="Logo Bordon"><span class="x">×</span><img class="lab" src="assets/logos/logo-lime.png" alt="Logo 75 LAB"></div></div>
    <div class="miolo" data-abas>
      <div class="pz-topo"><h2 class="anima">Dez peças, <em>um só Ponto Pronto.</em></h2>
        <div class="pz-leg anima d1"><span class="g1">Pesadas atraem e fazem provar</span><span class="g2">Médias explicam a ocasião</span><span class="g3">Leves convertem na prateleira</span></div></div>
      <div class="abas-bts pz-fita anima d1">{''.join(bts)}</div>
      <div class="pz-palco anima d2">
        {(chr(10) + '        ').join(pns)}
      </div>
      <p class="teoria anima d4"><svg class="ico"><use href="#i-livro"/></svg><span><b>Teoria</b> POPAI, 2014: display na loja aumentou a venda em 19% no canal alimentar. Pesadas atraem, médias explicam, leves convertem.</span></p>
    </div>
    <p class="fonte">3D em escala real (MODO 17), latas e sachês nas medidas das embalagens. PS, polionda e aramado; arte trocável sem ferramenta. Medidas confirmadas no projeto executivo de cada peça.</p>
    <aside class="roteiro" hidden>{rot}</aside>
  </section>
'''
(R / 'src' / 's11-pecas.html').write_text(out)
print('s11-pecas.html', len(pecas), 'peças')
