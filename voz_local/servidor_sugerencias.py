# Servidor local de "El viaje de Nubis": muestra el libro y guarda las sugerencias de idioma
# en G:\Nubis_Voz\sugerencias (sugerencias.jsonl y sugerencias.csv para Excel). Solo usa la biblioteca estandar.
import csv, html, json, os, socket, sys, threading
from datetime import datetime
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

PUERTO = 8765
AQUI = Path(__file__).resolve().parent
LIBRO = (AQUI.parent / 'Tira_Comica' / 'El_viaje_de_Nubis.html')
DEST = Path(r'G:\Nubis_Voz\sugerencias'); DEST.mkdir(parents=True, exist_ok=True)
JSONL, CSV = DEST / 'sugerencias.jsonl', DEST / 'sugerencias.csv'
LOCK = threading.Lock()
CAMPOS = ['recibido', 'fecha', 'idioma', 'escena', 'titulo', 'clave', 'original_es', 'actual', 'sugerido', 'nombre', 'comunidad', 'comentario', 'ip']
IDIOMAS = {'es': 'Español', 'quc': "K'iche'", 'cak': 'Kaqchikel', 'kek': "Q'eqchi'", 'mam': 'Mam'}

def txt(v, n=2000):
    return str(v or '').replace('\r', ' ').strip()[:n]

def guardar(o, ip):
    rec = datetime.now().isoformat(timespec='seconds')
    base = {k: txt(o.get(k), 1000) for k in ['fecha', 'idioma', 'escena', 'titulo', 'nombre', 'comunidad', 'comentario']}
    items = [{k: txt(it.get(k)) for k in ['clave', 'original_es', 'actual', 'sugerido']} for it in (o.get('items') or [])[:20] if isinstance(it, dict)]
    with LOCK:
        with open(JSONL, 'a', encoding='utf-8') as f:
            f.write(json.dumps({'recibido': rec, 'ip': ip, **base, 'items': items}, ensure_ascii=False) + '\n')
        nuevo = not CSV.exists()
        with open(CSV, 'a', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=CAMPOS)
            if nuevo: w.writeheader()
            for it in (items or [{}]):
                w.writerow({'recibido': rec, 'ip': ip, **base, **{k: it.get(k, '') for k in ['clave', 'original_es', 'actual', 'sugerido']}})

def leer():
    if not JSONL.exists(): return []
    out = []
    for l in JSONL.read_text(encoding='utf-8').splitlines():
        try: out.append(json.loads(l))
        except Exception: pass
    return out

class H(SimpleHTTPRequestHandler):
    def log_message(self, fmt, *a): sys.stdout.write('%s %s\n' % (self.address_string(), fmt % a))
    def enviar(self, code, body, tipo='text/html; charset=utf-8'):
        b = body.encode('utf-8') if isinstance(body, str) else body
        self.send_response(code); self.send_header('Content-Type', tipo); self.send_header('Content-Length', str(len(b)))
        self.send_header('Cache-Control', 'no-store'); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        ruta = self.path.split('?')[0]
        if ruta in ('/', '/index.html'):
            if not LIBRO.exists(): return self.enviar(404, f'No encontré el libro en {html.escape(str(LIBRO))}')
            return self.enviar(200, LIBRO.read_bytes())
        if ruta == '/api/estado': return self.enviar(200, json.dumps({'ok': True}), 'application/json')
        if ruta == '/sugerencias': return self.enviar(200, self.tabla())
        if ruta == '/sugerencias.csv' and CSV.exists(): return self.enviar(200, CSV.read_bytes(), 'text/csv; charset=utf-8')
        self.enviar(404, 'No encontrado')
    def do_POST(self):
        if self.path.split('?')[0] != '/api/sugerencias': return self.enviar(404, 'No encontrado')
        n = int(self.headers.get('Content-Length') or 0)
        if n <= 0 or n > 64000: return self.enviar(413, 'Muy grande')
        try: o = json.loads(self.rfile.read(n).decode('utf-8'))
        except Exception: return self.enviar(400, 'JSON inválido')
        if not isinstance(o, dict): return self.enviar(400, 'JSON inválido')
        guardar(o, self.client_address[0]); print('  ✔ Sugerencia guardada:', IDIOMAS.get(o.get('idioma'), o.get('idioma')), '· escena', o.get('escena'))
        self.enviar(200, json.dumps({'ok': True}), 'application/json')
    def tabla(self):
        e = html.escape; filas = []
        for s in reversed(leer()):
            its = ''.join(f"<div><code>{e(i.get('clave',''))}</code><br><s>{e(i.get('actual',''))}</s><br><b>{e(i.get('sugerido',''))}</b></div>" for i in s.get('items', []))
            filas.append(f"<tr><td>{e(s.get('recibido',''))}</td><td>{e(IDIOMAS.get(s.get('idioma'), s.get('idioma','')))}</td><td>{e(str(s.get('escena','')))}<br><small>{e(s.get('titulo',''))}</small></td><td>{its}</td><td>{e(s.get('comentario',''))}</td><td>{e(s.get('nombre',''))}<br><small>{e(s.get('comunidad',''))}</small></td></tr>")
        return ("<!doctype html><meta charset=utf-8><title>Sugerencias · El viaje de Nubis</title><style>body{font:15px system-ui;margin:20px;background:#f4f8fa;color:#123}"
                "table{border-collapse:collapse;width:100%;background:#fff}td,th{border:1px solid #cdd;padding:8px;vertical-align:top;text-align:left}th{background:#e3eef3}s{color:#a33}b{color:#075}div+div{margin-top:8px}</style>"
                f"<h1>Sugerencias recibidas ({len(filas)})</h1><p>Guardadas en <code>{e(str(DEST))}</code> · <a href='/sugerencias.csv'>Descargar CSV para Excel</a> · <a href='/'>Abrir el libro</a></p>"
                "<table><tr><th>Recibido</th><th>Idioma</th><th>Escena</th><th>Cambios (antes → sugerido)</th><th>Comentario</th><th>Quién</th></tr>" + ''.join(filas) + "</table>")

def ips():
    s = set()
    try:
        for i in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET): s.add(i[4][0])
    except Exception: pass
    return sorted(x for x in s if not x.startswith('127.'))

if __name__ == '__main__':
    print('=== El viaje de Nubis · servidor de sugerencias ===')
    print('Libro:', LIBRO); print('Sugerencias se guardan en:', DEST)
    print(f'\nEn esta PC:        http://localhost:{PUERTO}')
    for ip in ips(): print(f'En la red local:   http://{ip}:{PUERTO}')
    print(f'Ver sugerencias:   http://localhost:{PUERTO}/sugerencias')
    print('\nDejá esta ventana abierta mientras la gente use el libro. Ctrl+C para detener.\n')
    ThreadingHTTPServer(('0.0.0.0', PUERTO), H).serve_forever()
