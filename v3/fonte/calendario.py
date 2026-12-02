#!/usr/bin/env python3
# v3 (02/12/2026): calendário 2027 com "Tipo da ação" por mês (pedido da Friboi, e-mail de 26/11) e a linha Alta Proteína.
# Gera src/s13-calendario.html. Datas móveis calculadas (Páscoa pelo cômputo gregoriano; Carnaval = Páscoa menos 47 dias).
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
# mês, tema, intensidade, datas, produtos em foco, na loja, canal, tipo da ação, Alta Proteína
M = [
 ('Jan', 'Férias: jantar sem fogão quente', 2, 'Férias escolares', 'Salsicha, maionese de frango, carne desfiada', 'Kit cachorro-quente e lanche pronto na padaria', 'Super e vizinhança', 'Promopack e cross: salsicha com pão e batata palha', ''),
 ('Fev', 'Carnaval: petisco pronto', 2, 'Carnaval, 09/02', 'Salsicha aperitivo, salsicha ao molho', 'Display de balcão Petisco junto das bebidas', 'Vizinhança e atacarejo', 'Pack virtual: salsicha aperitivo mais salsicha ao molho', 'Pré-lançamento: lojas, mix, estoque e peças conferidos'),
 ('Mar', 'Onda 1 e lançamento Alta Proteína', 3, 'Consumidor, 15/03 · Páscoa, 28/03', 'Linha completa', 'Capa de palete, ilha Ponto Pronto e degustação', 'Atacarejo e hiper', 'Degustação e ponto extra', 'Lançamento: display, capa de palete, degustação seletiva e retail media'),
 ('Abr', 'Volta à rotina: jantar em 3 minutos', 2, 'Retomada da rotina', 'Carne de panela, bolonhesa, almôndegas', 'Clip strip no corredor de massas e arroz', 'Supermercado', 'Cross de refeição com massa e arroz', 'Cupom de desconto só onde a rede testar o preço'),
 ('Mai', 'Onda 2 e Dia das Mães', 3, 'Dia das Mães, 09/05', 'Pratos prontos', 'Onda 2 em super e vizinhança; combo jantar "folga da cozinha"', 'Super e vizinhança', 'Pack virtual: combo jantar', 'Leitura do piloto: escalar, corrigir ou pausar por loja'),
 ('Jun', 'Inverno e São João', 3, 'Namorados, 12/06 · São João, 24/06', 'Feijoada, costela com mandioca, carne desfiada', 'Degustação reforçada e cross com cuscuz no Nordeste', 'Atacarejo e Nordeste', 'Compre e ganhe: concha inox, 3.000 unidades', ''),
 ('Jul', 'Férias de inverno: caldos e feijoada', 2, 'Férias escolares', 'Feijoada, carne em cubos, salsicha', 'Sábado de feijoada no encarte e no app', 'Hiper e digital', 'Shrink de brinde: bowl com tampa, 3.000 unidades', ''),
 ('Ago', 'Dia dos Pais: sábado de feijoada', 2, 'Dia dos Pais, 08/08', 'Feijoada, costela com mandioca', 'Ilha com feijoada e combo com farofa e couve', 'Hiper e super', 'Promopack e cross: feijoada com farofa e couve', ''),
 ('Set', 'Cestas e Dia do Cliente', 2, 'Dia do Cliente, 15/09', 'Carne em conserva, salsicha, feijoada', 'Catálogo para montadoras de cestas; leitura do 1º semestre', 'Cestas e atacarejo', 'Condição por volume para cestas', ''),
 ('Out', 'Dia das Crianças: lanche pronto', 1, 'Dia das Crianças, 12/10', 'Salsicha, maionese de frango', 'Kit cachorro-quente; ajuste das peças pela leitura', 'Super e digital', 'Cupom de desconto no app: kit lanche', ''),
 ('Nov', 'Black Friday: abastecer a despensa', 3, 'Black Friday, 26/11', 'Itens de giro em caixa', 'Leve mais, pague menos e preço por caixa', 'Atacarejo e digital', 'Leve mais, pague menos', ''),
 ('Dez', 'Fim de ano: ceia e dias seguintes', 2, 'Natal, 25/12', 'Fiambre, salsicha aperitivo, feijoada', 'Petisco pronto na ceia e cestas de Natal', 'Todos os canais', 'Cashback no app da rede, onde houver', ''),
]
barras = ''.join(f'<button class="aba mes{" ap" if ap else ""}" style="--h:{h}"><i></i><span>{m}</span></button>' for m, _, h, *_, ap in M)
pns = ''
for m, tema, h, datas, prod, acao, canal, tipo, ap in M:
    linha_ap = f'<dt class="dt-ap">Alta Proteína</dt><dd class="dd-ap">{ap}</dd>' if ap else ''
    pns += f'''<div class="painel"><div class="cal-p"><div class="cal-t"><span class="mono">{m} · 2027</span><h3>{tema}</h3><p class="cal-d">{datas}</p></div>
<dl class="cal-dl"><dt>Produtos em foco</dt><dd>{prod}</dd><dt>Na loja</dt><dd>{acao}</dd><dt>Canal em destaque</dt><dd>{canal}</dd><dt class="dt-tipo">Tipo da ação</dt><dd class="dd-tipo">{tipo}</dd>{linha_ap}</dl></div></div>'''
html = f'''
  <!-- 13 · calendário 2027 com tipo da ação -->
  <section class="tela escuro calendario" data-parte="4" data-titulo="Calendário 2027" data-capitulo="4 · Como">
    <div class="marcas"><div class="par"><img class="bd" src="assets/img/logo-bordon.png" alt="Logo Bordon"><span class="x">×</span><img class="lab" src="assets/logos/logo-lime.png" alt="Logo 75 LAB"></div></div>
    <div class="miolo" data-abas>
      <div class="cal-topo"><h2 class="anima">Doze meses, <em>três picos de força.</em></h2><span class="clique anima d1"><svg><use href="#i-mao"/></svg>Clique em cada mês</span></div>
      <div class="cal-leg anima d1"><span><i style="--h:1"></i>manutenção</span><span><i style="--h:2"></i>ativação</span><span><i style="--h:3"></i>pico: ponto extra, degustação e encarte</span><span><b class="ponto-ap"></b>Alta Proteína</span></div>
      <div class="abas-bts cal-bar anima d1">{barras}</div>
      <div class="anima d2">{pns}</div>
      <p class="teoria anima d5"><svg class="ico"><use href="#i-livro"/></svg><span><b>Teoria</b> Romaniuk, 2023: cada data forte é um momento de compra. A mecânica muda com a barreira: degustação para o sabor, cross para a ocasião, cupom só quando o preço trava.</span></p>
    </div>
    <p class="fonte">Datas de 2027: Carnaval, Páscoa, Dia das Mães, Dia dos Pais e Black Friday calculados pelas regras de cada data. Brindes disponíveis informados pela Friboi: 3.000 conchas inox e 3.000 bowls com tampa; ficam nas datas de inverno, onde fazem sentido para feijoada e caldos, e não no lançamento.</p>
    <aside class="roteiro" hidden>O calendário de 2027 agora diz, mês a mês, o tipo de ação. A regra é simples: a mecânica segue a barreira. Degustação quando a dúvida é sabor, cross e pack virtual quando queremos vender uma ocasião, cupom e cashback só quando o preço trava e a rede consegue medir. Os brindes que a Friboi já tem entram onde fazem sentido: a concha inox no compre e ganhe de junho, no inverno e São João, e o bowl com tampa como shrink de brinde em julho, com feijoada e caldos. O lançamento Alta Proteína aparece marcado em fevereiro, março, abril e maio: pré-lançamento, estreia, teste de cupom e leitura do piloto.</aside>
  </section>
'''
(R / 'src/s13-calendario.html').write_text(html)
print('calendário ok')
