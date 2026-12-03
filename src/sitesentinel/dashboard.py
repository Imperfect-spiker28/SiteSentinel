"""Static HTML status dashboard renderer."""

from __future__ import annotations

import html
from datetime import datetime, timezone
from typing import Any, Dict, List


def render_status_html(summaries: List[Dict[str, Any]], title: str = "SiteSentinel Status") -> str:
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    down_count = sum(1 for s in summaries if s["latest_status"] == "DOWN")
    degraded_count = sum(1 for s in summaries if s["latest_status"] == "DEGRADED")

    if down_count > 0:
        banner_class = "banner down"
        banner_text = f"{down_count} service(s) experiencing outage"
    elif degraded_count > 0:
        banner_class = "banner degraded"
        banner_text = f"{degraded_count} service(s) degraded"
    elif summaries:
        banner_class = "banner up"
        banner_text = "All monitored systems operational"
    else:
        banner_class = "banner"
        banner_text = "No check history recorded yet"

    cards: List[str] = []
    for s in summaries:
        st = str(s["latest_status"]).lower()
        tls_str = f"{s['tls_days_left']}d TLS" if s["tls_days_left"] is not None else "HTTP"
        err_html = f"<div class='err'>{html.escape(str(s['error']))}</div>" if s.get("error") else ""
        cards.append(
            f"""
            <article class="card">
              <div class="row">
                <div>
                  <h2>{html.escape(str(s['name']))}</h2>
                  <div class="url">{html.escape(str(s['url']))}</div>
                </div>
                <span class="badge {html.escape(st)}">{html.escape(str(s['latest_status']))}</span>
              </div>
              <div class="metrics">
                <span>Uptime: <strong>{s['uptime_pct']}%</strong></span>
                <span>Latency: <strong>{s['latest_latency_ms']} ms</strong> (avg {s['avg_latency_ms']} ms)</span>
                <span>{html.escape(tls_str)}</span>
              </div>
              {err_html}
            </article>
            """.strip()
        )

    cards_html = "\n".join(cards) or "<p>Run <code>sitesentinel check</code> to populate history.</p>"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)}</title>
  <style>
    :root {{
      --bg: #0b0f14;
      --surface: #121821;
      --elevated: #1a2230;
      --text: #e6edf3;
      --muted: #8b949e;
      --border: #263142;
      --up: #22c55e;
      --degraded: #f59e0b;
      --down: #ef4444;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: ui-sans-serif, system-ui, -apple-system, sans-serif;
      background: var(--bg);
      color: var(--text);
      padding: 2rem 1rem;
    }}
    main {{ max-width: 880px; margin: 0 auto; }}
    header {{ display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 1rem; }}
    h1 {{ margin: 0; font-size: 1.6rem; }}
    .ts {{ color: var(--muted); font-size: 0.85rem; }}
    .banner {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 0.9rem 1.1rem;
      font-weight: 600;
      margin-bottom: 1.25rem;
    }}
    .banner.up {{ border-left: 4px solid var(--up); }}
    .banner.degraded {{ border-left: 4px solid var(--degraded); }}
    .banner.down {{ border-left: 4px solid var(--down); }}
    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1rem 1.1rem;
      margin-bottom: 0.75rem;
    }}
    .row {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 1rem; }}
    h2 {{ margin: 0; font-size: 1.05rem; }}
    .url {{ color: var(--muted); font-size: 0.82rem; margin-top: 0.15rem; }}
    .badge {{
      font-size: 0.75rem;
      font-weight: 700;
      padding: 0.2rem 0.6rem;
      border-radius: 999px;
      background: var(--elevated);
    }}
    .badge.up {{ color: var(--up); }}
    .badge.degraded {{ color: var(--degraded); }}
    .badge.down {{ color: var(--down); }}
    .metrics {{
      display: flex;
      flex-wrap: wrap;
      gap: 1.25rem;
      margin-top: 0.75rem;
      font-size: 0.85rem;
      color: var(--muted);
    }}
    .metrics strong {{ color: var(--text); }}
    .err {{ margin-top: 0.5rem; color: var(--down); font-size: 0.82rem; font-family: monospace; }}
  </style>
</head>
<body>
  <main>
    <header>
      <h1>{html.escape(title)}</h1>
      <span class="ts">Updated {html.escape(generated_at)}</span>
    </header>
    <div class="{banner_class}">{html.escape(banner_text)}</div>
    {cards_html}
  </main>
</body>
</html>
"""
