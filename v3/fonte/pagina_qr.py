#!/usr/bin/env python3
# Página de produto do enxoval Bordon no sistema de QR da 75 LAB (repo produtos-75lab, Firebase instalacoes-75lab).
# É a página que abre quando o promotor escaneia o QR colado na peça: escolhe as peças, vê a montagem,
# confere o checklist e registra a execução (loja, GPS, fachada, foto da peça, latas em falta e preço visível).
# Medidas e cargas vêm da mesma fonte do pedido de cotação (cotacao/fonte/itens.py).
#   python3 v3/fonte/pagina_qr.py
import json, pathlib, re, sys
from PIL import Image

BORDON = pathlib.Path(__file__).resolve().parents[2]
SITE = pathlib.Path.home() / 'produtos-75lab'
SLUG = 'bordon-enxoval-2027'
PAG = SITE / SLUG
IMG = PAG / 'img'
A = BORDON / 'v3' / 'assets'
sys.path.insert(0, str(BORDON / 'cotacao' / 'fonte'))
from itens import ITENS  # noqa: E402

IT = {i['cod']: i for i in ITENS}
IMG.mkdir(parents=True, exist_ok=True)


def webp(src, dst, lado=900, q=82):
    im = Image.open(src)
    im = im.convert('RGBA') if im.mode in ('RGBA', 'LA', 'P') else im.convert('RGB')
    im.thumbnail((lado, lado), Image.LANCZOS)
    im.save(IMG / dst, 'WEBP', quality=q, method=6)
    return f'img/{dst}'


# ---------------------------------------------------------------- imagens
webp(A / 'img/logo-bordon.png', 'logo-cliente.webp', 600)
capa = webp(A / 'ap/kv.jpg', 'kv-alta-proteina.webp', 1400, 80)
webp(A / 'img/kv-bordon.jpg', 'kv-bordon.webp', 1400, 80)
REND = {k: k for k in ['ilha', 'lata', 'display', 'balcao', 'clip', 'faixas', 'modulo', 'stopper', 'wobbler', 'precificador']}
for k in REND:
    webp(A / f'pecas/{k}.png', f'{k}.webp', 1000)
    webp(A / f'pecas/{k}.png', f'mini-{k}.webp', 220)
    for v in ['v0', 'v1', 'v2', 'v3']:
        f = A / f'pecas/{k}-{v}.webp'
        if f.exists():
            webp(f, f'{k}-{v}.webp', 1000)
for n in ['arte-display', 'arte-capa-palete', 'arte-balcao', 'arte-display-balcao', 'arte-wobbler', 'arte-stopper']:
    ext = '.png' if n == 'arte-wobbler' else '.jpg'
    webp(A / f'ap/{n}{ext}', f'{n}.webp', 1000)
    webp(A / f'ap/{n}{ext}', f'mini-{n}.webp', 220)

# latas para o checklist de execução (o promotor toca nas que faltam)
LATAS = [
    ('feijoada', 'Feijoada', 'tradicional', 'latas/feijoada.jpg'),
    ('carne-panela', 'Carne de panela', 'tradicional', 'latas/carne-panela.jpg'),
    ('bolonhesa', 'Bolonhesa', 'tradicional', 'latas/bolonhesa.jpg'),
    ('almondegas', 'Almôndegas ao molho', 'tradicional', 'latas/almondegas.png'),
    ('carne-desfiada', 'Carne desfiada ao molho', 'tradicional', 'latas/carne-desfiada.jpg'),
    ('costela', 'Costela com mandioca', 'tradicional', 'latas/costela-mandioca.jpg'),
    ('salsicha-molho', 'Salsicha ao molho', 'tradicional', 'latas/salsicha-molho.png'),
    ('maionese', 'Maionese de frango', 'tradicional', 'latas/maionese-frango.jpg'),
    ('salsicha-aperitivo', 'Salsicha aperitivo', 'tradicional', 'latas/salsicha-aperitivo.png'),
    ('ap-frango', 'Frango ao molho', 'ap', 'ap/lata-frango.webp'),
    ('ap-carne', 'Carne bovina ao molho caseiro', 'ap', 'ap/lata-carne.webp'),
    ('ap-almondegas', 'Almôndegas ao molho com ervas', 'ap', 'ap/lata-almondegas.webp'),
]
skus = []
for i, n, l, f in LATAS:
    skus.append({'id': i, 'nome': n, 'grupo': l, 'img': webp(A / f, f'lata-{i}.webp', 160, 80)})


