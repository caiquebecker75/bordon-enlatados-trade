#!/usr/bin/env python3
# Gera as telas do pedido de cotação (src/sNN-*.html) e a planilha de resposta (xlsx) a partir de fonte/itens.py.
# Rodar da pasta cotacao: python3 fonte/cotacao.py && python3 fonte/build.py
import pathlib, sys, html as H
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'fonte'))
from itens import ITENS, KITS, PRACAS
S = R / 'src'
for f in S.glob('s[0-9]*.html'):
    f.unlink()
POR = {i['cod']: i for i in ITENS}
def e(t): return H.escape(str(t), quote=False)
def n(q): return f'{q:,}'.replace(',', '.')
TOPO = '<div class="marcas"><div class="par"><img class="bd" src="assets/img/logo-bordon.png" alt="Logo Bordon"><span class="x">×</span><img class="lab" src="assets/logos/logo-preto.png" alt="Logo 75 LAB"></div><span class="ct-tag">Pedido de cotação · PDV 2027</span></div>'
TOPO_E = TOPO.replace('logo-preto.png', 'logo-lime.png')
telas = []

# 01 · capa
telas.append(f'''
  <section class="tela q-tema-escuro ct-capa" data-titulo="Capa" data-capitulo="Pedido de cotação">
    {TOPO_E}
    <div class="ct-capa-g">
      <div>
        <span class="destaque-cap anima">Pedido de cotação · produção de PDV</span>
        <h1 class="anima d1">Enxoval Bordon 2027: <span class="t-lime">Ponto Pronto e Alta Proteína.</span></h1>
        <p class="lead anima d2">{len([i for i in ITENS if i['cod'] != 'QR'])} peças e a etiqueta QR, com medidas, substratos, componentes, cargas, faixas de tiragem, logística e a planilha para devolver os preços.</p>
        <div class="ct-capa-n anima d3"><div><b>{len(ITENS)}</b><span>itens a cotar</span></div><div><b>{len(PRACAS)}</b><span>praças de entrega</span></div><div><b>{len(KITS)}</b><span>kits por tipo de loja</span></div></div>
      </div>
      <div class="ct-capa-img anima d2"><img src="assets/pecas/ilha-p.webp" alt="Ilha capa pallet Ponto Pronto"><img src="assets/ap/arte-display.jpg" alt="Display de linha Alta Proteína"><img src="assets/pecas/display-p.webp" alt="Display de balcão gravitacional"></div>
    </div>
    <p class="fonte">75 LAB Estratégia, Design e Produção Ltda · CNPJ 55.470.982/0001-77 · cliente final: Bordon, marca da Friboi (JBS). Documento para cotação; arte final e executivo são enviados ao fornecedor escolhido.</p>
    <aside class="roteiro" hidden>Pedido de cotação do enxoval de PDV Bordon 2027. São as peças da plataforma Ponto Pronto e do lançamento Alta Proteína, mais a etiqueta QR de cada peça. Cada ficha traz medidas, substratos, componentes, carga, montagem, embalagem, faixas de tiragem e o que o fornecedor precisa informar. A resposta vem na planilha padrão, para comparar fornecedores lado a lado.</aside>
  </section>''')

