r"""
serve.py  —  Local HTTP server for VAANI.
Run: python serve.py   (or double-click 'Start VAANI.bat')

Why serve via HTTP and not open vaani.html directly?
  Chrome does NOT save microphone permissions for file:// URLs.
  Serving from http://127.0.0.1 makes Chrome remember 'Allow' permanently.
"""
import http.server, os, threading, time, webbrowser, socket

PORT = 3000
HOST = "127.0.0.1"
ROOT = os.path.dirname(os.path.abspath(__file__))
URL  = f"http://{HOST}:{PORT}/index.html"


def port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex((HOST, port)) == 0


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)
    def log_message(self, *_):
        pass  # silent


def open_browser():
    time.sleep(0.9)
    # Try Chrome first, then Edge, then default
    for browser in ["chrome", "google-chrome", "chromium"]:
        try:
            controller = webbrowser.get(browser)
            controller.open(URL)
            return
        except Exception:
            pass
    webbrowser.open(URL)  # fallback


if __name__ == "__main__":
    if port_in_use(PORT):
        print(f"  Port {PORT} already in use — opening browser to existing server.")
        open_browser()
    else:
        server = http.server.HTTPServer((HOST, PORT), Handler)
        threading.Thread(target=open_browser, daemon=True).start()
        print(f"""
  ██╗   ██╗ █████╗  █████╗ ███╗   ██╗██╗
  ██║   ██║██╔══██╗██╔══██╗████╗  ██║██║
  ██║   ██║███████║███████║██╔██╗ ██║██║
  ╚██╗ ██╔╝██╔══██║██╔══██║██║╚██╗██║██║
   ╚████╔╝ ██║  ██║██║  ██║██║ ╚████║██║
    ╚═══╝  ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝

  VAANI — Voice AI Assistant
  ────────────────────────────
  ✅  URL  :  {URL}  (redesigned theme)
  🎙️  Chrome will REMEMBER mic permission after first Allow
  ⌨️  Press Ctrl+C to stop
""")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\n  VAANI stopped.")
            server.shutdown()
