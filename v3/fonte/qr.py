#!/usr/bin/env python3
# v7 (02/12/2026): tela do QR do promotor detalhada, com as telas REAIS da página criada no sistema 75 LAB
# (projetos.75lab.com.br/produtos/bordon-enxoval-2027, fotografadas no celular 390 px pelo Playwright).
# Abas: como funciona, o que cada registro grava, cruzamentos, painel (dados simulados) e vantagens.
# Gera src/s14b-qr.html e o bloco qr7 do src/v5.css.
import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent

def tel(img, n, tit, txt, k):
    return f'''<figure class="q7-tel" style="--k:{k}"><div class="q7-fr"><img src="assets/qr/{img}.webp" alt="{tit}: {txt}"></div>
          <figcaption><i>{n}</i><b>{tit}</b><span>{txt}</span></figcaption></figure>'''

# aba 1 · como funciona
passos = [('tela-01-escolha', 'Escaneia e escolhe', 'Marca só as peças desta loja'),
          ('tela-11-montagem', 'Monta', 'Passo a passo de cada peça'),
          ('tela-14-checklist-marcado', 'Confere', 'Checklist salvo no celular'),
          ('tela-05-exec-marcado', 'Registra', 'Latas em falta, preço e ponto'),
          ('tela-07-depois', 'Pronto', 'Chega ao painel na hora')]
aba1 = f'''<div class="painel"><div class="q7-fluxo">
        <div class="q7-real">
          <span class="mono">Página real, no ar</span>
          <div class="q7-code"><img src="assets/qr/qr-pagina.svg" alt="QR code da página do enxoval Bordon 2027"></div>
          <p><b>Aponte a câmera do celular.</b> É a página que o promotor abre, sem aplicativo e sem senha.</p>
          <div class="q7-etq"><img src="assets/qr/etiqueta.webp" alt="Etiqueta com QR colada em cada peça"><span>A etiqueta vai colada em cada peça, com o passo a passo.</span></div>
        </div>
        <div class="q7-tels">{"".join(tel(a, i + 1, b, c, i) for i, (a, b, c) in enumerate(passos))}</div>
      </div></div>'''

# aba 2 · o que cada registro grava
grupos = [('i-pessoas', 'Quem', 'Nome, WhatsApp e se o promotor é próprio ou compartilhado'),
          ('i-loja', 'Onde', 'GPS com a precisão em metros, loja, rede e foto da fachada'),
          ('i-caixa', 'O quê', 'Peças montadas nesta visita e foto da peça abastecida'),
          ('i-lata', 'Como ficou', 'Latas em falta por SKU, preço visível e peça no ponto combinado'),
          ('i-relogio', 'Quando', 'Data e hora de cada visita: o histórico da loja se monta sozinho'),
          ('i-grafico', 'Funil da página', 'Quem abriu, escolheu e registrou; veio do QR ou do link')]
aba2 = f'''<div class="painel"><div class="q7-dados">
        <div class="q7-tels dois">{tel('tela-03c-form', 'A', 'Loja e promotor', 'Rede, unidade e GPS', 0)}{tel('tela-06-foto-peca', 'B', 'Execução', 'Respostas e foto da peça', 1)}</div>
        <div class="q7-campos">
          {"".join(f'<div class="q7-campo" style="--k:{i}"><svg class="ico"><use href="#{ic}"/></svg><b>{t}</b><span>{x}</span></div>' for i, (ic, t, x) in enumerate(grupos))}
          <div class="q7-trava"><span class="mono">Dado que não dá para inventar</span><p>Sem GPS o registro não entra. A foto só entra até 30 minutos depois do registro. Quem é de fora não lê nada.</p></div>
        </div>
      </div></div>'''