# 02 · como cotar
telas.append(f'''
  <section class="tela q-tema-claro ct-regras" data-titulo="Como cotar" data-capitulo="Pedido de cotação">
    {TOPO}
    <div class="miolo">
      <h2 class="anima">Como montar a proposta <span class="t-teal">para comparar lado a lado.</span></h2>
      <div class="ct-r-g">
        <div class="anima d1"><svg class="ico"><use href="#i-etiqueta"/></svg><b>Preço por faixa</b><p>Preço unitário em cada faixa de tiragem da ficha, com e sem impostos. Informe o regime e as alíquotas.</p></div>
        <div class="anima d1"><svg class="ico"><use href="#i-caixa"/></svg><b>Custos fixos à parte</b><p>Faca, ferramental, protótipo e prova de cor em linhas separadas, pagos uma vez.</p></div>
        <div class="anima d2"><svg class="ico"><use href="#i-relogio"/></svg><b>Prazos em dias úteis</b><p>Prazo do protótipo e prazo de produção de cada faixa, contados da aprovação do protótipo.</p></div>
        <div class="anima d2"><svg class="ico"><use href="#i-caminhao"/></svg><b>Frete e kits</b><p>Montagem de kits por loja e frete para cada uma das {len(PRACAS)} praças, por kit.</p></div>
        <div class="anima d3"><svg class="ico"><use href="#i-ciclo"/></svg><b>Alternativas, lado a lado</b><p>Pode propor outro substrato ou processo, sempre com o preço do pedido original ao lado e mantendo função e carga.</p></div>
        <div class="anima d3"><svg class="ico"><use href="#i-check"/></svg><b>Validade e pagamento</b><p>Proposta válida por 15 dias, com condição de pagamento e faturamento mínimo, se houver.</p></div>
      </div>
      <div class="ct-r-dois anima d4">
        <div><span class="mono">O fornecedor recebe da 75 LAB</span><p>Arte final 1:1 em PDF/X com sangria de 5 mm e faca em cor especial CORTE, projeto executivo (DXF e PDF) e latas reais para teste de carga, depois da escolha.</p></div>
        <div class="nao"><span class="mono">Fora desta cotação</span><p>Criação e arte final, sistema e painel do QR, mídia, degustação e brindes. Instalação nas lojas só se oferecer, em linha separada.</p></div>
      </div>
    </div>
    <aside class="roteiro" hidden>Para comparar fornecedores, a proposta precisa vir no mesmo formato: preço unitário por faixa de tiragem com e sem impostos, custos fixos como faca, ferramental e protótipo em linhas separadas, prazos em dias úteis, frete por praça e montagem de kits. Alternativas de material são bem-vindas, sempre com o preço do pedido original ao lado. A 75 LAB entrega arte final, executivo e latas reais ao fornecedor escolhido. Criação, sistema de QR, mídia e degustação não entram aqui.</aside>
  </section>''')

# 03 · enxoval em uma tela
linhas = ''.join(f'<tr><td><b>{i["cod"]}</b></td><td>{e(i["nome"])}</td><td>{e(i["linha"])}</td><td>{e(i["familia"])}</td><td>{e(i["componentes"][0][1])}</td><td>{e(i["externa"].split(" · ")[0])}</td><td>{" · ".join(n(q) for q in i["faixas"])}</td></tr>' for i in ITENS)
telas.append(f'''
  <section class="tela q-tema-claro2 ct-lista" data-titulo="O enxoval em uma tela" data-capitulo="Pedido de cotação">
    {TOPO}
    <div class="miolo">
      <h2 class="anima">O enxoval <span class="t-teal">em uma tela.</span></h2>
      <table class="ct-tab anima d1"><tr class="hd"><th>Código</th><th>Peça</th><th>Linha</th><th>Família</th><th>Substrato principal</th><th>Medida externa</th><th>Faixas de tiragem</th></tr>{linhas}</table>
    </div>
    <p class="fonte">Pesadas: estruturas que recebem produto ou ficam no chão. Médias: displays de balcão, testeira e clip strip. Leves: peças de prateleira. A Alta Proteína reaproveita estruturas do Ponto Pronto e troca só a comunicação.</p>
    <aside class="roteiro" hidden>Este é o enxoval inteiro numa tabela: código, peça, linha, família, substrato principal, medida externa e as faixas de tiragem a cotar. Os códigos PP são da plataforma Ponto Pronto, os AP do lançamento Alta Proteína, BAL é a replotagem dos balcões de degustação que a Friboi já tem, e QR é a etiqueta de cada peça.</aside>
  </section>''')

# 04 · grade e kits
faixas_tab = ''.join(f'<tr><td><b>{i["cod"]}</b></td><td>{e(i["nome"])}</td>' + ''.join(f'<td>{n(q)}</td>' for q in i['faixas']) + '<td></td>' * (5 - len(i['faixas'])) + f'<td>{e(i["unid"])}</td></tr>' for i in ITENS)
kits_html = ''.join(f'<div class="ct-kit"><b>{k}</b><span>{e(nm)}</span><ul>' + ''.join(f'<li><i>{q}</i>{c} · {e(POR[c]["nome"])}</li>' for c, q in comp) + '</ul></div>' for k, nm, comp in KITS)
telas.append(f'''
  <section class="tela q-tema-claro ct-grade" data-titulo="Grade de quantidades e kits" data-capitulo="Pedido de cotação">
    {TOPO}
    <div class="miolo" data-abas>
      <div class="ct-topo"><h2 class="anima">Faixas de tiragem <span class="t-teal">e kits por tipo de loja.</span></h2><span class="clique anima d1"><svg><use href="#i-mao"/></svg>Clique em cada aba</span></div>
      <div class="abas-bts anima d1"><button class="aba">Faixas por item</button><button class="aba">Kits por loja</button></div>
      <div class="painel"><table class="ct-tab ct-tab-f"><tr class="hd"><th>Código</th><th>Peça</th><th>Faixa 1</th><th>Faixa 2</th><th>Faixa 3</th><th>Faixa 4</th><th>Faixa 5</th><th>Unidade</th></tr>{faixas_tab}</table></div>
      <div class="painel"><div class="ct-kits">{kits_html}</div></div>
    </div>
    <p class="fonte">A lista final de lojas sai da validação com a Friboi. As faixas vão do protótipo (1 unidade) à escala; cote todas para vermos a curva de preço. Kits de referência para montagem e frete.</p>
    <aside class="roteiro" hidden>Ainda não temos o número fechado de lojas, então pedimos preço por faixa: do protótipo até a escala, para enxergar a curva de preço. Na segunda aba estão os kits de referência por tipo de loja: atacarejo e hiper, supermercado, vizinhança e os três kits da Alta Proteína. Eles servem para cotar a montagem de kits e o frete.</aside>
  </section>''')

