"""Serve LUCID on a FREE port and open it in the browser.

Avoids port-in-use conflicts (auto-picks an open port) and forces correct MIME
types so ES modules (.js) and video (.mp4) load on Windows, where the registry
sometimes mislabels .js as text/plain and breaks module loading.

    python serve.py
"""
import functools
import http.server
import os
import socket
import socketserver
import subprocess
import sys
import threading
import webbrowser

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

# Generate the test clips + manifest on first run.
if not os.path.exists(os.path.join("media", "manifest.json")):
    print("Generating test clips...")
    subprocess.run([sys.executable, os.path.join("tools", "make_test_clip.py")])


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".js": "text/javascript", ".mjs": "text/javascript",
        ".mp4": "video/mp4", ".webm": "video/webm",
        ".json": "application/json", ".css": "text/css",
        ".html": "text/html", ".wasm": "application/wasm",
        ".svg": "image/svg+xml", "": "application/octet-stream",
    }
    def log_message(self, *a):
        pass  # quiet


# Pick a free port the OS hands us.
_s = socket.socket(); _s.bind(("127.0.0.1", 0)); PORT = _s.getsockname()[1]; _s.close()
URL = f"http://localhost:{PORT}/index.html"

print(f"\n  LUCID serving at {URL}", flush=True)
print("  Walk room to room (click to lock mouse, WASD). Ctrl+C to stop.\n", flush=True)
threading.Timer(1.0, lambda: webbrowser.open(URL)).start()

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped.")
