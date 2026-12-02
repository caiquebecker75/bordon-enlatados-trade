#!/usr/bin/env python3
# v6 (02/12/2026): cronograma de ponta a ponta da execução, pedido do Caique ("ficou feio e simplista").
# Gera src/s14-execucao.html com cinco abas:
#   1. Ponta a ponta: dez/26 a dez/27 em faixas (aprovação, arte, engenharia e compra, produção, logística,
#      instalação, ativação, QR e equipe, medição). Cada troca do ano tem a sua cor e desce como uma escada.
#   2. Até a estreia: zoom semanal de 07/12 a 14/03 com 21 tarefas, dono, caminho crítico, recesso e Carnaval.
#   3. A esteira de cada troca: as seis trocas do ano com as datas de cada passo.
#   4. Prazos que não podem escorregar: seis marcos e o que acontece se atrasar.
#   5. Quem faz: a matriz de papéis (fonte/raci.html).
# Premissas: sim da diretoria até 11/12/2026; recesso de 24/12 a 03/01; Carnaval 08 e 09/02/2027;
# produção de referência 75 LAB (pesadas em até 30 dias úteis no lote cheio, leves em 10).
import datetime as dt, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
def P(s):  # 'dd/mm/aa'
    d, m, a = map(int, s.split('/'))
    return dt.date(2000 + a, m, d)

def curto(d): return d.strftime('%d/%m')

def pos(t0, t1, a, b):
    tot = (t1 - t0).days
    return (a - t0).days / tot * 100, ((b - a).days + 1) / tot * 100

MES = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez']

def meses(t0, t1, ano_em=(1, 12)):
    out, d = '', dt.date(t0.year, t0.month, 1)
    while d <= t1:
        n = dt.date(d.year + (d.month == 12), d.month % 12 + 1, 1)
        a, b = max(d, t0), min(n - dt.timedelta(days=1), t1)
        l, w = pos(t0, t1, a, b)
        ano = f'<small>{str(d.year)[2:]}</small>' if d.month in ano_em or d == dt.date(t0.year, t0.month, 1) else ''
        out += f'<span class="cr-mes" style="left:{l:.3f}%;width:{w:.3f}%">{MES[d.month-1]}{ano}</span>'
        d = n
    return out

# ---------------------------------------------------------------- 1. ponta a ponta
T0, T1 = P('07/12/26'), P('31/12/27')
CIC = [  # (chave, nome, na loja)
    ('c1', 'Estreia: onda 1 e Alta Proteína', '01/03'),
    ('c2', 'Onda 2: super e vizinhança', '07/05'),
    ('c3', 'Inverno e São João', '07/06'),
    ('c4', 'Dia dos Pais', '30/07'),
    ('c5', 'Dia das Crianças', '01/10'),
    ('c6', 'Black Friday e fim de ano', '12/11'),
]
# esteira de cada troca: arte, aprovação, produção, kits e entrega, instalação, leitura
EST = {
    'c1': [('14/12/26', '22/01/27'), ('04/01/27', '15/01/27'), ('18/01/27', '12/02/27'), ('16/02/27', '26/02/27'), ('22/02/27', '05/03/27'), ('15/03/27', '19/03/27')],
    'c2': [('22/03/27', '25/03/27'), ('29/03/27', '31/03/27'), ('05/04/27', '23/04/27'), ('26/04/27', '30/04/27'), ('28/04/27', '07/05/27'), ('17/05/27', '21/05/27')],
    'c3': [('12/04/27', '23/04/27'), ('26/04/27', '30/04/27'), ('03/05/27', '21/05/27'), ('24/05/27', '28/05/27'), ('31/05/27', '07/06/27'), ('05/07/27', '09/07/27')],
    'c4': [('07/06/27', '15/06/27'), ('16/06/27', '18/06/27'), ('21/06/27', '09/07/27'), ('12/07/27', '16/07/27'), ('19/07/27', '30/07/27'), ('16/08/27', '20/08/27')],
    'c5': [('09/08/27', '20/08/27'), ('23/08/27', '27/08/27'), ('30/08/27', '10/09/27'), ('13/09/27', '17/09/27'), ('20/09/27', '01/10/27'), ('18/10/27', '22/10/27')],
    'c6': [('30/08/27', '10/09/27'), ('13/09/27', '17/09/27'), ('20/09/27', '15/10/27'), ('18/10/27', '29/10/27'), ('01/11/27', '12/11/27'), ('13/12/27', '17/12/27')],
}
EXTRA_INST = ('c6', '29/11/27', '03/12/27', 'troca para o fim de ano')
PASSOS = ['Arte e ajuste', 'Aprovação Bordon', 'Produção', 'Kits e entrega', 'Instalação', 'Leitura']
DONO = ['75 LAB', 'Marketing e trade Bordon', 'Fornecedores', 'Operador e distribuidores', 'Promotoria', '75 LAB']

