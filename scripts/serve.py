"""Serve out/html at http://127.0.0.1:8000 for local testing.

Unlike plain `python -m http.server`, this makes the browser check for new
files on every load, so a rebuild shows up without clearing the cache.
"""
import functools
import http.server
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "out" / "html"


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    root = sys.argv[2] if len(sys.argv) > 2 else str(ROOT)
    print(f"Serving {root} at http://127.0.0.1:{port}", flush=True)
    try:
        http.server.ThreadingHTTPServer(
            ("127.0.0.1", port), functools.partial(Handler, directory=root)
        ).serve_forever()
    except KeyboardInterrupt:
        pass
