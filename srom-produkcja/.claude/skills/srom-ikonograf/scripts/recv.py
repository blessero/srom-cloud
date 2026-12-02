#!/usr/bin/env python3
"""Local receiver: saves image files that the browser pane fetches from sites curl cannot reach (learnt 02.12.2026, Ndiaye).

Gallica (and other Cloudflare-guarded IIIF servers) answer 403 to curl. The route that works from Code:
 1. MB ticks Cloudflare's "Verify you are human" once in the browser pane (open any gallica.bnf.fr page there).
    The model never clicks it.
 2. Run this script in the background:   python3 recv.py <out dir>        (listens on 127.0.0.1:8765)
 3. Navigate the browser tab to http://127.0.0.1:8765/ (an error page; its origin is what matters) and run there:
      const r = await fetch('https://gallica.bnf.fr/iiif/ark:/12148/<ark>/f<n>/full/2400,/0/native.jpg');
      await fetch('/save?name=<file name>', {method: 'POST', body: await r.blob()});
    Gallica's IIIF sends Access-Control-Allow-Origin: *, so a page on localhost may read it. The other way round fails:
    a script on a gallica.bnf.fr page cannot post to localhost (the browser blocks public -> local requests).
    Gallica's SRU search has no CORS header: search in the pane or with Exa, fetch images this way.
    Keep each JS call under 45 s (the tool's limit): ~10 large files, or a background loop for more; 0.7 s apart.
    A hidden pane throttles timers: show it while a long loop runs.
 4. Stop the script when done (TaskStop). Files land in <out dir> under the name given (letters, digits, _ . - only).
The manifest https://gallica.bnf.fr/iiif/ark:/12148/<ark>/manifest.json gives each canvas's label (printed page or folio)
and the shelfmark: use it to find the title page or a quoted page before fetching."""
import http.server, os, re, sys, urllib.parse

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)


class H(http.server.BaseHTTPRequestHandler):
    def cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Private-Network", "true")

    def do_OPTIONS(self):
        self.send_response(204); self.cors(); self.end_headers()

    def do_POST(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        name = q.get("name", [""])[0]
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", name):
            self.send_response(400); self.cors(); self.end_headers(); return
        if "." not in name:
            name += ".jpg"
        data = self.rfile.read(int(self.headers["Content-Length"]))
        with open(os.path.join(OUT, name), "wb") as f:
            f.write(data)
        self.send_response(200); self.cors(); self.end_headers(); self.wfile.write(str(len(data)).encode())

    def log_message(self, *a):
        pass


http.server.HTTPServer(("127.0.0.1", 8765), H).serve_forever()
