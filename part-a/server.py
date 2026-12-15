import json
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PART_A_DIR = Path(__file__).resolve().parent
PART_B_SRC_DIR = PART_A_DIR.parent / "part-b" / "src"

if str(PART_B_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(PART_B_SRC_DIR))

import improved  # noqa: E402
from kb_loader import load_knowledge_base  # noqa: E402

KB_ENTRIES = load_knowledge_base()


class DailyBrewHandler(SimpleHTTPRequestHandler):
    """Serve static Part A files and handle POST /api/chat using Part B improved.py."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PART_A_DIR), **kwargs)

    def send_json(self, status_code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/api/chat":
            self.send_json(404, {"error": "Endpoint not found."})
            return

        try:
            content_length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_json(400, {"error": "Invalid Content-Length header."})
            return

        if content_length <= 0:
            self.send_json(400, {"error": "Request body is required."})
            return

        try:
            raw_body = self.rfile.read(content_length)
            data = json.loads(raw_body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self.send_json(400, {"error": "Request body must be valid JSON."})
            return

        question = data.get("question") if isinstance(data, dict) else None
        if not isinstance(question, str) or not question.strip():
            self.send_json(400, {"error": "A non-empty 'question' string is required."})
            return

        try:
            result = improved.answer(question.strip(), knowledge_base=KB_ENTRIES)
            self.send_json(200, result)
        except Exception as exc:
            self.send_json(500, {"error": f"Unable to generate response: {exc}"})


def run_server(host="127.0.0.1", port=8000):
    server = ThreadingHTTPServer((host, port), DailyBrewHandler)
    print(f"Daily Brew server running at http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Daily Brew server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    run_server()
