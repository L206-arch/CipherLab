#!/usr/bin/env python3
"""CipherLab 全栈服务：静态页面 + SQLite 留存 API。仅依赖 Python 标准库。"""

import json
import os
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(ROOT, "cipherlab.db")
PAGE_PATH = os.path.join(ROOT, "index.html")
PORT = int(os.environ.get("CIPHERLAB_PORT", "8765"))
HOST = os.environ.get("CIPHERLAB_HOST", "127.0.0.1")
MAX_BODY = 4 * 1024 * 1024

UPSERT_SQL = """
INSERT INTO records
  (id, tool, tool_id, input_text, output_text, starred, source, created_at, updated_at)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
ON CONFLICT(id) DO UPDATE SET
  tool=excluded.tool,
  tool_id=excluded.tool_id,
  input_text=excluded.input_text,
  output_text=excluded.output_text,
  starred=excluded.starred,
  source=excluded.source,
  created_at=excluded.created_at,
  updated_at=excluded.updated_at
"""


def get_db():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute(
        """CREATE TABLE IF NOT EXISTS records (
             id TEXT PRIMARY KEY,
             tool TEXT NOT NULL DEFAULT '',
             tool_id TEXT NOT NULL DEFAULT '',
             input_text TEXT NOT NULL DEFAULT '',
             output_text TEXT NOT NULL DEFAULT '',
             starred INTEGER NOT NULL DEFAULT 0,
             source TEXT NOT NULL DEFAULT 'auto',
             created_at INTEGER NOT NULL,
             updated_at INTEGER NOT NULL
           )"""
    )
    conn.execute("CREATE INDEX IF NOT EXISTS idx_records_created ON records(created_at DESC)")
    conn.commit()
    return conn


def normalize(record, fallback_id=None):
    import time

    now = int(time.time() * 1000)
    record_id = str(record.get("id") or fallback_id or "").strip()
    if not record_id:
        raise ValueError("记录缺少 id")
    return (
        record_id,
        str(record.get("tool") or "未分类")[:200],
        str(record.get("toolId") or record.get("tool_id") or "")[:200],
        str(record.get("input") or record.get("input_text") or "")[:20000],
        str(record.get("output") or record.get("output_text") or "")[:20000],
        1 if record.get("starred") else 0,
        str(record.get("source") or "auto")[:50],
        int(record.get("createdAt") or record.get("created_at") or now),
        int(record.get("updatedAt") or record.get("updated_at") or now),
    )


class Handler(BaseHTTPRequestHandler):
    server_version = "CipherLab/1.0"

    def log_message(self, fmt, *args):
        print("[%s] %s" % (self.log_date_time_string(), fmt % args), flush=True)

    def _send(self, code, body, content_type="application/json; charset=utf-8"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.end_headers()
        self.wfile.write(data)

    def _json(self, code, payload):
        self._send(code, json.dumps(payload, ensure_ascii=False))

    def _error(self, code, message):
        self._json(code, {"ok": False, "error": message})

    def _read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length <= 0:
            return {}
        if length > MAX_BODY:
            raise ValueError("请求体过大")
        raw = self.rfile.read(length).decode("utf-8")
        value = json.loads(raw) if raw.strip() else {}
        if not isinstance(value, dict):
            raise ValueError("请求体必须是 JSON 对象")
        return value

    def _serve_page(self):
        if not os.path.exists(PAGE_PATH):
            return self._send(
                503,
                "<h1>缺少 index.html</h1><p>请把前端页面放在 server.py 同目录下。</p>",
                "text/html; charset=utf-8",
            )
        with open(PAGE_PATH, "rb") as fh:
            self._send(200, fh.read(), "text/html; charset=utf-8")

    def do_OPTIONS(self):
        self._json(204, {})

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            return self._serve_page()
        if path == "/api/health":
            with get_db() as conn:
                count = conn.execute("SELECT COUNT(*) FROM records").fetchone()[0]
            return self._json(200, {"ok": True, "service": "CipherLab", "records": count})
        if path == "/api/vault":
            with get_db() as conn:
                rows = conn.execute("SELECT * FROM records ORDER BY created_at DESC").fetchall()
            return self._json(200, {"ok": True, "records": [dict(r) for r in rows]})
        # 仅允许读取项目根目录下的静态文件，防止路径穿越
        name = os.path.basename(unquote(path))
        static_path = os.path.join(ROOT, name)
        if name and os.path.isfile(static_path):
            ctype = "text/html; charset=utf-8" if name.endswith((".html", ".htm")) else "application/octet-stream"
            with open(static_path, "rb") as fh:
                return self._send(200, fh.read(), ctype)
        return self._error(404, "接口不存在")

    def do_POST(self):
        path = urlparse(self.path).path
        if path != "/api/vault":
            return self._error(404, "接口不存在")
        try:
            payload = self._read_json()
            row = normalize(payload)
            with get_db() as conn:
                conn.execute(UPSERT_SQL, row)
                conn.commit()
            return self._json(200, {"ok": True, "id": row[0]})
        except Exception as exc:
            return self._error(400, str(exc))

    def do_PUT(self):
        path = urlparse(self.path).path
        prefix = "/api/vault/"
        if not path.startswith(prefix):
            return self._error(404, "接口不存在")
        record_id = unquote(path[len(prefix):])
        if not record_id:
            return self._error(400, "缺少记录 ID")
        try:
            payload = self._read_json()
            payload["id"] = record_id
            row = normalize(payload, record_id)
            with get_db() as conn:
                conn.execute(UPSERT_SQL, row)
                conn.commit()
            return self._json(200, {"ok": True, "id": record_id})
        except Exception as exc:
            return self._error(400, str(exc))

    def do_DELETE(self):
        path = urlparse(self.path).path
        prefix = "/api/vault/"
        try:
            with get_db() as conn:
                if path == "/api/vault":
                    conn.execute("DELETE FROM records")
                    affected = "all"
                elif path.startswith(prefix):
                    record_id = unquote(path[len(prefix):])
                    conn.execute("DELETE FROM records WHERE id = ?", (record_id,))
                    affected = record_id
                else:
                    return self._error(404, "接口不存在")
                conn.commit()
            return self._json(200, {"ok": True, "deleted": affected})
        except Exception as exc:
            return self._error(400, str(exc))


def main():
    get_db()
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print("CipherLab 全栈服务已启动")
    print("  页面: http://%s:%d/" % (HOST, PORT))
    print("  数据库: %s" % DB_PATH)
    print("  健康检查: http://%s:%d/api/health" % (HOST, PORT))
    print("按 Ctrl+C 停止服务", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n服务已停止")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
