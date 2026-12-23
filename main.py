import http.server
import socketserver

PORT = 8080


class Handler(http.server.SimpleHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        html = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
body { background: #121212; color: #fff; font-family: sans-serif; padding: 20px; }
.card { background: #1e1e1e; padding: 15px; border-radius: 8px; margin-top: 10px; }
h1 { color: #00e5ff; }
</style>
</head>
<body>
<h1>OwlFiles Interface</h1>
<div class="card">
<p>Bridge is active. Configure your source files.</p>
</div>
</body>
</html>"""
        self.wfile.write(html.encode("utf-8"))


with socketserver.TCPServer(("", PORT), Handler) as httpd:
    httpd.serve_forever()