# aba 3 · cruzamentos
cruz = [('Peça montada e data', 'Sell-out por loja (rede ou Scanntech)', 'Quanto a loja com peça vende a mais que a loja sem peça, na mesma rede e no mesmo período', 'Reforçar onde dá retorno, retirar onde não paga'),
        ('Latas em falta por SKU', 'Estoque e pedidos do distribuidor', 'A falta é da loja (sem pedido) ou da cadeia (sem estoque)?', 'Alerta ao distribuidor com a lista da loja'),
        ('Preço visível', 'Preço do encarte e da gôndola', 'Em que lojas o preço trava a compra', 'Precificador ou cupom só nessas lojas'),
        ('Data do registro', 'Calendário das ondas e lançamento AP', 'Atraso de implantação por região e por rota', 'Cobrar a rota atrasada antes do pico'),
        ('Loja e rede', 'Retail media e app da rede', 'Venda com peça e mídia contra só peça', 'Onde vale comprar mídia digital'),
        ('Balcão de degustação', 'Venda do fim de semana', 'Que degustação converte em venda', 'Levar o balcão para as lojas que respondem'),
        ('Tipo de promotor e fotos', 'Visitas contratadas da agência', 'Execução do próprio contra a do compartilhado', 'Renegociar a cobertura com dado na mão')]
linhas = ''.join(f'<tr style="--k:{i}"><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td class="q7-acao">{d}</td></tr>' for i, (a, b, c, d) in enumerate(cruz))
aba3 = f'''<div class="painel"><table class="q7-cruz">
        <thead><tr><th>O QR registra</th><th>Cruzamos com</th><th>A pergunta que responde</th><th>A ação</th></tr></thead>
        <tbody>{linhas}</tbody></table>
        <p class="q7-nota">A base de lojas do QR usa o mesmo código de loja da Friboi: o cruzamento é uma junção por loja e por semana, sem digitação.</p></div>'''

# aba 4 · painel (dados simulados)
kpi = [('312', 'de 340 lojas com peça registrada', '92%'), ('81%', 'com mix completo', 'meta 90%'), ('88%', 'com preço visível', 'meta 95%'), ('23', 'exceções abertas', '7 com mais de 3 dias')]
falta = [('Frango ao molho AP', 41), ('Feijoada', 29), ('Carne de panela', 18), ('Almôndegas AP', 14), ('Costela com mandioca', 9)]
exc = [('Loja 0142 · Atacarejo · SP Oeste', 'Sem frango ao molho AP há 2 visitas', 'Distribuidor Oeste'),
       ('Loja 0388 · Super · Campinas', 'Display de balcão fora do caixa', 'Promotor da rota 12'),
       ('Loja 0071 · Hiper · ABC', 'Preço sem etiqueta na ilha', 'Gerente da loja'),
       ('Loja 0215 · Vizinhança · Zona Norte', 'PS Alta Proteína não trocado', 'Agência, rota 4')]
mx = max(v for _, v in falta)
aba4 = f'''<div class="painel"><div class="q7-painel">
        <span class="q7-sim">Dados simulados para ilustrar o painel</span>
        <div class="q7-kpis">{"".join(f'<div style="--k:{i}"><b>{a}</b><span>{b}</span><small>{c}</small></div>' for i, (a, b, c) in enumerate(kpi))}</div>
        <div class="q7-pn">
          <div class="q7-barras"><span class="mono">Latas mais citadas em falta · registros no mês</span>
            {"".join(f'<div class="q7-b" style="--k:{i};--v:{v / mx:.3f}"><span>{n}</span><i></i><b>{v}</b></div>' for i, (n, v) in enumerate(falta))}</div>
          <div class="q7-exc"><span class="mono">Exceções com dono</span>
            {"".join(f'<div style="--k:{i}"><b>{a}</b><span>{b}</span><em>{c}</em></div>' for i, (a, b, c) in enumerate(exc))}</div>
        </div>
        <p class="q7-nota">O painel já roda para outras marcas na 75 LAB: mapa, filtros por rede e período, Excel e um link ao vivo para o cliente, sem login.</p>
      </div></div>'''

# aba 5 · vantagens
vant = [('Trade Friboi', ['<b>Cobra</b> a peça paga que não foi montada', '<b>Corrige</b> a falta em dias, não no fechamento', '<b>Decide</b> loja a loja onde reforçar', '<b>Mostra</b> à diretoria quanto da verba chegou à gôndola']),
        ('Promotor', ['Um minuto por loja', 'Câmera do próprio celular, sem aplicativo', 'Sem senha para lembrar', 'A montagem de cada peça no bolso']),
        ('Distribuidor', ['A lista exata do que falta em cada loja', 'Pedido de reposição certo, na rota certa', 'Menos troca e menos devolução de peça'])]
