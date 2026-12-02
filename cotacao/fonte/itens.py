#!/usr/bin/env python3
# Fonte única do pedido de cotação do enxoval Bordon 2027 (Ponto Pronto + Alta Proteína).
# Tudo o que aparece no deck (fichas) e na planilha de resposta sai daqui. Rodar fonte/cotacao.py depois de editar.
# Medidas e capacidades do conceito aprovado pela Friboi (v2/v3 do deck de estratégia); componentes são a proposta de
# engenharia da 75 LAB para cotação: o fornecedor pode propor alternativa, com preço lado a lado e sem perder a função.

PESO_LATA = 0.5   # kg, lata Ponto Pronto 430 g líquido cheia (referência; latas reais enviadas para teste)
PESO_LATA_AP = 0.45  # kg, lata Alta Proteína (referência até o pack final)

ITENS = [
 {
  'cod': 'PP-01', 'nome': 'Ilha capa pallet', 'linha': 'Ponto Pronto', 'familia': 'Pesada', 'img': 'pecas/ilha-p.webp',
  'externa': '120 x 100 cm de base (palete PBR) · 170 cm de altura com o logo',
  'componentes': [
   ('Saia 4 faces', 'Polionda 4 mm', '2 x 120 x 70 cm + 2 x 100 x 70 cm, contínua com vincos', '1 jogo', 'Impressão digital UV 4x0, recorte em faca'),
   ('Degraus em escada (3 níveis)', 'Polionda 5 mm dobrada, reforço interno em colmeia', 'Níveis de 120 x 30 cm, 15 cm de altura cada', '3', 'Frente impressa 4x0'),
   ('Painel do logo', 'PS 3 mm recortado em faca', '60 x 40 cm', '1', 'Impressão 4x0 UV'),
   ('Mastro', 'Tubo de papelão 50 mm ou PVC', '70 cm', '1', 'Revestido em vinil vermelho'),
   ('Adesivo de piso', 'Vinil monomérico + laminação antiderrapante', '160 x 140 cm', '1', 'Impressão 4x0, recorte reto'),
  ],
  'carga': f'98 latas nos degraus: cerca de {98 * PESO_LATA:.0f} kg, projetar para {98 * PESO_LATA * 1.2:.0f} kg (+20%). Flecha máxima L/300.',
  'montagem': 'Sobre o palete da loja, sem ferramenta, por encaixes. Uma pessoa em até 15 minutos.',
  'embalagem': 'Desmontada, em caixa plana; informar medida e peso da caixa.',
  'faixas': [1, 10, 25, 50, 100], 'unid': 'un.',
  'pergunta': 'Rendimento por chapa de polionda, alternativa em papelão onda dupla BC com preço lado a lado, prazo do protótipo.',
 },
 {
  'cod': 'PP-02', 'nome': 'Display lata gigante', 'linha': 'Ponto Pronto', 'familia': 'Pesada', 'img': 'pecas/lata-p.webp',
  'externa': 'Ø 70 cm · 189 cm de altura com o logo',
  'componentes': [
   ('Corpo cilíndrico com nichos', 'Polionda 4 mm calandrada', 'Ø 70 x 120 cm, 2 aberturas laterais de 30 x 40 cm', '1', 'Rótulo da lata em impressão UV 4x0'),
   ('Prateleiras internas', 'Polionda 5 mm dobrada', 'Ø 66 cm', '2', 'Sem impressão'),
   ('Coluna central de reforço', 'Tubo de papelão 100 mm', '120 cm', '1', 'Sem impressão'),
   ('Base e tampo (topo de vitrine)', 'PS 3 mm', 'Discos de Ø 72 cm', '2', 'Tampo com borda de retenção de 3 cm'),
   ('Pirulito do logo com haste', 'PS 3 mm + tubo 25 mm', 'Logo 50 x 30 cm, haste 50 cm', '1', 'Impressão 4x0 UV'),
  ],
  'carga': f'64 latas nos nichos + 82 no topo: cerca de {146 * PESO_LATA:.0f} kg; projetar para {146 * PESO_LATA * 1.2:.0f} kg. Conferir tombamento com o topo cheio e os nichos vazios.',
  'montagem': 'Sem ferramenta. Corpo fechado por aba com fita dupla face estrutural ou encaixe.',
  'embalagem': 'Corpo planificado; informar medida e peso da caixa.',
  'faixas': [1, 10, 25, 50, 100], 'unid': 'un.',
  'pergunta': 'Solução de reforço para a carga do topo, raio mínimo de calandra da polionda, prazo do protótipo.',
 },
 {
  'cod': 'AP-01', 'nome': 'Display de linha Alta Proteína', 'linha': 'Alta Proteína', 'familia': 'Pesada', 'img': 'ap/arte-display.jpg',
  'externa': '60 x 40 x 160 cm (L x P x A), com cabeçalho',
  'componentes': [
   ('Torre (corpo)', 'Polionda 5 mm ou papelão onda dupla BC', '60 x 40 x 115 cm, montado por vincos', '1', 'Impressão digital 4x0 nas 3 faces visíveis'),
   ('Prateleiras-bandeja com retorno', 'Polionda 5 mm dobrada', '58 x 38 cm, retorno frontal de 6 cm', '4', 'Retorno impresso com a faixa de preço'),
   ('Cabeçalho', 'PS 3 mm recortado em faca', '60 x 45 cm', '1', 'Impressão 4x0 UV'),
   ('Base', 'Polionda 5 mm', '60 x 40 x 8 cm', '1', 'Impressão 4x0'),
  ],
  'carga': f'Mínimo 36 latas (12 por SKU, 9 por prateleira): cerca de {36 * PESO_LATA_AP:.0f} kg no total, {9 * PESO_LATA_AP:.1f} kg por prateleira. Flecha máxima L/300.',
  'montagem': 'Sem ferramenta, por encaixes. Uma pessoa em até 10 minutos.',
  'embalagem': 'Desmontado, em caixa plana de no máximo 120 x 65 cm.',
  'faixas': [1, 25, 50, 100, 250], 'unid': 'un.',
  'pergunta': 'Melhor substrato para a carga em 60 dias de loja, aproveitamento de chapa, prazo do protótipo.',
 },
 {
  'cod': 'AP-02', 'nome': 'Capa de palete Alta Proteína', 'linha': 'Alta Proteína', 'familia': 'Pesada', 'img': 'ap/arte-capa-palete.jpg',
  'externa': 'Saia para palete PBR 120 x 100 cm · 100 cm de altura · cabeçalho opcional',
  'componentes': [
   ('Saia 4 faces', 'Polionda 4 mm', '2 x 120 x 100 cm + 2 x 100 x 100 cm, contínua com vincos', '1 jogo', 'Impressão digital UV 4x0'),
   ('Cabeçalho (opcional)', 'PS 3 mm recortado em faca + haste', '100 x 40 cm, haste 60 cm', '1', 'Impressão 4x0 UV'),
   ('Fixação', 'Velcro adesivo ou abraçadeira', 'Em 8 pontos', '1 kit', 'Sem impressão'),
  ],
  'carga': 'Não recebe produto: veste a pilha de caixas. Não pode cobrir o preço nem a retirada.',
  'montagem': 'Abraça o palete já filmado. Uma pessoa em até 5 minutos.',
  'embalagem': 'Dobrada, em caixa plana.',
  'faixas': [1, 10, 25, 50, 100], 'unid': 'un.',
  'pergunta': 'Preço com e sem cabeçalho; alternativa em lona impressa para comparar.',
 },
 {
  'cod': 'BAL', 'nome': 'Replotagem do balcão de degustação', 'linha': 'Ponto Pronto e Alta Proteína', 'familia': 'Pesada', 'img': 'pecas/balcao-p.webp',
  'externa': 'Balcão existente da Friboi (40 unidades): 70 x 53 cm, tampo a 95 cm, 220 cm de altura',
  'componentes': [
   ('Adesivo da frente curva', 'Vinil monomérico + laminação fosca lavável', '70 x 95 cm (confirmar na vistoria)', '1', 'Impressão 4x0; 2 artes: Ponto Pronto e Alta Proteína'),
   ('Testeira nova', 'PS 3 mm recortado em faca', '60 x 30 cm', '1', 'Impressão 4x0 UV'),
   ('Remoção da arte antiga e limpeza', 'Mão de obra', 'Por balcão', '1', ''),
   ('Aplicação', 'Mão de obra', 'Por balcão, em São Paulo', '1', ''),
  ],
  'carga': 'Sem alteração de estrutura. Vistoria de 1 balcão antes do lote: estado, medidas, superfície e higiene.',
  'montagem': 'Aplicação na oficina do fornecedor ou no local onde os balcões estão guardados (informar as duas).',
  'embalagem': 'Balcão protegido com filme e cantoneiras para o envio às lojas.',
  'faixas': [1, 10, 20, 40], 'unid': 'balcão',
  'pergunta': 'Preço por balcão com e sem retirada no local; opcional: preço de um balcão novo completo para comparação.',
 },
 {
  'cod': 'PP-04', 'nome': 'Display de balcão gravitacional', 'linha': 'Ponto Pronto', 'familia': 'Média', 'img': 'pecas/display-p.webp',
  'externa': '26 x 46 x 39 cm (L x P x A)',
  'componentes': [
   ('Estrutura aramada', 'Arame SAE 1010 Ø 4 mm e Ø 5 mm, pintura epóxi-pó amarela', '2 canaletas inclinadas para 10 latas cada', '1', 'Cor amarela Bordon (referência enviada)'),
   ('PS frontal removível', 'PS 3 mm', '26 x 30 cm, encaixe em trilho superior', '1', 'Impressão 4x0 UV, arte Ponto Pronto'),
   ('Ponteiras e pés', 'PVC ou borracha', 'Nos 4 apoios', '4', ''),
  ],
  'carga': f'20 latas: cerca de {20 * PESO_LATA:.0f} kg. As latas descem por gravidade sem travar (inclinação a validar com lata real).',
  'montagem': 'Chega montado. O PS frontal troca sem ferramenta.',
  'embalagem': 'Caixa individual; informar quantos por caixa master.',
  'faixas': [50, 100, 250, 500], 'unid': 'un.',
  'pergunta': 'Ângulo das canaletas testado com lata real, prazo de ferramental do aramado.',
 },
 {
  'cod': 'AP-04', 'nome': 'PS frontal Alta Proteína para o display de balcão', 'linha': 'Alta Proteína', 'familia': 'Média', 'img': 'ap/arte-display-balcao.jpg',
  'externa': '26 x 30 cm, mesma faca do PS do PP-04',
  'componentes': [
   ('PS frontal de troca', 'PS 3 mm', '26 x 30 cm', '1', 'Impressão 4x0 UV, arte Alta Proteína'),
  ],
  'carga': 'Não recebe carga.',
  'montagem': 'Encaixa no lugar do PS do Ponto Pronto, sem ferramenta.',
  'embalagem': 'Pacote com 10 unidades.',
  'faixas': [50, 100, 250, 500], 'unid': 'un.',
  'pergunta': 'Preço quando produzido junto com o PP-04 e separado.',
 },
 {
  'cod': 'PP-05', 'nome': 'Clip strip de cross', 'linha': 'Ponto Pronto', 'familia': 'Média', 'img': 'pecas/clip-p.webp',
  'externa': '27 x 120 cm',
  'componentes': [
   ('Tira', 'PS 2 mm', '27 x 120 cm, recorte em faca', '1', 'Impressão 4x0 UV'),
   ('Bolsos', 'PET cristal 0,5 mm (alternativa ao acrílico)', 'Para sachê de 200 g', '4', 'Colados à tira'),
   ('Ilhós e gancho', 'Ilhós metálico + gancho plástico', 'Ø 10 mm', '1', ''),
  ],
  'carga': '4 sachês de 200 g: cerca de 1 kg.',
  'montagem': 'Pendura na gôndola de massas pelo gancho.',
  'embalagem': 'Pacote com 10 unidades.',
  'faixas': [100, 250, 500, 1000], 'unid': 'un.',
  'pergunta': 'Bolso em PET cristal e em acrílico, preço lado a lado.',
 },
 {
  'cod': 'PP-07', 'nome': 'Testeira de gôndola', 'linha': 'Ponto Pronto', 'familia': 'Média', 'img': 'pecas/modulo-p.webp',
  'externa': '124 x 47 cm',
  'componentes': [
   ('Testeira', 'PS 3 mm recortado em faca (contorno do logo)', '124 x 47 cm', '1', 'Impressão 4x0 UV'),
   ('Fixação', 'Suporte de testeira para gôndola padrão ou fita dupla face estrutural', 'Por testeira', '1 kit', ''),
   ('Adesivo de piso', 'Vinil + laminação antiderrapante', 'Ø 60 cm', '1', 'Impressão 4x0'),
  ],
  'carga': 'Não recebe carga.',
  'montagem': 'Encaixa no topo da gôndola.',
  'embalagem': 'Caixa plana com 5 unidades.',
  'faixas': [25, 50, 100, 250], 'unid': 'un.',
  'pergunta': 'Suporte compatível com gôndolas de 1 m e 1,25 m.',
 },
 {
  'cod': 'PP-06', 'nome': 'Faixas de gôndola por ocasião', 'linha': 'Ponto Pronto', 'familia': 'Leve', 'img': 'pecas/faixas-p.webp',
  'externa': '40 x 4 cm',
  'componentes': [
   ('Faixa', 'PS 1 mm (ou PVC 0,5 mm)', '40 x 4 cm, encaixe na canaleta de preço', '1', 'Impressão 4x0; 5 artes (uma por ocasião)'),
  ],
  'carga': 'Não recebe carga.',
  'montagem': 'Encaixa na canaleta de preço padrão, sem cola.',
  'embalagem': 'Jogos de 15 faixas (3 de cada ocasião) por envelope.',
  'faixas': [500, 1000, 2500, 5000], 'unid': 'un.',
  'pergunta': 'Espessura que entra na canaleta sem cair; preço em PS e em PVC.',
 },
 {
  'cod': 'PP-08', 'nome': 'Stopper', 'linha': 'Ponto Pronto e Alta Proteína', 'familia': 'Leve', 'img': 'pecas/stopper-p.webp',
  'externa': '18 x 30 cm',
  'componentes': [
   ('Stopper', 'PS 2 mm', '18 x 30 cm, recorte em faca', '1', 'Impressão 4x4 (frente e verso); 2 artes'),
   ('Braço de fixação', 'PVC flexível com adesivo', '10 cm', '1', ''),
  ],
  'carga': 'Não recebe carga.',
  'montagem': 'Cola na prateleira e fica perpendicular ao corredor.',
  'embalagem': 'Pacote com 25 unidades.',
  'faixas': [500, 1000, 2500, 5000], 'unid': 'un.',
  'pergunta': 'Preço por arte com as duas artes rodando juntas.',
 },
 {
  'cod': 'PP-09', 'nome': 'Wobbler', 'linha': 'Ponto Pronto e Alta Proteína', 'familia': 'Leve', 'img': 'pecas/wobbler-p.webp',
  'externa': 'Ø 16 cm',
  'componentes': [
   ('Disco', 'PS 1 mm', 'Ø 16 cm, recorte circular', '1', 'Impressão 4x0; 2 artes (selo Ponto Pronto e selo Com proteína de verdade)'),
   ('Haste balançante', 'PET 0,5 mm com adesivo', '8 cm', '1', ''),
  ],
  'carga': 'Não recebe carga.',
  'montagem': 'Cola na frente da prateleira sem cobrir a etiqueta de preço.',
  'embalagem': 'Pacote com 25 unidades.',
  'faixas': [500, 1000, 2500, 5000], 'unid': 'un.',
  'pergunta': 'Preço por arte com as duas artes rodando juntas.',
 },
 {
  'cod': 'PP-10', 'nome': 'Precificador', 'linha': 'Ponto Pronto', 'familia': 'Leve', 'img': 'pecas/precificador-p.webp',
  'externa': '33 x 16 cm',
  'componentes': [
   ('Moldura', 'PS 1 mm', '33 x 16 cm, janela vazada para a etiqueta e aba de encaixe', '1', 'Impressão 4x0'),
  ],
  'carga': 'Não recebe carga.',
  'montagem': 'A aba encaixa na canaleta e a janela emoldura a etiqueta da loja.',
  'embalagem': 'Pacote com 25 unidades.',
  'faixas': [500, 1000, 2500, 5000], 'unid': 'un.',
  'pergunta': 'Janela compatível com etiquetas de 10 x 4 cm e 7 x 3 cm.',
 },
 {
  'cod': 'QR', 'nome': 'Etiqueta QR por peça', 'linha': 'Todas', 'familia': 'Serviço', 'img': 'img/qr-deck.svg',
  'externa': '5 x 5 cm',
  'componentes': [
   ('Etiqueta', 'Vinil branco + laminação fosca', '5 x 5 cm', '1', 'Dados variáveis: QR único por peça, a partir do CSV enviado pela 75 LAB'),
   ('Aplicação na fábrica', 'Mão de obra', 'No local indicado em cada peça pesada e média', '1', ''),
  ],
  'carga': '',
  'montagem': 'Aplicada pela fábrica antes da embalagem; o código da peça vai também na caixa.',
  'embalagem': '',
  'faixas': [500, 1000, 2500, 5000], 'unid': 'etiqueta',
  'pergunta': 'Preço da impressão de dados variáveis e da aplicação, separados.',
 },
]

