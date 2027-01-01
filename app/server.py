from http.server import BaseHTTPRequestHandler, HTTPServer
import socket

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health':
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'{"status": "ok"}')
            return

        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        hostname = socket.gethostname()
        html = f"""
        <h1>Production VPS + Docker Boilerplate</h1>
        <p>Сервер работает в Docker-контейнере за Nginx!</p>
        <p><b>ID контейнера:</b> {hostname}</p>
        """
        self.wfile.write(html.encode('utf-8'))

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 8000), Handler)
    print('Server running on port 8000...')
    server.serve_forever()