def barra(t0, t1, a, b, cl, k, rot='', tit=''):
    l, w = pos(t0, t1, P(a), P(b))
    r = f'<em>{rot}</em>' if rot else ''
    return f'<i class="cr-b {cl}" style="left:{l:.3f}%;width:{w:.3f}%;--k:{k}" title="{tit or rot} · {a[:5]} a {b[:5]}">{r}</i>'

def faixa_ciclos(idx, extra_rot=None):
    out = ''
    for n, (c, nome, _) in enumerate(CIC):
        a, b = EST[c][idx]
        rot = extra_rot(c, a, b) if extra_rot else ''
        out += barra(T0, T1, a, b, c, n, rot, nome)
    return out

lanes = []
# aprovação Bordon: o sim + as aprovações de cada troca + o plano 2028
ap = barra(T0, T1, '07/12/26', '11/12/26', 'c0', 0, '', 'Sim da diretoria e verba') + faixa_ciclos(1) + barra(T0, T1, '13/12/27', '17/12/27', 'c0', 7, '', 'Plano 2028')
lanes.append(('Decisão e aprovação', 'Bordon', ap, ''))
lanes.append(('Arte e ajuste', '75 LAB', faixa_ciclos(0), ''))
eng = barra(T0, T1, '14/12/26', '23/12/26', 'c1', 0, '', 'Projeto executivo e cotação') + barra(T0, T1, '04/01/27', '15/01/27', 'c1', 1, '', 'Pedido de compra, protótipo e teste de carga') + barra(T0, T1, '29/03/27', '02/04/27', 'c2', 2, '', 'Liberação do lote 2 pela leitura')
lanes.append(('Engenharia e compra', '75 LAB e Suprimentos', eng, ''))
lanes.append(('Produção', 'Fornecedores', faixa_ciclos(2), ''))
lanes.append(('Kits e entrega nas 8 praças', 'Operador e distribuidores', faixa_ciclos(3), ''))
inst = faixa_ciclos(4) + barra(T0, T1, EXTRA_INST[1], EXTRA_INST[2], 'c6', 6, '', 'Troca para o fim de ano')
lanes.append(('Instalação e troca', 'Promotoria e 75 LAB', inst, ''))
at = ''.join(barra(T0, T1, a, b, 'cr-at', k, r, t) for k, (a, b, r, t) in enumerate([
    ('01/03/27', '30/04/27', 'Retail media AP', 'Retail media Alta Proteína'), ('01/05/27', '31/05/27', 'Digital AP', 'Digital Alta Proteína'),
    ('01/06/27', '30/06/27', 'Concha', 'Compre e ganhe: concha inox, 3.000'), ('01/07/27', '31/07/27', 'Bowl', 'Shrink de brinde: bowl com tampa, 3.000'),
    ('02/08/27', '14/08/27', 'Combo', 'Promopack e cross do Dia dos Pais'), ('01/09/27', '30/09/27', 'Cestas', 'Condição por volume para cestas'),
    ('01/10/27', '12/10/27', 'Cupom', 'Cupom no app: kit lanche'), ('15/11/27', '30/11/27', 'BF', 'Black Friday: leve mais, pague menos'),
    ('01/12/27', '31/12/27', 'Cashback', 'Cashback no app da rede')]))
at += barra(T0, T1, '06/03/27', '19/12/27', 'cr-deg', 0, 'Degustação nos fins de semana, balcões replotados', 'Degustação nos fins de semana')
lanes.append(('Ativação na loja e no digital', 'Trade, marketing e promotoria', at, ' cr-alta'))
qr = barra(T0, T1, '04/01/27', '29/01/27', 'c1', 0, 'Sistema QR', 'Sistema QR: lojas, rotas e peças') + barra(T0, T1, '01/02/27', '05/02/27', 'c1', 1, '', 'Piloto do QR em 3 lojas') + barra(T0, T1, '15/02/27', '26/02/27', 'c1', 2, '', 'Treinamento de promotores, vendedores e distribuidores') + barra(T0, T1, '19/04/27', '23/04/27', 'c2', 3, '', 'Treinamento da onda 2')
qr += barra(T0, T1, '01/03/27', '31/12/27', 'cr-rep', 0, 'Reposição de peça avariada pela foto do QR', 'Reposição pelo QR')
lanes.append(('QR, equipe e reposição', '75 LAB e promotoria', qr, ' cr-alta'))
# medição: tiques semanais do painel + portões de decisão
med = ''
d = P('01/03/27')
while d <= T1:
    l, _ = pos(T0, T1, d, d); med += f'<i class="cr-tq" style="left:{l:.3f}%"></i>'; d += dt.timedelta(days=7)