aba5 = f'''<div class="painel"><div class="q7-vant">
        {"".join(f'<div class="q7-v" style="--k:{i}"><span class="mono">Para o {t}</span>' + ''.join(f'<p>{x}</p>' for x in xs) + '</div>' for i, (t, xs) in enumerate(vant))}
        <div class="q7-v nao" style="--k:3"><span class="mono">O que ele não é</span><p>Não coleta dado do shopper</p><p>Não precisa de sensor nem de tablet</p><p>Não substitui o dado de venda da rede: é o que explica esse dado</p></div>
      </div>
      <p class="teoria"><svg class="ico"><use href="#i-livro"/></svg><span><b>Teoria</b> Gruen, Corsten e Bharadwaj, 2002: quando falta o produto, 31% compram em outra loja. Medir a execução é proteger a venda.</span></p></div>'''

abas = ''.join(f'<button class="aba">{n}</button>' for n in ['Como funciona', 'O que cada registro grava', 'Cruzamentos', 'Painel', 'Vantagens'])
html = f'''
  <!-- v7 · QR do promotor com as telas reais da página no sistema 75 LAB (gerado por fonte/qr.py) -->
  <section class="tela escuro qr7" data-parte="5" data-titulo="QR do promotor" data-capitulo="5 · Execução">
    <div class="marcas"><div class="par"><img class="bd" src="assets/img/logo-bordon.png" alt="Logo Bordon"><span class="x">×</span><img class="lab" src="assets/logos/logo-lime.png" alt="Logo 75 LAB"></div></div>
    <div class="miolo" data-abas>
      <h2 class="anima">O QR do promotor <em>prova a execução, loja a loja.</em></h2>
      <div class="abas-bts anima d1">{abas}</div>
      <div class="anima d2">{aba1}{aba2}{aba3}{aba4}{aba5}</div>
    </div>
    <p class="fonte">Telas reais da página do enxoval Bordon 2027, já no ar no sistema 75 LAB, fotografadas num celular de 390 px; o registro de teste foi apagado. Painel com dados simulados. Fonte da teoria: Helm e Hegenbart, Univ. Regensburg, 2011, a partir de Gruen, Corsten e Bharadwaj, GMA, 2002.</p>
    <aside class="roteiro" hidden>Este é o QR do promotor, e o que vocês veem são as telas reais: a página do enxoval Bordon já está no ar no nosso sistema, e dá para escanear agora. O promotor aponta a câmera para a etiqueta da peça, marca só as peças que vai montar naquela loja, segue o passo a passo, confere o checklist e registra em um minuto: loja, GPS, fachada, a foto da peça abastecida, as latas que estão faltando e se o preço está visível. Cada registro grava quem, onde, o quê, como ficou e quando, e as regras impedem dado inventado: sem GPS não entra. O valor está no cruzamento: com o sell-out por loja, mostramos quanto a peça vende a mais; com o estoque do distribuidor, separamos a falta da loja da falta da cadeia; com o preço, achamos onde ele trava. O painel transforma isso em exceções com dono. Para a Friboi, é cobrar o que não foi montado, corrigir a falta em dias e mostrar à diretoria quanto da verba chegou à gôndola.</aside>
  </section>
'''
(R / 'src/s14b-qr.html').write_text(html)