# 05 · logística e prazos
pr = ''.join(f'<li>{e(p)}</li>' for p in PRACAS)
telas.append(f'''
  <section class="tela q-tema-escuro ct-log" data-titulo="Logística, embalagem e prazos" data-capitulo="Pedido de cotação">
    {TOPO_E}
    <div class="miolo">
      <h2 class="anima">Logística, embalagem <span class="t-lime">e prazos.</span></h2>
      <div class="ct-log-g">
        <div class="anima d1"><span class="mono">Praças de entrega</span><ul class="ct-pracas">{pr}</ul><p>Frete por kit em cada praça; entrega no endereço informado no pedido.</p></div>
        <div class="anima d2"><span class="mono">Embalagem</span><ul class="ct-li"><li>Uma caixa por kit, etiquetada com a loja e o código do kit</li><li>Peças pesadas desmontadas, em caixa plana</li><li>Até 25 kg por volume</li><li>Código e QR da peça também na caixa</li></ul></div>
        <div class="anima d3"><span class="mono">Datas que o pedido precisa cumprir</span><div class="ct-datas"><div><b>15/01</b><span>Protótipos aprovados, com teste de carga</span></div><div class="f"><b>16/02</b><span>Lote 1 (onda 1 e Alta Proteína) aprovado na inspeção; entregue nas 8 praças até 26/02</span></div><div><b>23/04</b><span>Lote 2 (supermercado e vizinhança) pronto; entregue até 30/04</span></div></div><p>Pedido de compra até 08/01. Referência da 75 LAB: pesadas em até 30 dias úteis no lote cheio, leves em até 10. Informe o seu prazo real.</p></div>
      </div>
    </div>
    <aside class="roteiro" hidden>Logística: entregamos em oito praças, São Paulo, Rio, Belo Horizonte, Vitória e as quatro praças do Nordeste e Norte do lançamento, com frete por kit. Uma caixa por kit, etiquetada com a loja, peças pesadas desmontadas e até 25 quilos por volume. As datas que o pedido precisa cumprir: protótipos aprovados em fevereiro, onda 1 entregue em março e onda 2 em maio.</aside>
  </section>''')

# fichas
for k, i in enumerate(ITENS):
    comp = ''.join(f'<tr><td><b>{e(c[0])}</b></td><td>{e(c[1])}</td><td>{e(c[2])}</td><td>{e(c[3])}</td><td>{e(c[4])}</td></tr>' for c in i['componentes'])
    chips = ''.join(f'<span>{n(q)}</span>' for q in i['faixas'])
    tema = 'q-tema-claro' if k % 2 == 0 else 'q-tema-claro2'
    caixas = ''.join(f'<div><span class="mono">{t}</span><p>{e(v)}</p></div>' for t, v in [('Carga', i['carga']), ('Montagem', i['montagem']), ('Embalagem', i['embalagem'])] if v)
    contem = 'contain'
    telas.append(f'''
  <section class="tela {tema} ct-ficha" data-titulo="{i['cod']} · {e(i['nome'])}" data-capitulo="Fichas técnicas">
    {TOPO}
    <div class="miolo ct-f-g">
      <div class="ct-f-esq anima">
        <div class="ct-f-img"><img src="assets/{i['img']}" alt="{e(i['nome'])}" data-amplia></div>
        <span class="mono">Faixas de tiragem · {e(i['unid'])}</span>
        <div class="ct-chips">{chips}</div>
      </div>
      <div class="ct-f-dir">
        <div class="ct-f-cab anima"><span class="ct-cod">{i['cod']}</span><span class="ct-lin">{e(i['linha'])} · {e(i['familia'])}</span></div>
        <h2 class="anima d1">{e(i['nome'])}</h2>
        <p class="ct-ext anima d1"><b>Medida externa</b>{e(i['externa'])}</p>
        <table class="ct-tab ct-comp anima d2"><tr class="hd"><th>Componente</th><th>Substrato e espessura</th><th>Medida</th><th>Qtd.</th><th>Impressão e acabamento</th></tr>{comp}</table>
        <div class="ct-caixas anima d3">{caixas}</div>
        <p class="ct-pede anima d4"><b>Informe também</b>{e(i['pergunta'])}</p>
      </div>
    </div>
    <aside class="roteiro" hidden>{e(i['nome'])}, código {i['cod']}. Medida externa: {e(i['externa'])}. Componentes: {e('; '.join(c[0] + ' em ' + c[1] for c in i['componentes']))}. {e(i['carga'])} Faixas de tiragem: {e(', '.join(n(q) for q in i['faixas']))}.</aside>
  </section>''')

