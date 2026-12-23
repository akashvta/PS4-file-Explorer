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
  body {
    background: #121212; color: #e0e0e0; font-family: sans-serif;
    margin: 0; display: flex; height: 100vh;
  }
  .sidebar {
    width: 200px; background: #1c1c1c; border-right: 1px solid #333;
    padding: 20px; display: flex; flex-direction: column; gap: 15px;
  }
  .sidebar h2 { font-size: 1.2rem; color: #00e5ff; margin-bottom: 20px; }
  .sidebar div { cursor: pointer; padding: 10px; border-radius: 6px; }
  .sidebar div:hover { background: #2c2c2c; }
  .main { flex: 1; padding: 20px; overflow-y: auto; }
  .grid {
    display: grid; grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
    gap: 15px;
  }
  .card {
    background: #1c1c1c; border: 1px solid #333; border-radius: 8px;
    padding: 15px; text-align: center; cursor: pointer;
  }
  .card:hover { border-color: #00e5ff; }
  .icon { font-size: 40px; margin-bottom: 10px; }
  .title { font-size: 0.9rem; word-break: break-word; }
  .size { font-size: 0.8rem; color: #888; margin-top: 5px; }
</style>
</head>
<body>
<div class="sidebar">
  <h2>OwlFiles UI</h2>
  <div>📁 Internal Storage</div>
  <div>🌐 Network Shares</div>
  <div>⭐ Favorites</div>
</div>
<div class="main">
  <h2>Internal Storage</h2>
  <div class="grid">
    <div class="card">
      <div class="icon">📁</div>
      <div class="title">Movies</div>
      <div class="size">Folder</div>
    </div>
    <div class="card">
      <div class="icon">📁</div>
      <div class="title">PKG Games</div>
      <div class="size">Folder</div>
    </div>
    <div class="card">
      <div class="icon">📄</div>
      <div class="title">Game_Update.pkg</div>
      <div class="size">480 MB</div>
    </div>
  </div>
</div>
</body>
</html>"""
        self.wfile.write(html.encode("utf-8"))


with socketserver.TCPServer(("", PORT), Handler) as httpd:
    httpd.serve_forever()
