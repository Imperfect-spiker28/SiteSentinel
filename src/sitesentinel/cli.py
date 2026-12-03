"""Command-line interface for SiteSentinel."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from .dashboard import render_status_html
from .monitor import check_targets, load_targets, record_results, summarize_history


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sitesentinel",
        description="Multi-endpoint uptime, latency, TLS expiry monitor and static status page generator.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser("check", help="Probe endpoints from a JSON target list")
    p_check.add_argument("targets", help="Path to targets JSON file")
    p_check.add_argument("--db", default="sitesentinel.db", help="SQLite history file (default: sitesentinel.db)")
    p_check.add_argument("--json", action="store_true", help="Emit JSON output")
    p_check.add_argument("--fail-on-down", action="store_true", help="Exit 1 if any target is DOWN")

    p_dash = sub.add_parser("dashboard", help="Generate static HTML status dashboard from SQLite history")
    p_dash.add_argument("--db", default="sitesentinel.db", help="SQLite history file")
    p_dash.add_argument("--output", default="status.html", help="Output HTML file path")
    p_dash.add_argument("--title", default="SiteSentinel Status", help="Dashboard title")

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "check":
        try:
            targets = load_targets(args.targets)
        except (FileNotFoundError, ValueError, KeyError, json.JSONDecodeError) as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2

        results = check_targets(targets)
        record_results(args.db, results)

        if args.json:
            payload = {
                "checked": len(results),
                "down": sum(1 for r in results if r.status == "DOWN"),
                "results": [
                    {
                        "name": r.name,
                        "url": r.url,
                        "status": r.status,
                        "http_code": r.http_code,
                        "latency_ms": r.latency_ms,
                        "tls_days_left": r.tls_days_left,
                        "error": r.error,
                        "checked_at": r.checked_at,
                    }
                    for r in results
                ],
            }
            print(json.dumps(payload, indent=2))
        else:
            for r in results:
                print(f"[{r.status}] {r.name} ({r.url}) -> code={r.http_code} latency={r.latency_ms}ms")
                if r.error:
                    print(f"  Error: {r.error}")

        if args.fail_on_down and any(r.status == "DOWN" for r in results):
            return 1
        return 0

    if args.command == "dashboard":
        summaries = summarize_history(args.db)
        html_doc = render_status_html(summaries, title=args.title)
        Path(args.output).write_text(html_doc, encoding="utf-8")
        print(f"Wrote {args.output} ({len(summaries)} service(s))")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