for k, (s, r) in enumerate([('19/03/27', 'Leitura de 2 semanas'), ('21/05/27', 'Piloto AP: escalar?'), ('09/07/27', 'Semestre'), ('17/12/27', 'Ano e plano 2028')]):
    l, _ = pos(T0, T1, P(s), P(s)); med += f'<span class="cr-gate{" fim" if l > 90 else ""}" style="left:{l:.3f}%;--k:{k}"><i></i><b>{r}</b></span>'
lanes.append(('Medição e decisão', '75 LAB e trade Bordon', med, ' cr-med'))

MARCOS = [('11/12/26', 'Sim'), ('15/01/27', 'Artes aprovadas'), ('01/03/27', 'Estreia'), ('09/05/27', 'Mães'), ('24/06/27', 'São João'), ('08/08/27', 'Pais'), ('12/10/27', 'Crianças'), ('26/11/27', 'Black Friday'), ('25/12/27', 'Natal')]
mk = ''.join(f'<span class="cr-mk{" b" if k % 2 else ""}{" fim" if pos(T0, T1, P(s), P(s))[0] > 94 else ""}" style="left:{pos(T0, T1, P(s), P(s))[0]:.3f}%;--k:{k}"><i></i><b>{r}</b><small>{s[:5]}</small></span>' for k, (s, r) in enumerate(MARCOS))
def guias(t0, t1, marcos):
    g, d = '', dt.date(t0.year, t0.month, 1)
    while d <= t1:
        if d > t0: g += f'<i class="gm" style="left:{pos(t0, t1, d, d)[0]:.3f}%"></i>'
        d = dt.date(d.year + (d.month == 12), d.month % 12 + 1, 1)
    return g + ''.join(f'<i class="gk" style="left:{pos(t0, t1, P(s), P(s))[0]:.3f}%"></i>' for s, _ in marcos)
lin = ''.join(f'<div class="cr-ln{x}"><div class="cr-nm"><b>{n}</b><span>{q}</span></div><div class="cr-tr">{b}</div></div>' for n, q, b, x in lanes)
leg = ''.join(f'<span><i class="{c}"></i>{n}</span>' for c, n, _ in CIC)
p1 = f'''<div class="painel"><div class="cr-pp">
          <div class="cr-ln cr-topo"><div class="cr-nm"></div><div class="cr-tr"><div class="cr-meses">{meses(T0, T1)}</div><div class="cr-mks">{mk}</div></div></div>
          <div class="cr-corpo"><div class="cr-guias">{guias(T0, T1, MARCOS)}</div>{lin}</div>
          <div class="cr-leg"><span class="cr-leg-t">Cada cor é uma troca na loja:</span>{leg}</div>
        </div></div>'''