# fim · como enviar
telas.append(f'''
  <section class="tela q-tema-lime ct-fim" data-titulo="Como enviar a proposta" data-capitulo="Pedido de cotação">
    {TOPO}
    <div class="miolo">
      <span class="destaque-cap anima">Resposta em até 5 dias úteis</span>
      <h2 class="anima d1">Preencha a planilha padrão <span class="apagada">e devolva para quem enviou este pedido.</span></h2>
      <div class="ct-fim-g anima d2">
        <a class="botao cheio seta" href="bordon-cotacao-pdv-2027-resposta.xlsx" download>Baixar a planilha de resposta</a>
        <a class="botao seta" href="bordon-cotacao-pdv-2027.pdf" download>Baixar este pedido em PDF</a>
      </div>
      <ul class="ct-fim-li anima d3"><li>Uma linha por item e faixa; custos fixos e frete nas abas próprias</li><li>Alternativas de material na aba Alternativas, com o preço original ao lado</li><li>Dúvidas técnicas: pergunte antes de cotar, para todos responderem a mesma coisa</li></ul>
    </div>
    <div class="ct-rod anima d4"><div><img src="assets/logos/logo-preto.png" alt="Logo 75 LAB">Julio · orçamentos e produção · 75 LAB<br>contato@75lab.com.br · 75lab.com.br</div><small>75 LAB Estratégia, Design e Produção Ltda · CNPJ 55.470.982/0001-77<br>CENU, Torre Norte · Av. das Nações Unidas, 12.901, Brooklin, São Paulo, SP, CEP 04578-910</small></div>
    <aside class="roteiro" hidden>Para responder, basta preencher a planilha padrão e devolver para quem enviou o pedido, em até cinco dias úteis. Uma linha por item e faixa, custos fixos e frete nas abas próprias, e alternativas de material com o preço original ao lado. Dúvidas técnicas, perguntem antes de cotar, para todos os fornecedores responderem a mesma coisa.</aside>
  </section>''')

for k, t in enumerate(telas):
    (S / f's{k + 1:02d}.html').write_text(t)
print('telas', len(telas))

# ===== planilha de resposta =====
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
wb = Workbook()
ink, lime, cinza = '050505', 'C0EE4E', 'F2F1E9'
cab = Font(bold=True, color='FFFFFF'); fcab = PatternFill('solid', fgColor=ink)
amar = PatternFill('solid', fgColor='FFF6C8'); fixo = PatternFill('solid', fgColor=cinza)
fino = Side(style='thin', color='BBBBBB'); borda = Border(left=fino, right=fino, top=fino, bottom=fino)
moeda = 'R$ #,##0.00'
def cabecalho(ws, cols, larg):
    ws.append(cols)
    for c, w in zip(ws[ws.max_row], larg):
        c.font = cab; c.fill = fcab; c.alignment = Alignment(wrap_text=True, vertical='center'); c.border = borda
        ws.column_dimensions[c.column_letter].width = w
    ws.row_dimensions[ws.max_row].height = 32
    ws.freeze_panes = ws.cell(row=ws.max_row + 1, column=1)
def linha(ws, vals, editaveis=(), fmt={}):
    ws.append(vals); r = ws.max_row
    for j, c in enumerate(ws[r], 1):
        c.border = borda; c.alignment = Alignment(wrap_text=True, vertical='top')
        if j in editaveis: c.fill = amar
        if j in fmt: c.number_format = fmt[j]
    return r

