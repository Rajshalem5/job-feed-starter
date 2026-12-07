"""GET /jobs?city=Pune&q=analyst -> fresher feed, newest first."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from jobfeed.feed import load, search


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/jobs":
            self.send_error(404)
            return
        p = parse_qs(url.query)
        jobs = search(load(), city=p.get("city", [None])[0],
                      role_contains=p.get("q", [None])[0])
        body = json.dumps(jobs).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()