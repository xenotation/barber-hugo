#!/usr/bin/env python3
"""Preview the compiled site locally with its clean post URLs."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent.parent


class PreviewHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        url = urlsplit(self.path)
        file = Path(self.translate_path(self.path))
        if not url.path.endswith("/") and not file.is_file() and Path(f"{file}.html").is_file():
            self.path = urlunsplit(url._replace(path=f"{url.path}.html"))
        return super().send_head()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=1313)
    args = parser.parse_args()
    dist = ROOT / "dist"
    if not (dist / "index.html").exists():
        parser.error("Build the site with python3 scripts/build.py first.")
    handler = partial(PreviewHandler, directory=dist)
    with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
        print(f"Preview at http://127.0.0.1:{server.server_port}/", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
