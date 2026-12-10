"""GET /jobs?city=Pune&q=analyst[&fresher_only=false]  -> JSON, newest first.

Works on Vercel (serverless Python) and locally via server.py. Standard library only.
"""
import json, os, sys
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from jobfeed.feed import load, search

JOBS = load()

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        qs = parse_qs(urlparse(self.path).query)
        first = lambda k: (qs.get(k) or [None])[0]
        fresher = (first("fresher_only") or "true").lower() not in ("false", "0", "no")
        results = search(JOBS, city=first("city"), role_contains=first("q"), fresher_only=fresher)
        body = json.dumps({"count": len(results), "jobs": results}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass
