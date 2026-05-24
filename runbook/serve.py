# /// script
# requires-python = ">=3.11"
# ///
"""
Serves the Skills Runbook on http://localhost:8765 and opens it in the browser.

Run with uv (no venv setup needed):

    uv run serve.py
    uv run serve.py --port 9000

Or with plain Python (also has no dependencies):

    python serve.py
"""
from __future__ import annotations

import argparse
import http.server
import os
import socketserver
import sys
import threading
import webbrowser
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def main() -> int:
    parser = argparse.ArgumentParser(description="Serve the Skills Runbook locally.")
    parser.add_argument("-p", "--port", type=int, default=8765)
    parser.add_argument("--no-open", action="store_true", help="Don't open the browser.")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    os.chdir(root)

    handler = http.server.SimpleHTTPRequestHandler

    class ReusableTCPServer(socketserver.TCPServer):
        allow_reuse_address = True

    with ReusableTCPServer(("127.0.0.1", args.port), handler) as httpd:
        url = f"http://localhost:{args.port}/"
        print()
        print("  \033[33mSkills Runbook\033[0m")
        print(f"  \033[90mserving {root}\033[0m")
        print(f"  \033[36m→ {url}\033[0m")
        print()
        print("  Ctrl+C to stop.")
        print()
        if not args.no_open:
            threading.Timer(0.4, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
