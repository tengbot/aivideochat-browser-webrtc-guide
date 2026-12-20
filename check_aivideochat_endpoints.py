#!/usr/bin/env python3
"""Read-only HTTP & indexing readiness probe for AIVideoChat core pages.

Zero dependencies (Python 3 stdlib only), zero API billing, zero cookies.
Usage:
    python3 check_aivideochat_endpoints.py
    python3 check_aivideochat_endpoints.py --json
"""

import argparse
import html
import json
import re
import ssl
import sys
import time
import urllib.error
import urllib.request

CORE_PAGES = [
    ("Home — Make an AI Character Talk", "https://aivideochat.im/"),
    ("AI Video Chat with AI Characters", "https://aivideochat.im/ai-video-chat"),
    ("AI Video Call — 1-on-1 Live Calls", "https://aivideochat.im/ai-video-call"),
    ("Free Voice Warm-Up & Preview", "https://aivideochat.im/ai-video-call-free"),
]

UA = "aivideochat-browser-webrtc-guide/1.0 (read-only health probe)"


def probe_url(label: str, url: str, timeout: int = 12) -> dict:
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            raw = resp.read(250_000).decode("utf-8", "replace")
            elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)
            x_robots = resp.headers.get("X-Robots-Tag", "")
            meta_robots = re.findall(
                r'<meta[^>]+name=["\']robots["\'][^>]+content=["\']([^"\']*)["\']',
                raw,
                re.I,
            )
            title_m = re.search(r"<title[^>]*>(.*?)</title>", raw, re.I | re.S)
            title = html.unescape(re.sub(r"\s+", " ", title_m.group(1)).strip()) if title_m else ""
            noindex = bool(re.search(r"noindex", x_robots + " " + " ".join(meta_robots), re.I))
            return {
                "label": label,
                "url": url,
                "status": resp.status,
                "latency_ms": elapsed_ms,
                "noindex": noindex,
                "title": title,
                "ok": resp.status == 200 and not noindex,
            }
    except urllib.error.HTTPError as exc:
        return {
            "label": label,
            "url": url,
            "status": exc.code,
            "latency_ms": round((time.perf_counter() - t0) * 1000, 1),
            "noindex": None,
            "title": "",
            "ok": False,
        }
    except Exception as exc:
        return {
            "label": label,
            "url": url,
            "status": f"ERROR:{type(exc).__name__}",
            "latency_ms": round((time.perf_counter() - t0) * 1000, 1),
            "noindex": None,
            "title": str(exc),
            "ok": False,
        }


def main() -> int:
    parser = argparse.ArgumentParser(description="Probe AIVideoChat core endpoints.")
    parser.add_argument("--json", action="store_true", help="Output JSON array.")
    parser.add_argument("--timeout", type=int, default=12, help="Per-URL timeout in seconds.")
    args = parser.parse_args()

    results = [probe_url(label, url, timeout=args.timeout) for label, url in CORE_PAGES]
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            flag = "OK" if r["ok"] else "FAIL"
            print(f"[{flag}] {r['status']} | {r['latency_ms']:>6.1f} ms | noindex={r['noindex']} | {r['url']} | {r['title']}")
    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
