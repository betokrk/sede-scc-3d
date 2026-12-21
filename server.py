import os
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'public')
PORTA = int(os.environ.get('PORT', '8080'))

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=RAIZ, **kw)

    def end_headers(self):
        # o catálogo é editável: não deixar cache antigo no navegador
        if self.path.endswith('.json'):
            self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        super().end_headers()

    def log_message(self, fmt, *args):
        print('%s - %s' % (self.address_string(), fmt % args), flush=True)

if __name__ == '__main__':
    print('Sede SCC 3D na porta', PORTA, flush=True)
    ThreadingHTTPServer(('0.0.0.0', PORTA), Handler).serve_forever()