def galeria(chave, legendas):
    g = [{'src': f'img/{chave}.webp', 'legenda': legendas[0]}]
    for k, v in enumerate(['v0', 'v1', 'v2', 'v3']):
        if (IMG / f'{chave}-{v}.webp').exists():
            g.append({'src': f'img/{chave}-{v}.webp', 'legenda': legendas[min(k + 1, len(legendas) - 1)]})
    return g


def peca(cod, pid, img, mini, tipo, objetivo, passos, principais, checklist, linha=None, gal=None):
    it = IT[cod]
    comp = [{'titulo': c[0], 'texto': f'**{c[1]}** · {c[2]} · {c[3]} un. · {c[4]}'} for c in it['componentes']]
    grupos = [{'titulo': 'Medida externa', 'texto': it['externa']}] + comp
    if it.get('carga'):
        grupos.append({'titulo': 'Carga', 'texto': it['carga']})
    # 02/12/2026: "Ponto Pronto" é o nome da plataforma no deck, não aparece para o promotor.
    # Só as peças do lançamento dizem a linha; "latas" escolhe quais latas entram no checklist de falta.
    grupo = 'todas' if ' e ' in it['linha'] else ('ap' if 'Alta Prote' in it['linha'] else 'tradicional')
    linha = linha or ('Alta Proteína' if grupo == 'ap' else None)
    if linha and linha in it['nome']:
        linha = None  # o nome já diz a linha
    medida = re.split(r' · |, ', it['externa'])[0]
    return {
        'id': pid, 'nome': it['nome'], 'nomeCurto': it['nome'], 'linha': linha, 'latas': grupo,
        'resumo': f"Alta Proteína · {medida}" if grupo == 'ap' else medida, 'miniatura': mini, 'tipo': tipo, 'imagem': img,
        'objetivo': {'texto': objetivo},
        'galeria': gal or [{'src': img, 'legenda': it['nome']}],
        'ferramentas': it['montagem'],
        'montagem': [{'titulo': a, 'texto': b} for a, b in passos],
        'medidas': {'principais': [{'rotulo': r, 'valor': v, 'unidade': u} for r, v, u in principais], 'grupos': grupos},
        'checklist': checklist,
    }