CSS = r'''
/* qr7 início · QR do promotor com telas reais (fonte/qr.py) */
.qr7 h2{font-size:54px;margin-bottom:14px}
.qr7 .abas-bts{margin-bottom:22px}
.q7-fluxo{display:grid;grid-template-columns:270px 1fr;gap:34px;align-items:start}
.q7-real{background:var(--am);color:var(--ink);border-radius:18px;padding:20px 20px 18px}
.q7-real .mono{font-weight:700}
.q7-code{background:#fff;border-radius:12px;padding:12px;margin:10px 0 12px;width:184px}
.q7-code img{display:block;width:160px;height:160px}
.q7-real p{font-size:15px;line-height:1.35;margin:0 0 12px}
.q7-etq{display:flex;gap:10px;align-items:center;font-size:13px;line-height:1.3}
.q7-etq img{width:62px;border-radius:6px;box-shadow:0 4px 12px rgba(0,0,0,.25);flex:none}
.q7-tels{display:grid;grid-template-columns:repeat(5,1fr);gap:18px}
.q7-tels.dois{grid-template-columns:repeat(2,1fr)}
.q7-tel{margin:0}
.q7-fr{border:6px solid #0d0504;border-radius:26px;overflow:hidden;background:#fff;aspect-ratio:390/810;box-shadow:0 18px 40px rgba(0,0,0,.45),0 0 0 1px rgba(247,241,227,.12)}
.q7-fr img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.q7-tel figcaption{display:grid;grid-template-columns:30px 1fr;column-gap:8px;margin-top:12px;align-items:start}
.q7-tel figcaption i{grid-row:span 2;width:28px;height:28px;border-radius:50%;background:var(--am);color:var(--ink);font:700 15px/28px var(--mono);text-align:center;font-style:normal}
.q7-tel figcaption b{font:600 21px/1.1 var(--titulo);text-transform:uppercase;letter-spacing:.02em}
.q7-tel figcaption span{font-size:15px;opacity:.75;line-height:1.3}
.painel.on .q7-tel{animation:q7sobe .6s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(var(--k)*.12s + .1s)}
@keyframes q7sobe{from{opacity:0;transform:translateY(34px)}}
.q7-dados{display:grid;grid-template-columns:520px 1fr;gap:44px;align-items:start}
.q7-campos{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.q7-campo{display:grid;grid-template-columns:34px 1fr;column-gap:12px;background:rgba(247,241,227,.07);border:1px solid var(--linha-cl);border-radius:14px;padding:22px 22px}
.q7-campo .ico{grid-row:span 2;width:30px;height:30px;color:var(--am)}
.q7-campo b{font:600 26px/1.05 var(--titulo);text-transform:uppercase;color:var(--am)}
.q7-campo span{font-size:17px;line-height:1.35;margin-top:4px}
.painel.on .q7-campo{animation:q7sobe .5s ease both;animation-delay:calc(var(--k)*.08s + .15s)}
.q7-trava{grid-column:1/-1;background:var(--paper);color:var(--ink);border-radius:14px;padding:14px 18px}
.q7-trava .mono{font-weight:700;color:var(--vm)}
.q7-trava p{margin:4px 0 0;font-size:17px;line-height:1.35}
.q7-cruz{width:100%;border-collapse:separate;border-spacing:0 8px;font-size:16.5px;line-height:1.3}
.q7-cruz th{font:700 12px var(--mono);letter-spacing:.06em;text-transform:uppercase;text-align:left;padding:0 14px 4px;opacity:.7}
.q7-cruz td{background:rgba(247,241,227,.07);padding:15px 16px;vertical-align:middle}
.q7-cruz td:first-child{border-radius:10px 0 0 10px;color:var(--am);width:19%}
.q7-cruz td:first-child b{font:600 21px/1.05 var(--titulo);text-transform:uppercase}
.q7-cruz td:nth-child(2){width:22%}
.q7-cruz td.q7-acao{border-radius:0 10px 10px 0;background:var(--am);color:var(--ink);font-weight:600;width:24%}
.painel.on .q7-cruz tbody tr{animation:q7lado .5s ease both;animation-delay:calc(var(--k)*.07s + .1s)}
@keyframes q7lado{from{opacity:0;transform:translateX(-24px)}}
.q7-nota{font-size:15px;opacity:.75;margin:14px 0 0}
.q7-painel{position:relative}
.q7-sim{position:absolute;right:0;top:-48px;background:var(--vm);color:#fff;font:700 12px var(--mono);letter-spacing:.06em;text-transform:uppercase;padding:6px 12px;border-radius:20px}
.q7-kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:16px}
.q7-kpis div{background:var(--paper);color:var(--ink);border-radius:14px;padding:18px 22px;display:flex;flex-direction:column}
.q7-kpis b{font:600 62px/1 var(--titulo)}
.q7-kpis span{font-size:17px;margin-top:2px}
.q7-kpis small{font:700 12px var(--mono);text-transform:uppercase;letter-spacing:.05em;color:var(--vm);margin-top:6px}
.painel.on .q7-kpis div{animation:q7sobe .5s ease both;animation-delay:calc(var(--k)*.08s)}
.q7-pn{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.q7-barras,.q7-exc{background:rgba(247,241,227,.07);border:1px solid var(--linha-cl);border-radius:14px;padding:20px 22px}
.q7-barras .mono,.q7-exc .mono{display:block;margin-bottom:10px;opacity:.75}
.q7-b{display:grid;grid-template-columns:200px 1fr 40px;gap:12px;align-items:center;font-size:16.5px;margin:17px 0}
.q7-b i{height:20px;border-radius:10px;background:var(--am);transform-origin:left;transform:scaleX(var(--v))}
.painel.on .q7-b i{animation:q7barra .9s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(var(--k)*.1s + .3s)}
@keyframes q7barra{from{transform:scaleX(0)}}
.q7-b b{font:600 20px var(--titulo);text-align:right}
.q7-exc div{display:grid;grid-template-columns:1fr auto;column-gap:12px;padding:12px 0;border-top:1px solid var(--linha-cl);font-size:16px;line-height:1.3}
.q7-exc div b{font-weight:600}
.q7-exc div span{grid-column:1;opacity:.8}
.q7-exc div em{grid-column:2;grid-row:1/span 2;align-self:center;font-style:normal;font:700 11.5px var(--mono);text-transform:uppercase;letter-spacing:.05em;background:var(--am);color:var(--ink);padding:5px 9px;border-radius:14px;white-space:nowrap}
.painel.on .q7-exc div{animation:q7lado .5s ease both;animation-delay:calc(var(--k)*.1s + .4s)}
.q7-vant{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.q7-v{background:rgba(247,241,227,.07);border:1px solid var(--linha-cl);border-radius:16px;padding:26px 24px}
.q7-v .mono{display:block;font-weight:700;font-size:14px;color:var(--am);margin-bottom:10px}
.q7-v p{font-size:19px;line-height:1.35;margin:0;padding:15px 0;border-top:1px solid var(--linha-cl)}
.q7-v p b{color:var(--am)}
.q7-v:first-child{background:var(--am);color:var(--ink);border-color:var(--am)}
.q7-v:first-child .mono,.q7-v:first-child p b{color:var(--ink)}
.q7-v:first-child p{border-color:rgba(27,10,7,.2)}
.q7-v.nao{background:transparent;border-style:dashed}
.q7-v.nao .mono{color:var(--paper);opacity:.75}
.painel.on .q7-v{animation:q7sobe .55s ease both;animation-delay:calc(var(--k)*.1s + .1s)}
.qr7 .teoria{margin-top:26px;font-size:17px}
.pdf .qr7 *{animation:none!important}
.cel .q7-fluxo,.cel .q7-dados,.cel .q7-pn,.cel .q7-vant{grid-template-columns:1fr}
.cel .q7-tels{grid-template-columns:repeat(2,minmax(0,1fr))}
.cel .q7-kpis{grid-template-columns:repeat(2,minmax(0,1fr))}
.cel .q7-campos{grid-template-columns:1fr}
.cel .q7-sim{position:static;display:inline-block;margin-bottom:10px}
.cel .q7-b{grid-template-columns:120px 1fr 30px;font-size:13px}
.cel .q7-cruz,.cel .q7-cruz tbody,.cel .q7-cruz tr,.cel .q7-cruz td{display:block;width:auto!important}
.cel .q7-cruz thead{display:none}
.cel .q7-cruz tr{margin-bottom:12px}
.cel .q7-cruz td{border-radius:0!important}
.cel .q7-cruz td:first-child{border-radius:10px 10px 0 0!important}
.cel .q7-cruz td.q7-acao{border-radius:0 0 10px 10px!important}
.cel .q7-real{max-width:340px}
/* qr7 fim */
'''
v5 = (R / 'src/v5.css').read_text()
v5 = re.sub(r'\n/\* qr7 início[\s\S]*?/\* qr7 fim \*/\n', '\n', v5)
(R / 'src/v5.css').write_text(v5.rstrip('\n') + '\n' + CSS)
print('qr ok')
