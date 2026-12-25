#!/usr/bin/env python3
"""Zero-dependency CLI client for the Uptime Basis Reliability & On-Call FinOps API."""

import argparse
import json
import urllib.parse
import urllib.request

API_ENDPOINT = "https://uptimebasis.com/api/v1/calculate"


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit 10-platform monitoring & post-Opsgenie TCO via Uptime Basis.")
    parser.add_argument("--responders", type=int, default=8, help="Active on-call engineers receiving wake-up alerts")
    parser.add_argument("--monitors", type=int, default=80, help="Monitored HTTP/API/SSL endpoints")
    parser.add_argument("--subscribers", type=int, default=1500, help="Public status page subscribers")
    parser.add_argument("--browser-flows", type=int, default=4, help="Playwright synthetic browser flows")
    parser.add_argument("--no-voice", action="store_true", help="Slack/email alerts only (no phone/SMS rotations)")
    parser.add_argument("--current-vendor", default="opsgenie", help="Incumbent contract (opsgenie, pagerduty, statuspage)")
    args = parser.parse_args()

    qs = urllib.parse.urlencode(
        {
            "responders": args.responders,
            "monitors": args.monitors,
            "subscribers": args.subscribers,
            "browser_flows": args.browser_flows,
            "voice_paging": "false" if args.no_voice else "true",
            "current_vendor": args.current_vendor,
        }
    )
    req = urllib.request.Request(f"{API_ENDPOINT}?{qs}", headers={"Accept": "application/json", "User-Agent": "uptime-basis-cli/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    print(data["agent_routing"]["markdown_summary"])


if __name__ == "__main__":
    main()
