"""Tests for SiteSentinel."""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from sitesentinel.cli import main


class _Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/health":
            body = b'{"ok": true}'
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            body = b"service unavailable"
            self.send_response(503)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        return


def test_probe_live_endpoints_and_dashboard(tmp_path: Path, capsys) -> None:
    server = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        targets_file = tmp_path / "targets.json"
        targets_file.write_text(
            json.dumps(
                [
                    {"name": "API Health", "url": f"http://127.0.0.1:{port}/health", "contains": '"ok": true'},
                    {"name": "Down Endpoint", "url": f"http://127.0.0.1:{port}/fail", "expected_status": 200},
                ]
            ),
            encoding="utf-8",
        )
        db_file = tmp_path / "history.db"

        rc = main(["check", str(targets_file), "--db", str(db_file), "--fail-on-down", "--json"])
        assert rc == 1
        payload = json.loads(capsys.readouterr().out)
        assert payload["checked"] == 2
        assert payload["down"] == 1
        statuses = {r["name"]: r["status"] for r in payload["results"]}
        assert statuses["API Health"] == "UP"
        assert statuses["Down Endpoint"] == "DOWN"

        out_html = tmp_path / "status.html"
        rc_dash = main(["dashboard", "--db", str(db_file), "--output", str(out_html)])
        assert rc_dash == 0
        html_text = out_html.read_text(encoding="utf-8")
        assert "API Health" in html_text
        assert "Down Endpoint" in html_text
        assert "50.0%" in html_text or "100.0%" in html_text
    finally:
        server.shutdown()
        server.server_close()


def test_body_mismatch_and_degraded_threshold(tmp_path: Path) -> None:
    from sitesentinel.monitor import TargetConfig, probe_target

    server = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        mismatch = probe_target(
            TargetConfig(name="Mismatch", url=f"http://127.0.0.1:{port}/health", contains='"ok": false')
        )
        assert mismatch.status == "DOWN"
        assert "Missing expected substring" in (mismatch.error or "")

        degraded = probe_target(
            TargetConfig(name="Slow", url=f"http://127.0.0.1:{port}/health", warn_ms=0.001)
        )
        assert degraded.status == "DEGRADED"
    finally:
        server.shutdown()
        server.server_close()
