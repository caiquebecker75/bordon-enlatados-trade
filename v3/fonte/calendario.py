#!/usr/bin/env python3
# v5 (02/12/2026): calendário 2027 DETALHADO. Aba "O ano" com a intensidade dos 12 meses e uma aba por trimestre
# com a grade completa mês a mês: datas, produtos, peças, canal, tipo da ação (pedido da Friboi, e-mail de 26/11),
# encarte e digital, Alta Proteína e como medimos. Gera src/s13-calendario.html.
# Datas móveis de 2027: Páscoa 28/03 (cômputo gregoriano), Carnaval 09/02 (Páscoa menos 47), Mães 09/05,
# Pais 08/08 (2º domingo), Black Friday 26/11 (dia seguinte ao 4º quinta de novembro).
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent

M = [
 dict(m='Jan', t='Férias: jantar sem fogão quente', h=2, datas='Férias escolares',
      prod='Salsicha, maionese de frango, carne desfiada', pecas='Clip strip no pão e na padaria · faixa Lanche · stopper 3 min',
      canal='Super e vizinhança', tipo='Promopack e cross: salsicha com pão e batata palha', dig='Receita de cachorro-quente no encarte de férias e no app',
      ap='Produção do produto (Friboi)', med='Lojas com cross montado no QR · venda de salsicha contra dezembro'),
 dict(m='Fev', t='Carnaval: petisco pronto', h=2, datas='Carnaval, 09/02',
      prod='Salsicha aperitivo, salsicha ao molho', pecas='Display de balcão gravitacional junto das bebidas · wobbler com selo',
      canal='Vizinhança e atacarejo', tipo='Pack virtual: salsicha aperitivo mais salsicha ao molho', dig='"Petisco pronto" no app do varejo e na busca patrocinada',
      ap='Pré-lançamento: lojas, mix, estoque e peças conferidos', med='Giro do display de balcão por loja'),
 dict(m='Mar', t='Onda 1 e lançamento Alta Proteína', h=3, datas='Consumidor, 15/03 · Páscoa, 28/03',
      prod='Linha completa', pecas='Ilha capa pallet · testeira e faixas · precificador · balcão de degustação',
      canal='Atacarejo e hiper', tipo='Degustação no fim de semana e ponto extra', dig='Encarte de estreia do Ponto Pronto · retail media Alta Proteína a partir de 1º/3',
      ap='Estreia: display de linha, capa de palete, degustação e retail media', med='Lojas com ponto validado no QR · nota de loja perfeita, a base do ano'),
 dict(m='Abr', t='Volta à rotina: jantar em 3 minutos', h=2, datas='Rotina depois da Páscoa',
      prod='Carne de panela, bolonhesa, almôndegas', pecas='Clip strip no corredor de massas e arroz · stopper 3 min',
      canal='Supermercado', tipo='Cross de refeição com massa e arroz', dig='Busca "jantar rápido" e receitas de 3 minutos no app',
      ap='Leitura de 2 semanas · cupom só onde a rede testar o preço', med='Venda nas lojas com e sem clip strip'),
 dict(m='Mai', t='Onda 2 e Dia das Mães', h=3, datas='Dia das Mães, 09/05',
      prod='Pratos prontos', pecas='Display lata gigante · faixas por ocasião · display de balcão no bairro',
      canal='Super e vizinhança', tipo='Pack virtual: combo jantar "folga da cozinha"', dig='"Folga da cozinha" no encarte e no app',
      ap='Leitura do piloto: escalar, corrigir ou pausar por loja · retail media até 1º/5', med='Implantação da onda 2 no QR · falta abaixo de 5%'),
 dict(m='Jun', t='Inverno e São João', h=3, datas='Namorados, 12/06 · São João, 24/06',
      prod='Feijoada, costela com mandioca, carne desfiada', pecas='Ilha capa pallet com feijoada · balcão de degustação reforçado',
      canal='Atacarejo e Nordeste', tipo='Compre e ganhe: concha inox, 3.000 unidades', dig='Encarte junino com cross de cuscuz no Nordeste',
      ap='Fim do digital (1º/6) · escala só nas lojas aprovadas', med='Conchas resgatadas por loja · venda de feijoada'),
 dict(m='Jul', t='Férias de inverno: caldos e feijoada', h=2, datas='Férias escolares',
      prod='Feijoada, carne em cubos, salsicha', pecas='Testeira de inverno · wobbler com selo',
      canal='Hiper e digital', tipo='Shrink de brinde: bowl com tampa, 3.000 unidades', dig='Sábado de feijoada no encarte e no app',
      ap='Manutenção nas lojas escaladas', med='Sell-out do shrink contra junho'),
 dict(m='Ago', t='Dia dos Pais: sábado de feijoada', h=2, datas='Dia dos Pais, 08/08',
      prod='Feijoada, costela com mandioca', pecas='Ilha com combo farofa e couve · faixa Família',
      canal='Hiper e super', tipo='Promopack e cross: feijoada com farofa e couve', dig='Receita do sábado no app e nas redes do varejo',
      ap='Manutenção', med='Venda do combo por loja'),
 dict(m='Set', t='Cestas e Dia do Cliente', h=2, datas='Dia do Cliente, 15/09',
      prod='Carne em conserva, salsicha, feijoada', pecas='Catálogo para montadoras de cestas',
      canal='Cestas e atacarejo', tipo='Condição por volume para cestas', dig='Catálogo digital para empresas',
      ap='Proposta de entrada nas cestas', med='Pedidos de cestas · leitura do 1º semestre'),
 dict(m='Out', t='Dia das Crianças: lanche pronto', h=1, datas='Dia das Crianças, 12/10',
      prod='Salsicha, maionese de frango', pecas='Kit cachorro-quente · stopper · ajuste das peças pela leitura',
      canal='Super e digital', tipo='Cupom de desconto no app: kit lanche', dig='Cupom no app da rede',
      ap='Manutenção', med='Cupons resgatados por loja'),
 dict(m='Nov', t='Black Friday: abastecer a despensa', h=3, datas='Black Friday, 26/11',
      prod='Itens de giro em caixa', pecas='Capa pallet · precificador com preço por caixa',
      canal='Atacarejo e digital', tipo='Leve mais, pague menos', dig='Black Friday no app e no marketplace da rede',
      ap='Kit da linha na Black Friday', med='Venda por caixa contra novembro de 2026'),
 dict(m='Dez', t='Fim de ano: ceia e dias seguintes', h=2, datas='Natal, 25/12',
      prod='Fiambre, salsicha aperitivo, feijoada', pecas='Display de balcão Petisco · testeira de fim de ano',
      canal='Todos os canais', tipo='Cashback no app da rede, onde houver', dig='Cestas de Natal e petisco da ceia no app',
      ap='Leitura do ano', med='Leitura do ano e plano 2028'),
]
TRI = [('1º trimestre', M[0:3]), ('2º trimestre', M[3:6]), ('3º trimestre', M[6:9]), ('4º trimestre', M[9:12])]
LIN = [('Datas', 'datas'), ('Produtos em foco', 'prod'), ('Peças na loja', 'pecas'), ('Canal em destaque', 'canal'),
       ('Tipo da ação', 'tipo'), ('Encarte, app e digital', 'dig'), ('Alta Proteína', 'ap'), ('Como medimos', 'med')]

