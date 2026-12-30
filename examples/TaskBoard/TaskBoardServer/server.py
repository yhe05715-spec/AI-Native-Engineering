"""Local demo only. Run python TaskBoardServer/server.py from TaskBoard."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sqlite3
from contextlib import closing

ROOT = Path(__file__).resolve().parent.parent


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, value, html=False):
        data = value if html else json.dumps(value).encode()
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8" if html else "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path.partition("?")[0] == "/":
            return self.reply(200, (ROOT / "TaskBoardFrontend/index.html").read_bytes(), True)
        if self.path != "/tasks":
            return self.reply(404, {"error": "not_found"})
        with closing(sqlite3.connect(self.server.db)) as db, db:
            rows = db.execute("SELECT id, title FROM tasks ORDER BY id DESC")
            self.reply(200, [{"id": i, "title": t} for i, t in rows])

    def do_POST(self):
        if self.path != "/tasks":
            return self.reply(404, {"error": "not_found"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 4096 or self.headers.get_content_type() != "application/json":
                raise ValueError
            title = json.loads(self.rfile.read(size))["title"]
            if not isinstance(title, str) or not 1 <= len(title.strip()) <= 100:
                raise ValueError
        except (ValueError, KeyError, TypeError):
            return self.reply(400, {"error": "invalid_request"})
        with closing(sqlite3.connect(self.server.db)) as db, db:
            key = db.execute("INSERT INTO tasks(title) VALUES (?)", (title.strip(),)).lastrowid
        self.reply(201, {"id": key, "title": title.strip()})


def create_server(path, port=0):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY, title TEXT NOT NULL)")
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    server.db = path
    return server


if __name__ == "__main__":
    with create_server(ROOT / "tasks.sqlite", 8765) as app:
        print("http://127.0.0.1:8765")
        app.serve_forever()