ws = wb.active; ws.title = 'Leia-me'
for t in ['Pedido de cotação · Enxoval PDV Bordon 2027 (Ponto Pronto e Alta Proteína) · 75 LAB', '',
          'Preencha só as células amarelas. Valores em reais. Prazos em dias úteis, contados da aprovação do protótipo.',
          'Aba Fornecedor: dados da empresa, regime tributário, validade e condição de pagamento.',
          'Aba Preços por faixa: preço unitário de cada item em cada faixa, sem e com impostos.',
          'Aba Custos fixos: faca, ferramental, protótipo e prova de cor, pagos uma vez por item.',
          'Aba Kits e frete: montagem de cada kit e frete por kit em cada praça.',
          'Aba Alternativas: outro substrato ou processo, com o preço do pedido original ao lado.',
          'As fichas técnicas completas estão no PDF do pedido. Dúvidas técnicas: pergunte antes de cotar.']:
    ws.append([t])
ws['A1'].font = Font(bold=True, size=14); ws.column_dimensions['A'].width = 120

ws = wb.create_sheet('Fornecedor')
cabecalho(ws, ['Campo', 'Resposta'], [40, 70])
for f in ['Razão social', 'CNPJ', 'Contato e telefone', 'E-mail', 'Cidade da fábrica', 'Regime tributário', 'Impostos incluídos no preço com impostos (%)', 'Validade da proposta (dias)', 'Condição de pagamento', 'Faturamento mínimo (R$)', 'Capacidade de produção por semana (pesadas)', 'Capacidade de produção por semana (leves)']:
    linha(ws, [f, ''], editaveis=(2,))

ws = wb.create_sheet('Preços por faixa')
cabecalho(ws, ['Código', 'Item', 'Unidade', 'Faixa (qtd.)', 'Preço unitário sem impostos', 'Preço unitário com impostos', 'Total com impostos', 'Prazo de produção (dias úteis)', 'Observações'], [9, 38, 10, 12, 16, 16, 16, 16, 40])
for i in ITENS:
    for q in i['faixas']:
        r = linha(ws, [i['cod'], i['nome'], i['unid'], q, None, None, None, None, ''], editaveis=(5, 6, 8, 9), fmt={5: moeda, 6: moeda, 7: moeda})
        ws.cell(row=r, column=7, value=f'=IF(F{r}="","",D{r}*F{r})')

ws = wb.create_sheet('Custos fixos')
cabecalho(ws, ['Código', 'Item', 'Faca e ferramental', 'Protótipo (1 un.)', 'Prova de cor', 'Prazo do protótipo (dias úteis)', 'Observações'], [9, 38, 16, 16, 14, 16, 40])
for i in ITENS:
    linha(ws, [i['cod'], i['nome'], None, None, None, None, ''], editaveis=(3, 4, 5, 6, 7), fmt={3: moeda, 4: moeda, 5: moeda})

ws = wb.create_sheet('Kits e frete')
cabecalho(ws, ['Kit', 'Tipo de loja', 'Composição', 'Montagem do kit (R$ por kit)'] + [f'Frete por kit · {p}' for p in PRACAS], [6, 32, 60, 16] + [14] * len(PRACAS))
for k, nm, comp in KITS:
    linha(ws, [k, nm, '; '.join(f'{q} x {c} {POR[c]["nome"]}' for c, q in comp), None] + [None] * len(PRACAS), editaveis=tuple(range(4, 5 + len(PRACAS))), fmt={j: moeda for j in range(4, 5 + len(PRACAS))})

ws = wb.create_sheet('Alternativas')
cabecalho(ws, ['Código', 'Item', 'O que muda (substrato ou processo)', 'Faixa (qtd.)', 'Preço unitário do pedido original', 'Preço unitário da alternativa', 'Diferença', 'Impacto em função, carga ou prazo'], [9, 30, 40, 12, 18, 18, 14, 40])
for _ in range(15):
    r = linha(ws, ['', '', '', None, None, None, None, ''], editaveis=(1, 2, 3, 4, 5, 6, 8), fmt={5: moeda, 6: moeda, 7: moeda})
    ws.cell(row=r, column=7, value=f'=IF(OR(E{r}="",F{r}=""),"",F{r}-E{r})')
dv = DataValidation(type='list', formula1='"' + ','.join(i['cod'] for i in ITENS) + '"', allow_blank=True)
ws.add_data_validation(dv); dv.add(f'A2:A{ws.max_row}')
wb.save(R / 'bordon-cotacao-pdv-2027-resposta.xlsx')
print('planilha ok')