# ---------------------------------------------------------------- 2. até a estreia (semanal)
Z0, Z1 = P('07/12/26'), P('14/03/27')
TAR = [  # grupo, tarefa, dono, início, fim, crítico
    ('Partida', 'Diretoria aprova e libera a verba', 'Trade Bordon', '07/12/26', '11/12/26', 1),
    ('Partida', 'Kickoff, lojas por onda e por praça', 'Bordon e 75 LAB', '14/12/26', '18/12/26', 0),
    ('Arte', 'Ajuste das artes Ponto Pronto, peça a peça', '75 LAB', '14/12/26', '23/12/26', 0),
    ('Arte', 'Artes finais da Alta Proteína pela criação', 'Marketing Bordon', '14/12/26', '08/01/27', 0),
    ('Arte', 'Aprovação em 2 rodadas, com regulatório', 'Marketing Bordon', '04/01/27', '15/01/27', 1),
    ('Arte', 'Arte final 1:1 com faca e prova de cor', '75 LAB', '11/01/27', '22/01/27', 1),
    ('Engenharia e compra', 'Visita às lojas e vistoria dos 40 balcões', '75 LAB e promotoria', '14/12/26', '23/12/26', 0),
    ('Engenharia e compra', 'Cotação com fornecedores e equalização', '75 LAB', '14/12/26', '23/12/26', 1),
    ('Engenharia e compra', 'Pedido de compra', 'Suprimentos Friboi', '04/01/27', '08/01/27', 1),
    ('Engenharia e compra', 'Protótipo e teste de carga das pesadas', 'Fornecedor e 75 LAB', '04/01/27', '15/01/27', 1),
    ('Produção', 'Estruturas: aramado, corte e vinco', 'Fornecedor', '18/01/27', '12/02/27', 0),
    ('Produção', 'Impressão e acabamento das pesadas', 'Fornecedor', '25/01/27', '12/02/27', 1),
    ('Produção', 'Peças leves e etiquetas QR', 'Fornecedor', '01/02/27', '12/02/27', 0),
    ('Produção', 'Replotagem dos balcões da onda 1', 'Fornecedor', '25/01/27', '19/02/27', 0),
    ('Produção', 'Inspeção do lote e foto de aprovação', '75 LAB', '15/02/27', '16/02/27', 1),
    ('QR e equipe', 'Sistema QR e piloto em 3 lojas', '75 LAB', '04/01/27', '05/02/27', 0),
    ('QR e equipe', 'Treino de promotores, vendedores e distribuidores', 'Trade Bordon e 75 LAB', '15/02/27', '26/02/27', 0),
    ('Logística', 'Kits por tipo de loja', 'Operador logístico', '16/02/27', '19/02/27', 1),
    ('Logística', 'Entrega nas 8 praças (Nordeste via distribuidor)', 'Transportadora', '17/02/27', '26/02/27', 1),
    ('Loja', 'Instalação da onda 1 e foto no QR', 'Promotoria e 75 LAB', '22/02/27', '05/03/27', 1),
    ('Loja', 'Estreia: retail media AP e degustação', 'Trade e marketing', '01/03/27', '14/03/27', 0),
]
sem = ''
d = Z0
while d <= Z1:
    l, w = pos(Z0, Z1, d, d + dt.timedelta(days=6)); sem += f'<span class="cr-sem" style="left:{l:.3f}%;width:{w:.3f}%">{d.day:02d}</span>'; d += dt.timedelta(days=7)
fx = ''
for a, b, r in [('24/12/26', '03/01/27', 'Recesso'), ('08/02/27', '10/02/27', 'Carnaval')]:
    l, w = pos(Z0, Z1, P(a), P(b)); fx += f'<span class="cr-fx" style="left:{l:.3f}%;width:{w:.3f}%"><b>{r}</b></span>'
MZ = [('11/12/26', 'Sim'), ('08/01/27', 'Pedido'), ('15/01/27', 'Artes e protótipo'), ('16/02/27', 'Lote aprovado'), ('01/03/27', 'Estreia')]
mz = ''.join(f'<span class="cr-mk{" b" if k % 2 else ""}" style="left:{pos(Z0, Z1, P(s), P(s))[0]:.3f}%;--k:{k}"><i></i><b>{r}</b><small>{s[:5]}</small></span>' for k, (s, r) in enumerate(MZ))
rows, ant = '', None
for k, (g, tf, q, a, b, c) in enumerate(TAR):
    l, w = pos(Z0, Z1, P(a), P(b))
    txt = f'{a[:5]} a {b[:5]}' if a != b else a[:5]
    dentro = w > 9.5
    bar = f'<i class="cr-b {"crit" if c else "norm"}" style="left:{l:.3f}%;width:{w:.3f}%;--k:{k}">{"<em>" + txt + "</em>" if dentro else ""}</i>' + ('' if dentro else f'<em class="cr-fora" style="left:calc({l + w:.3f}% + 8px);--k:{k}">{txt}</em>')
    novo = g != ant; ant = g
    rows += f'<div class="cr-zl{" g1" if novo else ""}"><span class="cr-zg">{g if novo else ""}</span><b>{tf}</b><span class="cr-zq">{q}</span><div class="cr-tr">{bar}</div></div>'