# Kits de referência por tipo de loja, para o fornecedor entender a montagem de kits e o frete.
KITS = [
 ('K1', 'Ponto Pronto · atacarejo e hiper (onda 1)', [('PP-01', 1), ('PP-07', 1), ('PP-06', 15), ('PP-09', 6), ('PP-08', 4), ('PP-10', 10), ('QR', 2)]),
 ('K2', 'Ponto Pronto · supermercado (onda 2)', [('PP-02', 1), ('PP-05', 1), ('PP-07', 1), ('PP-06', 15), ('PP-09', 4), ('PP-08', 2), ('PP-10', 10), ('QR', 3)]),
 ('K3', 'Ponto Pronto · vizinhança', [('PP-04', 1), ('PP-06', 5), ('PP-09', 2), ('PP-08', 1), ('PP-10', 5), ('QR', 1)]),
 ('K4', 'Alta Proteína · loja A (Sudeste)', [('AP-01', 1), ('AP-02', 1), ('PP-09', 4), ('PP-08', 2), ('QR', 2)]),
 ('K5', 'Alta Proteína · loja B (Sudeste)', [('AP-01', 1), ('PP-09', 2), ('PP-08', 1), ('QR', 1)]),
 ('K6', 'Alta Proteína · distribuidor (AL, CE, PI, AM)', [('PP-04', 1), ('AP-04', 1), ('PP-09', 2), ('PP-08', 1), ('QR', 1)]),
]

PRACAS = ['São Paulo, SP (capital)', 'Rio de Janeiro, RJ', 'Belo Horizonte, MG', 'Vitória, ES', 'Maceió, AL', 'Fortaleza, CE', 'Teresina, PI', 'Manaus, AM']