CK_LOJA = {'grupo': 'Na loja', 'itens': ['Peça no ponto combinado com o gerente', 'Preço visível para o shopper', 'Foto da peça montada e abastecida no registro']}
KIT = [
    peca('PP-01', 'ilha', 'img/ilha.webp', 'img/mini-ilha.webp', 'Ilha em degraus que veste o palete da loja, com o logo Bordon no alto',
         'Transformar o palete do atacarejo e do hiper em **ponto extra do jantar pronto**: as latas em degraus, a receita à vista e o logo visível do corredor.',
         [('Confira o kit', 'Separe a **saia de 4 faces**, os **3 degraus**, o **painel do logo**, o **mastro** e o **adesivo de piso**.'),
          ('Vista o palete', 'Encaixe a **saia** em volta do palete PBR, com a arte para fora e os vincos nas quinas.'),
          ('Monte os degraus', 'Encaixe os **3 degraus** em escada, do maior para o menor, com a frente impressa para o corredor.'),
          ('Logo e piso', 'Prenda o **mastro** com o painel do logo no centro e cole o **adesivo de piso** na frente da ilha.'),
          ('Abasteça', 'Uma receita por coluna, **rótulo de frente**, feijoada e carne de panela na altura dos olhos.')],
         [('Base', '120 × 100', 'cm'), ('Altura', '170', 'cm'), ('Latas', '98', '')],
         [{'grupo': 'Montagem', 'itens': ['Saia firme nas 4 faces, sem dobra na arte', '3 degraus nivelados e firmes', 'Logo reto e visível do corredor']},
          {'grupo': 'Abastecimento', 'itens': ['Rótulos de frente', 'Uma receita por coluna', 'Nenhum degrau vazio']}, CK_LOJA],
         gal=galeria('ilha', ['Ilha capa pallet', 'Vista 3/4', 'Vista lateral', 'Detalhe'])),
    peca('PP-02', 'lata', 'img/lata.webp', 'img/mini-lata.webp', 'Display cilíndrico em forma de lata gigante, com nichos e topo de vitrine',
         'Uma **lata gigante** que se vê de longe: o shopper entende a categoria antes de ler, e os nichos mostram as receitas.',
         [('Confira o kit', 'Separe **corpo**, **2 prateleiras**, **coluna central**, **base**, **tampo** e o **pirulito do logo**.'),
          ('Feche o corpo', 'Monte o cilindro pela **aba**, com a abertura dos nichos para o corredor.'),
          ('Coluna e prateleiras', 'Encaixe a **coluna central** e apoie as **2 prateleiras** nos encaixes internos.'),
          ('Base, tampo e logo', 'Feche com **base** e **tampo** e encaixe o **pirulito** no centro do topo.'),
          ('Abasteça', 'Primeiro os **nichos**, depois o topo. Nunca o topo cheio com os nichos vazios.')],
         [('Diâmetro', '70', 'cm'), ('Altura', '189', 'cm'), ('Latas', '146', '')],
         [{'grupo': 'Montagem', 'itens': ['Cilindro fechado, sem folga na aba', 'Prateleiras firmes', 'Logo reto no topo']},
          {'grupo': 'Abastecimento', 'itens': ['Nichos cheios antes do topo', 'Rótulos de frente', 'Display sem balançar']}, CK_LOJA],
         gal=galeria('lata', ['Display lata gigante', 'Vista 3/4', 'Vista lateral', 'Detalhe'])),
    peca('AP-01', 'ap-display', 'img/arte-display.webp', 'img/mini-arte-display.webp', 'Torre de 4 prateleiras com cabeçalho do lançamento Alta Proteína',
         'O ponto da **família Alta Proteína**: os três sabores juntos, o KV no topo e o preço na altura da mão.',
         [('Confira o kit', 'Separe **torre**, **4 prateleiras-bandeja**, **cabeçalho** e **base**.'),
          ('Arme a torre', 'Dobre a torre pelos **vincos** e encaixe na **base**.'),
          ('Prateleiras', 'Encaixe as **4 bandejas** com o retorno impresso para a frente.'),
          ('Cabeçalho e abasteça', 'Encaixe o **cabeçalho** e abasteça com os **3 sabores**, 12 latas de cada.')],
         [('Medida', '60 × 40 × 160', 'cm'), ('Latas', '36', '')],
         [{'grupo': 'Montagem', 'itens': ['Torre reta, sem barriga nas prateleiras', 'Cabeçalho firme']},
          {'grupo': 'Abastecimento', 'itens': ['Os 3 sabores presentes', 'Pelo menos 9 latas por prateleira']}, CK_LOJA]),
    peca('AP-02', 'ap-capa', 'img/arte-capa-palete.webp', 'img/mini-arte-capa-palete.webp', 'Saia que veste o palete filmado do lançamento',
         'Vestir o palete de **Alta Proteína** com o KV de lançamento, sem esconder o preço nem a retirada.',
         [('Confira', 'Separe as **4 faces** e o **cabeçalho** (se a loja tiver altura).'),
          ('Abrace o palete', 'Passe a saia em volta do **palete já filmado** e feche pelo velcro.'),
          ('Libere a retirada', 'Confira se a **frente de retirada** e o **preço** ficaram livres.')],
         [('Palete', '120 × 100', 'cm'), ('Altura', '100', 'cm')],
         [{'grupo': 'Montagem', 'itens': ['Saia sem dobra, com o KV de frente', 'Preço e retirada livres']}, CK_LOJA]),
    peca('BAL', 'balcao', 'img/balcao.webp', 'img/mini-balcao.webp', 'Balcão de degustação da Friboi com a frente replotada',
         'A degustação **ao lado do ponto extra**: provar e levar no mesmo lugar.',
         [('Posicione', 'Coloque o balcão **ao lado do ponto extra**, nunca em outro corredor.'),
          ('Confira a frente', 'A frente replotada precisa estar **inteira e limpa**; avaria vai no registro.'),
          ('Prepare a prova', 'Porções pequenas, **lata à vista** no tampo e o display ao alcance da mão.')],
         [('Base', '70 × 53', 'cm'), ('Altura', '220', 'cm')],
         [{'grupo': 'Degustação', 'itens': ['Balcão ao lado do ponto extra', 'Lata à vista no tampo', 'Frente sem avaria']}, CK_LOJA],
         gal=galeria('balcao', ['Balcão de degustação', 'Vista frontal', 'Vista 3/4', 'Detalhe'])),
    peca('PP-04', 'display', 'img/display.webp', 'img/mini-display.webp', 'Display gravitacional de balcão para 20 latas, com PS frontal trocável',
         'O jantar pronto **perto do caixa e na loja de bairro**: as latas descem sozinhas e a frente troca por campanha.',
         [('Posicione', 'No **caixa** ou no balcão de atendimento, de frente para o shopper.'),
          ('Abasteça por cima', 'Coloque as latas **por cima**: elas descem por gravidade até a frente.'),
          ('Troca da frente', 'Para o lançamento, **levante o PS** antigo e encaixe o PS Alta Proteína.')],
         [('Medida', '26 × 46 × 39', 'cm'), ('Latas', '20', '')],
         [{'grupo': 'Abastecimento', 'itens': ['Latas descendo sem travar', 'Frente da campanha certa']}, CK_LOJA],
         gal=galeria('display', ['Display de balcão', 'Vista frontal', 'Vista 3/4', 'Vista lateral', 'Detalhe'])),
    peca('AP-04', 'ap-ps', 'img/arte-display-balcao.webp', 'img/mini-arte-display-balcao.webp', 'PS frontal do lançamento para o display de balcão',
         'Trocar a frente do display de balcão para o **lançamento Alta Proteína**, sem ferramenta.',
         [('Retire o PS antigo', 'Levante o PS da **linha tradicional** pelo encaixe superior.'),
          ('Encaixe o novo', 'Desça o PS **Alta Proteína** no mesmo encaixe, com o KV para a frente.')],
         [('PS', '26 × 30', 'cm')],
         [{'grupo': 'Troca', 'itens': ['PS encaixado e reto', 'Latas Alta Proteína no display']}, CK_LOJA], linha='Alta Proteína'),
    peca('PP-05', 'clip', 'img/clip.webp', 'img/mini-clip.webp', 'Clip strip de cross para o corredor de massas e da padaria',
         'Levar a lata para **onde o jantar é decidido**: ao lado da massa e do pão.',
         [('Escolha o lugar', 'Corredor de **massas** ou **padaria**, perto do item parceiro.'),
          ('Pendure', 'Prenda o **gancho** na gôndola e abasteça com os sachês ou latas indicados.')],
         [('Medida', '27 × 120', 'cm')],
         [{'grupo': 'Cross', 'itens': ['Clip ao lado do item parceiro', 'Sem cobrir preço de outra marca']}, CK_LOJA],
         gal=galeria('clip', ['Clip strip', 'Vista frontal', 'Detalhe'])),
    peca('PP-07', 'testeira', 'img/modulo.webp', 'img/mini-modulo.webp', 'Testeira de topo de gôndola com o logo Bordon',
         'Marcar a **gôndola amarela** do jantar pronto: quem passa no corredor acha a Bordon sem procurar.',
         [('Posicione', 'No **topo da gôndola** onde estão as latas Bordon.'),
          ('Encaixe', 'Encaixe a testeira no **perfil do topo**, centralizada no módulo.')],
         [('Medida', '124 × 47', 'cm')],
         [{'grupo': 'Gôndola', 'itens': ['Testeira centralizada no módulo Bordon', 'Sem inclinar nem cobrir outra marca']}, CK_LOJA],
         gal=galeria('modulo', ['Testeira e módulo', 'Vista frontal', 'Vista 3/4', 'Detalhe'])),
    peca('PP-06', 'faixas', 'img/faixas.webp', 'img/mini-faixas.webp', 'Faixas de gôndola por ocasião (Lanche, Jantar, Família)',
         'Organizar a gôndola por **ocasião de consumo**: o shopper acha o jantar que procura.',
         [('Escolha a faixa', 'Use a faixa da ocasião combinada para o mês (**Lanche**, **Jantar** ou **Família**).'),
          ('Encaixe', 'Encaixe na **canaleta de preço**, sem cola e sem cobrir a etiqueta.')],
         [('Medida', '40 × 4', 'cm')],
         [{'grupo': 'Gôndola', 'itens': ['Faixa da ocasião do mês', 'Etiqueta de preço visível']}, CK_LOJA],
         gal=galeria('faixas', ['Faixas por ocasião', 'Vista frontal', 'Detalhe'])),
    peca('PP-08', 'stopper', 'img/stopper.webp', 'img/mini-stopper.webp', 'Stopper perpendicular ao corredor',
         'Parar o shopper no corredor com a promessa: **é só esquentar e pronto**.',
         [('Posicione', 'Na prateleira das latas Bordon, **na altura dos olhos**.'),
          ('Cole', 'Cole a base e deixe o stopper **perpendicular ao corredor**.')],
         [('Medida', '18 × 30', 'cm')],
         [{'grupo': 'Gôndola', 'itens': ['Stopper perpendicular e firme', 'Sem bloquear a retirada']}, CK_LOJA],
         gal=galeria('stopper', ['Stopper', 'Vista frontal', 'Vista 3/4', 'Detalhe'])),
    peca('PP-09', 'wobbler', 'img/wobbler.webp', 'img/mini-wobbler.webp', 'Wobbler com o selo "é só esquentar"',
         'O **selo balançando** na prateleira chama o olho para a lata certa.',
         [('Posicione', 'Na frente da prateleira, **sobre a lata em destaque**.'),
          ('Cole', 'Cole a haste sem **cobrir a etiqueta de preço**.')],
         [('Diâmetro', '16', 'cm')],
         [{'grupo': 'Gôndola', 'itens': ['Wobbler sobre a lata certa', 'Etiqueta de preço livre']}, CK_LOJA],
         gal=galeria('wobbler', ['Wobbler', 'Vista frontal', 'Vista 3/4', 'Detalhe'])),
    peca('PP-10', 'precificador', 'img/precificador.webp', 'img/mini-precificador.webp', 'Precificador com janela para a etiqueta da loja',
         'Deixar o **preço por pessoa** visível: a dúvida do preço some na frente da lata.',
         [('Posicione', 'Na canaleta, **embaixo da lata** que ele precifica.'),
          ('Encaixe', 'A aba entra na canaleta e a **janela emoldura a etiqueta** da loja.')],
         [('Medida', '33 × 16', 'cm')],
         [{'grupo': 'Preço', 'itens': ['Janela sobre a etiqueta certa', 'Preço atualizado']}, CK_LOJA],
         gal=galeria('precificador', ['Precificador', 'Vista frontal', 'Vista 3/4', 'Detalhe'])),
]