p2 = f'''<div class="painel"><div class="cr-ze">
          <div class="cr-zl cr-topo"><span class="cr-zg"></span><b></b><span class="cr-zq"></span><div class="cr-tr"><div class="cr-meses">{meses(Z0, Z1)}</div><div class="cr-sems">{sem}</div><div class="cr-mks">{mz}</div></div></div>
          <div class="cr-zcorpo"><div class="cr-fxs">{fx}{guias(Z0, Z1, MZ).replace('class="gm"', 'class="gm z"')}</div>{rows}</div>
          <div class="cr-leg"><span><i class="crit"></i>Caminho crítico: se atrasar, a estreia atrasa</span><span><i class="norm"></i>Tarefa com folga</span><span><i class="fx"></i>Recesso e Carnaval</span><span class="cr-dica">Semanas começando na segunda-feira</span></div>
        </div></div>'''

# ---------------------------------------------------------------- 3. a esteira de cada troca
cab = ''.join(f'<span class="cr-ep" style="--k:{k}"><b>{k + 1}</b>{p}<small>{DONO[k]}</small></span>' for k, p in enumerate(PASSOS))
lin3 = ''
for n, (c, nome, loja) in enumerate(CIC):
    cel = ''
    for k, (a, b) in enumerate(EST[c]):
        x = f'{a[:5]} a {b[:5]}'
        if c == 'c6' and k == 4: x += f'<small>e {EXTRA_INST[1][:5]} a {EXTRA_INST[2][:5]}, {EXTRA_INST[3]}</small>'
        cel += f'<span class="cr-ec" data-p="{PASSOS[k]}">{x}</span>'
    lin3 += f'<div class="cr-el" style="--k:{n}"><div class="cr-en"><i class="{c}"></i><b>{nome}</b><small>na loja até {loja}</small></div>{cel}</div>'
p3 = f'''<div class="painel"><div class="cr-est">
          <div class="cr-el cr-ecab"><div class="cr-en"><b>Troca</b></div>{cab}</div>
          {lin3}
          <p class="cr-enota"><b>A regra da esteira:</b> a arte começa seis a dez semanas antes da data na loja. A próxima troca já está em arte enquanto a anterior é instalada, e a leitura de cada uma corrige a seguinte.</p>
        </div></div>'''

# ---------------------------------------------------------------- 4. prazos que não podem escorregar
PZ = [
    ('11/12', 'Sim da diretoria com verba', 'cada semana de atraso empurra a estreia, que já encosta no retail media de 1º/3.'),
    ('08/01', 'Pedido de compra emitido', 'sem pedido, as estruturas não começam e o lote 1 não fica pronto até 12/02.'),
    ('15/01', 'Artes e protótipo aprovados', 'a impressão de 25/01 atrasa. Saída: instalar a onda 1 em duas levas, hiper primeiro.'),
    ('16/02', 'Lote 1 aprovado na inspeção', 'o Nordeste, que leva até 10 dias pelo distribuidor, recebe depois da estreia.'),
    ('01/03', 'Estreia com peça instalada e foto no QR', 'a mídia leva o shopper a uma gôndola sem ponto. Loja sem foto não entra no retail media.'),
    ('19/03', 'Leitura de 2 semanas', 'é ela que decide escalar, corrigir ou pausar loja a loja: a onda 2 leva só o que funcionou.'),
]
CAD = [('Sim e verba', '07 a 11/12'), ('Cotação', '14 a 23/12'), ('Pedido', '04 a 08/01'), ('Artes e protótipo', 'até 15/01'), ('Arte final', '11 a 22/01'), ('Impressão', '25/01 a 12/02'), ('Inspeção', '15 e 16/02'), ('Kits', '16 a 19/02'), ('Entrega', '17 a 26/02'), ('Instalação', '22/02 a 05/03')]
cad = ''.join(f'<li style="--k:{k}"><b>{a}</b><small>{b}</small></li>' for k, (a, b) in enumerate(CAD))
cards = ''.join(f'<div class="cr-pz" style="--k:{k}"><span class="cr-pzd">{d}</span><b>{t}</b><p><em>Se escorregar:</em> {s}</p></div>' for k, (d, t, s) in enumerate(PZ))
p4 = f'''<div class="painel"><div class="cr-pzs">{cards}</div>
        <div class="cr-cad"><span>O caminho crítico até a estreia, em ordem</span><ol>{cad}</ol></div>
        <p class="teoria"><svg class="ico"><use href="#i-livro"/></svg><span><b>Teoria</b> Kelley e Walker, 1959, método do caminho crítico: o prazo é o da sequência mais longa. Compra, estrutura, kit e instalação não têm folga; o resto pode correr em paralelo.</span></p></div>'''

