"""Concurrent HTTP/HTTPS endpoint prober, TLS inspector, and SQLite history store."""

from __future__ import annotations

import json
import socket
import sqlite3
import ssl
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional
from urllib.parse import urlparse


@dataclass
class TargetConfig:
    name: str
    url: str
    method: str = "GET"
    expected_status: int = 200
    timeout_s: float = 5.0
    contains: Optional[str] = None
    warn_ms: float = 1000.0


@dataclass
class ProbeResult:
    name: str
    url: str
    status: str  # UP | DEGRADED | DOWN
    http_code: Optional[int]
    latency_ms: float
    tls_days_left: Optional[int]
    error: Optional[str]
    checked_at: str


def load_targets(path: str | Path) -> List[TargetConfig]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError("Targets file must contain a JSON array")
    targets: List[TargetConfig] = []
    for item in raw:
        targets.append(
            TargetConfig(
                name=str(item["name"]),
                url=str(item["url"]),
                method=str(item.get("method", "GET")).upper(),
                expected_status=int(item.get("expected_status", 200)),
                timeout_s=float(item.get("timeout_s", 5.0)),
                contains=item.get("contains"),
                warn_ms=float(item.get("warn_ms", 1000.0)),
            )
        )
    return targets


def inspect_tls_days_left(url: str, timeout_s: float = 4.0) -> Optional[int]:
    """Return days until TLS certificate expiration for HTTPS URLs, or None."""
    parsed = urlparse(url)
    if parsed.scheme.lower() != "https" or not parsed.hostname:
        return None
    port = parsed.port or 443
    ctx = ssl.create_default_context()
    try:
        with socket.create_connection((parsed.hostname, port), timeout=timeout_s) as sock:
            with ctx.wrap_socket(sock, server_hostname=parsed.hostname) as ssock:
                cert = ssock.getpeercert()
        not_after = cert.get("notAfter") if cert else None
        if not not_after:
            return None
        exp = datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
        delta = exp - datetime.now(timezone.utc)
        return max(0, delta.days)
    except Exception:
        return None


def probe_target(target: TargetConfig) -> ProbeResult:
    """Execute a single HTTP/HTTPS probe."""
    checked_at = datetime.now(timezone.utc).isoformat()
    start = time.perf_counter()
    req = urllib.request.Request(target.url, method=target.method)
    http_code: Optional[int] = None
    error: Optional[str] = None
    body_text = ""

    try:
        with urllib.request.urlopen(req, timeout=target.timeout_s) as resp:
            http_code = resp.getcode()
            if target.contains:
                body_text = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        http_code = exc.code
        error = f"HTTP {exc.code}"
    except Exception as exc:
        error = str(exc)

    latency_ms = round((time.perf_counter() - start) * 1000.0, 2)
    tls_days = inspect_tls_days_left(target.url, timeout_s=min(target.timeout_s, 4.0))

    if error and http_code is None:
        status = "DOWN"
    elif http_code != target.expected_status:
        status = "DOWN"
        error = error or f"Expected {target.expected_status}, got {http_code}"
    elif target.contains and target.contains not in body_text:
        status = "DOWN"
        error = f"Missing expected substring: {target.contains!r}"
    elif latency_ms > target.warn_ms or (tls_days is not None and tls_days < 14):
        status = "DEGRADED"
    else:
        status = "UP"

    return ProbeResult(
        name=target.name,
        url=target.url,
        status=status,
        http_code=http_code,
        latency_ms=latency_ms,
        tls_days_left=tls_days,
        error=error,
        checked_at=checked_at,
    )


def check_targets(targets: List[TargetConfig], max_workers: int = 8) -> List[ProbeResult]:
    if not targets:
        return []
    workers = min(max_workers, len(targets))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(probe_target, targets))


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            url TEXT NOT NULL,
            status TEXT NOT NULL,
            http_code INTEGER,
            latency_ms REAL NOT NULL,
            tls_days_left INTEGER,
            error TEXT,
            checked_at TEXT NOT NULL
        )
        """
    )
    conn.commit()


def record_results(db_path: str | Path, results: List[ProbeResult]) -> None:
    with sqlite3.connect(str(db_path)) as conn:
        init_db(conn)
        conn.executemany(
            """
            INSERT INTO checks (name, url, status, http_code, latency_ms, tls_days_left, error, checked_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (r.name, r.url, r.status, r.http_code, r.latency_ms, r.tls_days_left, r.error, r.checked_at)
                for r in results
            ],
        )
        conn.commit()


def summarize_history(db_path: str | Path) -> List[Dict[str, Any]]:
    """Aggregate per-service uptime and latest check from SQLite."""
    with sqlite3.connect(str(db_path)) as conn:
        init_db(conn)
        rows = conn.execute(
            """
            SELECT name, url, status, http_code, latency_ms, tls_days_left, error, checked_at
            FROM checks
            ORDER BY id DESC
            """
        ).fetchall()

    grouped: Dict[str, List[tuple[Any, ...]]] = {}
    for row in rows:
        grouped.setdefault(row[0], []).append(row)

    summaries: List[Dict[str, Any]] = []
    for name, items in grouped.items():
        latest = items[0]
        total = len(items)
        up_count = sum(1 for r in items if r[2] in ("UP", "DEGRADED"))
        avg_ms = round(sum(float(r[4]) for r in items) / total, 2)
        summaries.append(
            {
                "name": name,
                "url": latest[1],
                "latest_status": latest[2],
                "http_code": latest[3],
                "latest_latency_ms": latest[4],
                "avg_latency_ms": avg_ms,
                "tls_days_left": latest[5],
                "error": latest[6],
                "checked_at": latest[7],
                "uptime_pct": round((up_count / total) * 100.0, 2),
                "total_checks": total,
            }
        )
    return summaries
