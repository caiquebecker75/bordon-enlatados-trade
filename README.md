# Bordon × 75 LAB · Estratégia de trade marketing para os enlatados 2027

Apresentação em HTML da estratégia completa de trade marketing para os enlatados Bordon (JBS/Friboi): plataforma **Ponto Pronto Bordon**.

- Apresentação: https://projetos.75lab.com.br/bordon-enlatados-trade/
- PDF: `bordon-75lab-trade-2027.pdf` (capa com link e QR, uma página por botão)

## Estrutura (v4, 17/11/2026: 15 telas, começo, meio e fim)
Fio no topo: Objetivo → Por quê → A ideia → Como → Execução.
1 Capa · 2 Quem é a 75 LAB · 3 O objetivo · 4 Por que agora · 5 Insight do consumidor · 6 O problema na loja ·
7 A plataforma Ponto Pronto · 8 Mapa da estratégia · 9 Canais · 10 Gôndola · 11 Peças · 12 Ativação ·
13 Calendário 2027 · 14 Execução (cronograma, quem faz, como medimos) · 15 Próximo passo.
A teoria aparece como etiqueta "Teoria" dentro de cada tela, não em tela própria. As telas da v3 (34) estão em `fonte/v3/`.

## Como editar
- Telas em `src/sNN-*.html`, estilos em `src/base.css`, `src/telas.css` e `src/celular.css`, navegação em `src/deck.js`.
- Geradas por script: `fonte/capitulos.py` (capas), `fonte/planograma.py` (gôndola), `fonte/calendario.py` (calendário), `fonte/execucao_v4.py` (tela de execução em abas). `fonte/enxugar.py` guarda a revisão enxuta de 16/11.
- Montar: `python3 fonte/build.py` (gera `index.html`, `assets/deck.*`, `versao.txt` e confere travessão).
- Prévia: `fonte/sincronizar.sh` e servidor local na porta 4783.
- Conferências: `node fonte/sobreposicao.mjs <base> <pasta>` (texto sobre texto ao vivo, aba por aba); `node fonte/miniaturas.mjs <base> <pasta>` (texto sobreposto ou fora da tela), `node fonte/celular.mjs <base> <saida.jpg>` (iPhone), `node fonte/fora.mjs`.
- PDF: `node fonte/gerar-pdf.mjs http://localhost:4783/ bordon-75lab-trade-2027.pdf`.
- Teclas: setas navegam, M abre o sumário, N mostra o roteiro de fala.

## Fontes de material
KV "Mais que bom", logomarca e Manual de Identidade Visual de embalagem enviados pela Friboi (latas recortadas do manual e do KV).
Dados de mercado e teorias com a fonte no pé de cada tela.

## Versões publicadas
- `/v2/`: versão apresentada à Friboi em 25/11/2026 (27 telas, KV evoluído e peças em 3D). Congelada.
- `/v3/` (02/12/2026): v2 + pedidos do e-mail da Friboi de 26 e 27/11: capítulo extra "Bordon Alta Proteína" (7 telas: abertura com o KV oficial, estratégia, linha e cronograma, duas rotas, peças de lançamento, degustação e sell-out, medir e decidir), tela de defesa do QR do promotor e calendário com "Tipo da ação" e a linha Alta Proteína. 35 telas, PDF de 69 páginas.
  - Fonte do capítulo: planejamento "Bordon Alta Proteína | Complemento ao plano de trade 2027" (Google Docs) e a apresentação do marketing (App Alta Proteina_Dez_Trade.pdf, guardada no HD em Downloads/bordon-alta-proteina).
  - Artes das peças em `v3/assets/ap/arte-*.jpg`, montadas por `v3/fonte/artes_ap.py` com recortes do KV; troque pelos arquivos da criação com o mesmo nome quando chegarem.
  - Montar: `cd v3 && python3 fonte/calendario.py && python3 fonte/build.py`.
- `/v3/` (03/12/2026, revisão para a diretoria): dois enxovais na mesma apresentação, **primeiro o lançamento Alta Proteína**, depois o Ponto Pronto com menos destaque. 30 telas.
  - Capa nova com o KV da academia em camadas (`assets/ap3d/capa1-bg.webp` e `capa1-logo.webp`, do CAPA1.psd); segunda capa simples do Ponto Pronto em `src/s02z-pp-capa.html` (`data-tela="pp-capa"`).
  - Peças em 3D com um padrão só (`src/s02e` a `s02i`): giro 360 arrastável, ilha 360, montagem com linha do tempo e etapas, fotos e QR do AR. Enxoval em escala (`s02d`), montagem das três peças (`s02k`) e AR das seis peças (`s02l`). Kit de gôndola em abas (`s02j`).
  - Quadros e telas gerados por `v3/fonte/ap3d.py` a partir dos renders do MODO (fundo de estúdio cinza, webp 900 × 720). `--html` só refaz o HTML.
  - ARs: https://projetos.75lab.com.br/ar/bordon-alta-proteina/ (repositório caiquebecker75/ar).
  - Contato da tela final com o telefone fixo e os endereços oficiais da 75 LAB.
  - PDF sem Node: `python3 fonte/gerar_pdf.py <endereço local da v3> v3/bordon-75lab-trade-2027.pdf` (Chrome sem janela pelo DevTools e PyMuPDF; uma página por aba).
