#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PDF do deck sem Node: comanda o Chrome sem janela pelo protocolo DevTools (só biblioteca padrão)
e monta o PDF com o PyMuPDF. Mesmo resultado do gerar-pdf.mjs: cada página é a tela exata
(1600 x 900 em 1,5x, estado final ?pdf=1), uma página por botão nas telas com abas, e a página 1
é a capa do PDF (pdf-capa.html) com link para a versão em HTML.

  python3 fonte/gerar_pdf.py <endereço do deck> <saída.pdf> [--paginas pasta]
  ex.: python3 fonte/gerar_pdf.py http://127.0.0.1:8765/bordon-enlatados-trade/v3/ v3/bordon-75lab-trade-2027.pdf
Variáveis: LINK (link da capa), CAPA (padrão pdf-capa.html), TITULO.
"""
import base64, json, os, socket, struct, subprocess, sys, tempfile, time, urllib.request

BASE = sys.argv[1].split('#')[0]
SAIDA = sys.argv[2]
PASTA = sys.argv[sys.argv.index('--paginas') + 1] if '--paginas' in sys.argv else ''
LINK = os.environ.get('LINK', 'https://projetos.75lab.com.br/bordon-enlatados-trade/')
CAPA = os.environ.get('CAPA', 'pdf-capa.html')
TITULO = os.environ.get('TITULO', 'Bordon x 75 LAB')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
PORTA = 9333


class CDP:
    """cliente WebSocket mínimo (RFC 6455) para o DevTools"""
    def __init__(self, url):
        host, resto = url[len('ws://'):].split('/', 1)
        h, p = host.split(':')
        self.s = socket.create_connection((h, int(p)))
        chave = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall(('GET /%s HTTP/1.1\r\nHost: %s\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                        'Sec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\n\r\n' % (resto, host, chave)).encode())
        r = b''
        while b'\r\n\r\n' not in r: r += self.s.recv(4096)
        self.buf = r.split(b'\r\n\r\n', 1)[1]; self.n = 0

    def _envia(self, txt):
        d = txt.encode(); m = os.urandom(4); cab = bytearray([0x81])
        if len(d) < 126: cab.append(0x80 | len(d))
        elif len(d) < 65536: cab.append(0x80 | 126); cab += struct.pack('>H', len(d))
        else: cab.append(0x80 | 127); cab += struct.pack('>Q', len(d))
        self.s.sendall(bytes(cab) + m + bytes(b ^ m[i % 4] for i, b in enumerate(d)))

    def _le(self, n):
        while len(self.buf) < n:
            c = self.s.recv(1 << 20)
            if not c: raise ConnectionError('DevTools fechou a conexão')
            self.buf += c
        r, self.buf = self.buf[:n], self.buf[n:]; return r

    def _quadro(self):
        msg = b''
        while True:
            b0, b1 = self._le(2); n = b1 & 0x7f
            if n == 126: n = struct.unpack('>H', self._le(2))[0]
            elif n == 127: n = struct.unpack('>Q', self._le(8))[0]
            msg += self._le(n)
            if b0 & 0x80: return msg.decode('utf-8', 'replace')

    def cmd(self, metodo, **params):
        self.n += 1; i = self.n
        self._envia(json.dumps({'id': i, 'method': metodo, 'params': params}))
        while True:
            m = json.loads(self._quadro())
            if m.get('id') == i:
                if 'error' in m: raise RuntimeError('%s: %s' % (metodo, m['error']))
                return m.get('result', {})

    def js(self, expr, espera=True):
        r = self.cmd('Runtime.evaluate', expression=expr, awaitPromise=espera, returnByValue=True)
        if 'exceptionDetails' in r: raise RuntimeError('erro no JS: %s' % r['exceptionDetails'].get('text'))
        return r.get('result', {}).get('value')


ESPERA_IMG = r'''(async () => {
  const t = document.querySelector('.tela.ativa') || document.body;
  const vis = [...t.querySelectorAll('img')].filter((i) => i.offsetParent !== null);
  vis.forEach((i) => { i.loading = 'eager'; });
  await Promise.race([Promise.all(vis.map((i) => i.complete ? 0 : new Promise((r) => { i.onload = i.onerror = r; }))), new Promise((r) => setTimeout(r, 15000))]);
  await document.fonts.ready; return vis.length;
})()'''


def main():
    perfil = tempfile.mkdtemp(prefix='cdp-')
    ch = subprocess.Popen([CHROME, '--headless=new', '--remote-debugging-port=%d' % PORTA, '--user-data-dir=' + perfil,
                           '--hide-scrollbars', '--mute-audio', '--no-first-run', '--window-size=1600,900', 'about:blank'],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(60):
            try:
                alvos = json.load(urllib.request.urlopen('http://127.0.0.1:%d/json' % PORTA)); break
            except Exception: time.sleep(.5)
        ws = [a for a in alvos if a.get('type') == 'page'][0]['webSocketDebuggerUrl']
        c = CDP(ws)
        c.cmd('Page.enable'); c.cmd('Runtime.enable')
        c.cmd('Emulation.setDeviceMetricsOverride', width=1600, height=900, deviceScaleFactor=1.5, mobile=False)
        paginas = []
        if PASTA: os.makedirs(PASTA, exist_ok=True)

        def foto(rot, link=''):
            time.sleep(.7)
            d = base64.b64decode(c.cmd('Page.captureScreenshot', format='jpeg', quality=80)['data'])
            paginas.append((d, link))
            if PASTA: open(os.path.join(PASTA, '%02d.jpg' % len(paginas)), 'wb').write(d)
            print('página', len(paginas), rot, '%d KB' % (len(d) // 1024), flush=True)

        def vai(url):
            c.cmd('Page.navigate', url=url)
            for _ in range(120):
                time.sleep(.25)
                if c.js('document.readyState') == 'complete': break
            c.js(ESPERA_IMG)

        vai(BASE + CAPA); foto('capa do PDF', LINK)
        vai(BASE + '?pdf=1#1')
        total = c.js("document.querySelectorAll('.tela').length")
        for n in range(1, total + 1):
            c.js("location.hash = '#%d'" % n)
            for _ in range(80):
                if (c.js("document.querySelector('#cont').textContent") or '').startswith('%02d' % n): break
                time.sleep(.1)
            c.js(ESPERA_IMG)
            est = c.js('window.__pdfEstados ? window.__pdfEstados() : 0') or 0
            if not est: foto('tela %d' % n); continue
            c.js("document.documentElement.classList.add('estados')")
            for k in range(est):
                c.js('window.__pdfEstado(%d)' % k); time.sleep(.5); c.js(ESPERA_IMG)
                foto('tela %d botão %d/%d' % (n, k + 1, est))
            c.js("document.documentElement.classList.remove('estados')")
    finally:
        ch.terminate()
        try: ch.wait(10)
        except Exception: ch.kill()

    import fitz
    doc = fitz.open()
    for jpg, link in paginas:
        pg = doc.new_page(width=960, height=540)
        pg.insert_image(pg.rect, stream=jpg)
        if link: pg.insert_link({'kind': fitz.LINK_URI, 'from': pg.rect, 'uri': link})
    doc.set_metadata({'title': TITULO, 'author': '75 LAB', 'creator': '75 LAB'})
    doc.save(SAIDA, garbage=3, deflate=True)
    print('PDF salvo:', SAIDA, len(paginas), 'páginas', '%.1f MB' % (os.path.getsize(SAIDA) / 1e6))


if __name__ == '__main__':
    main()