P = {
    'slug': SLUG, 'cliente': 'Bordon', 'logoCliente': 'img/logo-cliente.webp',
    'nome': 'Enxoval', 'linha': 'Bordon 2027',
    'subtitulo': 'Montagem, execução e registro na loja',
    'tipo': 'Ilha, lata gigante, displays, balcão de degustação e peças de gôndola · 13 peças',
    'imagem': capa,
    'objetivo': {
        'texto': 'Levar a **linha tradicional** e o lançamento **Alta Proteína** até a gôndola: peça montada no ponto combinado, **mix completo** e **preço visível**. Cada leitura do QR prova a execução loja a loja.',
        'pontos': [
            {'titulo': 'Escaneie e escolha', 'texto': 'Marque só as peças que vai montar **nesta loja**. A página mostra a montagem de cada uma.'},
            {'titulo': 'Monte e abasteça', 'texto': 'Siga o passo a passo e confira o **checklist** no fim de cada peça.'},
            {'titulo': 'Registre em 1 minuto', 'texto': 'Loja, GPS, fachada, **foto da peça**, latas em falta e preço. A Friboi vê no painel no mesmo dia.'},
        ],
    },
    'kit': KIT,
    'execucao': {
        'titulo': 'Como ficou a peça',
        'skus': skus,
        'perguntas': [
            {'id': 'preco', 'texto': 'O preço está visível na peça ou na gôndola?'},
            {'id': 'ponto', 'texto': 'A peça ficou no ponto combinado com o gerente?'},
        ],
        'fotoPeca': True,
    },
    'faq': [
        {'p': 'Qual peça vai em cada loja?', 'r': 'Siga o **kit da loja** que veio na caixa (o código está na etiqueta). Atacarejo e hiper recebem ilha ou lata gigante; supermercado e vizinhança, display de balcão e peças de gôndola.'},
        {'p': 'A peça chegou avariada. O que faço?', 'r': 'Monte o que der, **tire a foto** e registre. A 75 LAB vê a foto e manda a reposição pela rota, sem precisar ligar.'},
        {'p': 'Faltou lata na peça. Marco onde?', 'r': 'No registro, toque nas **latas que estão faltando**. A falta vai para o trade e para o distribuidor da região.'},
        {'p': 'Preciso registrar em toda visita?', 'r': 'Sim. Cada visita com foto mostra se a peça **continua montada e abastecida**. Leva um minuto.'},
        {'p': 'O que acontece com os meus dados?', 'r': 'Nome, telefone e localização servem **só para acompanhar a execução** desta campanha. Ninguém de fora da 75 LAB e do trade Bordon vê.'},
    ],
}