# aba 1: o ano (barras por mês, clicáveis: levam à aba do trimestre)
ano = ''.join(f'''<button class="c5-m h{x["h"]}{" ap" if x["m"] in ("Fev", "Mar", "Abr", "Mai") else ""}" data-aba-ir="{1 + i // 3}" style="--k:{i}">
          <span class="c5-mn">{x["m"]}</span><i class="c5-bar"></i><b>{x["t"]}</b><small>{x["datas"]}</small></button>''' for i, x in enumerate(M))
pns = [f'''<div class="painel"><div class="c5-ano">{ano}</div>
        <div class="c5-leg"><span><i class="h1"></i>Manutenção</span><span><i class="h2"></i>Ativação</span><span><i class="h3"></i>Pico: ponto extra, degustação e encarte</span><span><b class="ponto-ap"></b>Alta Proteína</span><span class="c5-dica">Clique num mês para ver o detalhe</span></div></div>''']
for nome, ms in TRI:
    cab = ''.join(f'<th class="h{x["h"]}"><span>{x["m"]} · 2027</span><b>{x["t"]}</b></th>' for x in ms)
    corpo = ''
    for rot, k in LIN:
        cl = ' class="tr-tipo"' if k == 'tipo' else (' class="tr-ap"' if k == 'ap' else '')
        corpo += f'<tr{cl}><th>{rot}</th>' + ''.join(f'<td>{x[k] or "Sem ação específica"}</td>' for x in ms) + '</tr>'
    cards = ''.join(f'<div class="c5-card h{x["h"]}"><span>{x["m"]} · 2027</span><b>{x["t"]}</b><dl>' + ''.join(f'<dt>{rot}</dt><dd>{x[k]}</dd>' for rot, k in LIN) + '</dl></div>' for x in ms)
    pns.append(f'<div class="painel"><table class="c5-tab"><thead><tr><th></th>{cab}</tr></thead><tbody>{corpo}</tbody></table><div class="c5-cards">{cards}</div></div>')

abas = '<button class="aba">O ano</button>' + ''.join(f'<button class="aba">{n}</button>' for n, _ in TRI)
html = f'''
  <!-- v5 · calendário 2027 detalhado: o ano e um trimestre por aba (gerado por fonte/calendario.py) -->
  <section class="tela escuro cal5" data-parte="4" data-titulo="Calendário 2027" data-capitulo="4 · Como">
    <div class="marcas"><div class="par"><img class="bd" src="assets/img/logo-bordon.png" alt="Logo Bordon"><span class="x">×</span><img class="lab" src="assets/logos/logo-lime.png" alt="Logo 75 LAB"></div></div>
    <div class="miolo" data-abas>
      <h2 class="anima">Doze meses, <em>uma ação certa em cada um.</em></h2>
      <div class="abas-bts anima d1">{abas}</div>
      <div class="anima d2">{"".join(pns)}</div>
    </div>
    <p class="fonte">Datas de 2027 calculadas pelas regras de cada data. Brindes informados pela Friboi: 3.000 conchas inox e 3.000 bowls com tampa, nas datas de inverno, com feijoada e caldos. Teoria: Romaniuk, 2023, cada data forte é um momento de compra; a mecânica segue a barreira (degustação para o sabor, cross para a ocasião, cupom só quando o preço trava).</p>
    <aside class="roteiro" hidden>O calendário de 2027, agora completo. Na primeira aba, o ano: três picos de força, março com a onda 1 e a estreia da Alta Proteína, maio e junho com a onda 2, Dia das Mães, inverno e São João, e novembro com a Black Friday. Nas outras abas, cada trimestre mês a mês: as datas, os produtos em foco, as peças que vão para a loja, o canal, o tipo da ação, o encarte e o digital, o que acontece com a Alta Proteína e como medimos. A regra é a mesma do ano todo: a mecânica segue a barreira. Os brindes que a Friboi já tem entram no inverno: concha inox no compre e ganhe de junho e bowl com tampa no shrink de julho.</aside>
  </section>
'''
(R / 'src/s13-calendario.html').write_text(html)
print('calendário ok')
