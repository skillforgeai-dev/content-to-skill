#!/usr/bin/env python3
"""
Health check for deployed API services.

Usage:
    python3 health_check.py <url> [--retries 5] [--interval 10] [--timeout 5]

Checks that the endpoint returns HTTP 200 with a JSON body containing
"status": "healthy". Retries with configurable interval on failure.

Exit codes:
    0 — healthy
    1 — unhealthy after all retries exhausted
"""

import argparse
import json
import sys
import time
import urllib.request
import urllib.error


def check_health(url: str, timeout: int = 5) -> tuple[bool, str]:
    try:
        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status != 200:
                return False, f"HTTP {resp.status}"
            body = json.loads(resp.read().decode())
            if body.get("status") == "healthy":
                return True, f"healthy (version: {body.get('version', 'unknown')})"
            return False, f"unexpected status: {body.get('status', 'missing')}"
    except urllib.error.URLError as e:
        return False, f"connection error: {e.reason}"
    except json.JSONDecodeError:
        return False, "response is not valid JSON"
    except Exception as e:
        return False, str(e)


def main():
    parser = argparse.ArgumentParser(description="API health check with retries")
    parser.add_argument("url", help="Health endpoint URL")
    parser.add_argument("--retries", type=int, default=5, help="Max retry attempts (default: 5)")
    parser.add_argument("--interval", type=int, default=10, help="Seconds between retries (default: 10)")
    parser.add_argument("--timeout", type=int, default=5, help="HTTP timeout per request (default: 5s)")
    args = parser.parse_args()

    for attempt in range(1, args.retries + 1):
        healthy, msg = check_health(args.url, timeout=args.timeout)
        if healthy:
            print(f"PASS [{attempt}/{args.retries}]: {args.url} — {msg}")
            sys.exit(0)
        print(f"FAIL [{attempt}/{args.retries}]: {args.url} — {msg}")
        if attempt < args.retries:
            time.sleep(args.interval)

    print(f"UNHEALTHY: {args.url} failed after {args.retries} attempts")
    sys.exit(1)


if __name__ == "__main__":
    main()
