"""Bounded GET-only load probe. Use only against an isolated staging ERP."""

import argparse
import asyncio
import json
import math
import os
import time
from collections import Counter
from urllib.parse import urlsplit

import httpx


def percentile(values, percent):
    ordered = sorted(values)
    return ordered[max(0, math.ceil(len(ordered) * percent / 100) - 1)]


async def benchmark(base_url, path, requests, concurrency):
    headers = {}
    if token := os.getenv("ERP_LOAD_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    if tenant := os.getenv("ERP_LOAD_TENANT"):
        headers["X-Tenant-ID"] = tenant
    results = []
    next_request = iter(range(requests))
    started = time.perf_counter()
    async with httpx.AsyncClient(
        base_url=base_url, headers=headers, timeout=10, follow_redirects=False
    ) as client:

        async def worker():
            for _ in next_request:
                before = time.perf_counter()
                try:
                    response = await client.get(path)
                    code = str(response.status_code)
                except httpx.HTTPError:
                    code = "transport_error"
                results.append((code, (time.perf_counter() - before) * 1000))

        await asyncio.gather(*(worker() for _ in range(concurrency)))
    duration = time.perf_counter() - started
    timings = [ms for _, ms in results]
    successful = [ms for code, ms in results if code.startswith("2")]
    return {
        "requests": len(results),
        "concurrency": concurrency,
        "seconds": round(duration, 3),
        "requests_per_second": round(len(results) / duration, 2),
        "statuses": dict(Counter(code for code, _ in results)),
        "p50_ms": round(percentile(timings, 50), 2),
        "p95_ms": round(percentile(timings, 95), 2),
        "successful_p95_ms": round(percentile(successful, 95), 2)
        if successful
        else None,
        "error_rate": round(1 - len(successful) / len(results), 4),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--path", required=True)
    parser.add_argument("--requests", type=int, default=100)
    parser.add_argument("--concurrency", type=int, default=5)
    parser.add_argument("--confirm-isolated-target", action="store_true")
    args = parser.parse_args()
    parsed = urlsplit(args.base_url)
    if not args.confirm_isolated_target:
        parser.error("An isolated staging target must be explicitly confirmed")
    if (
        parsed.scheme not in {"http", "https"}
        or not parsed.hostname
        or parsed.username
        or parsed.password
    ):
        parser.error("Invalid base URL; do not put credentials in URLs")
    if (
        not args.path.startswith("/")
        or args.path.startswith("//")
        or urlsplit(args.path).netloc
    ):
        parser.error("Path must be a relative API path beginning with a single /")
    if not 1 <= args.requests <= 10000 or not 1 <= args.concurrency <= 100:
        parser.error("Allowed: 1..10000 requests and 1..100 concurrency")
    result = asyncio.run(
        benchmark(args.base_url, args.path, args.requests, args.concurrency)
    )
    print(json.dumps(result, indent=2))
    return 1 if result["error_rate"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