# 5. quem faz: matriz de papéis na ordem da esteira
COLS = ['Marketing Bordon', 'Trade Bordon', 'Suprimentos Friboi', 'Fornecedores', 'Distribuidor', 'Varejista', 'Promotoria', '75 LAB']
RACI = [
    ('Arte e ajuste das peças', 'A C · I · · · R'),
    ('Aprovação e regulatório', 'RA C · · · · · C'),
    ('Lojas por onda e espaço negociado', 'I RA · · C C I C'),
    ('Executivo, cotação e pedido', 'I A R C · · · R'),
    ('Produção e inspeção do lote', 'I I C R · · · A'),
    ('Kits e entrega nas 8 praças', '· I I R R · I A'),
    ('Instalação e troca, com foto no QR', 'I A · · C C R C'),
    ('Degustação e brindes', 'C A · · C C R I'),
    ('Encarte, app e retail media', 'A R · · · C · C'),
    ('Reposição de peça pelo QR', '· A · C I I R C'),
    ('Leitura e decisão: escalar, corrigir, pausar', 'C A · · I I I R'),
]
def chip(x):
    if x == '·': return '<span class="cr-rx">·</span>'
    return f'<span class="cr-r{x[0]}">{"R·A" if x == "RA" else x}</span>'
rr = ''.join(f'<div class="cr-rl" style="--k:{k}"><b>{n}</b>' + ''.join(f'<span class="cr-rc">{chip(x)}</span>' for x in v.split()) + '</div>' for k, (n, v) in enumerate(RACI))
raci = f'''<div class="painel"><div class="cr-raci">
          <div class="cr-rleg"><span><span class="cr-rR">R</span>faz</span><span><span class="cr-rA">A</span>aprova e responde</span><span><span class="cr-rC">C</span>é consultado</span><span><span class="cr-rI">I</span>é informado</span><span class="cr-dica">Na ordem da esteira, da arte à leitura</span></div>
          <div class="cr-rl cr-rcab"><b></b>{"".join(f'<span>{c}</span>' for c in COLS)}</div>
          {rr}
        </div></div>'''
abas = ''.join(f'<button class="aba">{n}</button>' for n in ['Ponta a ponta', 'Até a estreia', 'A esteira de cada troca', 'Prazos que não podem escorregar', 'Quem faz'])
html = f'''
  <!-- 14 · execução v6: cronograma de ponta a ponta (gerado por fonte/cronograma.py) -->
  <section class="tela escuro exec4 crono6" data-parte="5" data-titulo="Execução" data-capitulo="5 · Execução">
    <div class="marcas"><div class="par"><img class="bd" src="assets/img/logo-bordon.png" alt="Logo Bordon"><span class="x">×</span><img class="lab" src="assets/logos/logo-lime.png" alt="Logo 75 LAB"></div></div>
    <div class="miolo" data-abas>
      <div class="ex4-topo"><h2 class="anima">Do sim à estreia em 12 semanas, <em>e o ano todo na esteira.</em></h2><span class="clique anima d1"><svg><use href="#i-mao"/></svg>Clique em cada aba</span></div>
      <div class="abas-bts anima d1">{abas}</div>
      <div class="anima d2">
      {p1}
      {p2}
      {p3}
      {p4}
      {raci}
      </div>
    </div>
    <p class="fonte">Considerando o sim da diretoria até 11/12/2026, recesso de 24/12 a 03/01 e Carnaval em 08 e 09/02/2027. Produção de referência da 75 LAB: pesadas em até 30 dias úteis no lote cheio (o lote 1 leva só a onda 1), leves em até 10. Entrega no Nordeste pelo distribuidor em até 10 dias. Datas a travar no kickoff com Trade, Suprimentos e fornecedores.</p>
    <aside class="roteiro" hidden>O cronograma de ponta a ponta. Na primeira aba, o ano inteiro em faixas: aprovação, arte, engenharia e compra, produção, entrega, instalação, ativação, QR e medição. Cada cor é uma troca na loja, e dá para ver a escada: a arte de uma troca começa enquanto a anterior está sendo produzida ou instalada. Na segunda aba, o zoom semana a semana até a estreia de 1º de março: são 21 tarefas com dono, e as vermelhas formam o caminho crítico, compra, protótipo, impressão, inspeção, kits, entrega e instalação. O recesso e o Carnaval já estão descontados. Na terceira, a esteira de cada troca com as datas de cada passo, da arte à leitura. Na quarta, os seis prazos que não podem escorregar e o que acontece se escorregarem. Na última, quem faz o quê.</aside>
  </section>
'''
(R / 'src/s14-execucao.html').write_text(html)
print('cronograma ok')