html = (PAG / 'index.html').read_text()
bloco = re.search(r'(<script type="application/json" id="projeto">)([\s\S]*?)(</script>)', html)
dados = json.dumps(P, ensure_ascii=False, indent=2)
# textos que vêm da cotação citam a plataforma: na página do promotor vira "linha tradicional"
for a, b in [('selo Ponto Pronto', 'selo é só esquentar'), ('PS do Ponto Pronto', 'PS da linha tradicional'), ('arte Ponto Pronto', 'arte da linha tradicional'), ('Ponto Pronto', 'linha tradicional')]:
    dados = dados.replace(a, b)
html = html[:bloco.start(2)] + '\n' + dados + '\n' + html[bloco.end(2):]
html = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Treinamento de montagem do enxoval Bordon 2027 (linha tradicional e Alta Proteína): passo a passo, medidas, checklist e registro da execução.">', html)
html = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Enxoval Bordon 2027 · Treinamento de montagem">', html)
html = re.sub(r'<title>.*?</title>', '<title>Enxoval Bordon 2027 · linha tradicional e Alta Proteína | Montagem 75 LAB</title>', html)
html = re.sub(r'produtos/[a-z0-9-]+/(og\.jpg)?"', lambda m: f'produtos/{SLUG}/{m.group(1) or ""}"', html)
(PAG / 'index.html').write_text(html)
print('página ok ·', len(KIT), 'peças ·', len(skus), 'latas ·', sum(1 for _ in IMG.iterdir()), 'imagens')
