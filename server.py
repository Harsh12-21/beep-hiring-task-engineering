"""Local server: python server.py  ->  http://localhost:8000/jobs?city=Pune&q=analyst"""
import os
from http.server import HTTPServer
from api.jobs import handler

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"Serving on http://localhost:{port}/jobs")
    HTTPServer(("0.0.0.0", port), handler).serve_forever()
