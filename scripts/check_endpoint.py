#!/usr/bin/env python3
"""Zero-dependency Base URL & API endpoint diagnostic tool for Codex / Claude Code / Cursor.

Usage:
  python scripts/check_endpoint.py --base-url https://api.zorixai.cn/v1 --protocol openai
  python scripts/check_endpoint.py --base-url https://zorixai.cn --protocol anthropic
  python scripts/check_endpoint.py --base-url https://api.zorixai.cn/v1 --api-key sk-... --model deepseek-v4.1-flash
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request


def normalize_url(base_url: str, protocol: str) -> tuple[str, list[str]]:
    warnings = []
    u = base_url.strip().rstrip("/")
    if protocol == "anthropic":
        if u.endswith("/v1") or u.endswith("/v1/messages"):
            warnings.append(
                "Anthropic/Claude Code clients append /v1/messages automatically; remove trailing /v1 to avoid /v1/v1 404."
            )
            u = u.removesuffix("/messages").removesuffix("/v1")
        target = f"{u}/v1/messages"
    elif protocol == "responses":
        if not u.endswith("/v1"):
            warnings.append("OpenAI Responses clients (Codex CLI) typically expect base_url ending in /v1.")
            target = f"{u}/v1/responses"
        else:
            target = f"{u}/responses"
    else:
        if "/v1/v1" in u:
            warnings.append("Detected duplicate /v1/v1 in base_url.")
        target = f"{u}/chat/completions" if u.endswith("/v1") else f"{u}/v1/chat/completions"
    return target, warnings


def probe_http(url: str, headers: dict, payload: dict | None = None, timeout: int = 12) -> tuple[int, float, str]:
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=body, headers=headers, method="POST" if payload is not None else "GET")
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, round((time.time() - t0) * 1000, 1), resp.read().decode("utf-8", "replace")[:240]
    except urllib.error.HTTPError as e:
        return e.code, round((time.time() - t0) * 1000, 1), e.read().decode("utf-8", "replace")[:240]
    except Exception as e:
        return -1, round((time.time() - t0) * 1000, 1), str(e)


def main() -> int:
    ap = argparse.ArgumentParser(description="Check AI API Base URL, protocol path, and optional API key.")
    ap.add_argument("--base-url", default="https://api.zorixai.cn/v1", help="Base URL to verify")
    ap.add_argument("--protocol", choices=["openai", "responses", "anthropic"], default="openai")
    ap.add_argument("--api-key", default=os.environ.get("ZORIX_API_KEY", ""), help="Optional API key for live auth test")
    ap.add_argument("--model", default="deepseek-v4.1-flash", help="Model ID for live test")
    args = ap.parse_args()

    target, warnings = normalize_url(args.base_url, args.protocol)
    print(f"Protocol   : {args.protocol}")
    print(f"Base URL   : {args.base_url}")
    print(f"Target URL : {target}")
    for w in warnings:
        print(f"WARNING    : {w}")

    # 1. Check reachability (GET root or /v1/models)
    root = args.base_url.split("/v1")[0].rstrip("/")
    st, ms, _ = probe_http(root, {"User-Agent": "codex-cli-starter-kit/check_endpoint"})
    print(f"Origin ping: HTTP {st} ({ms} ms)")

    if not args.api_key:
        print("Auth test  : skipped (pass --api-key or set ZORIX_API_KEY to run a live completion check)")
        return 0 if st in (200, 301, 302, 401, 403) else 1

    if args.protocol == "anthropic":
        hdrs = {"x-api-key": args.api_key, "anthropic-version": "2023-06-01", "Content-Type": "application/json"}
        payload = {"model": args.model, "max_tokens": 16, "messages": [{"role": "user", "content": "ping"}]}
    elif args.protocol == "responses":
        hdrs = {"Authorization": f"Bearer {args.api_key}", "Content-Type": "application/json"}
        payload = {"model": args.model, "input": "ping", "max_output_tokens": 16}
    else:
        hdrs = {"Authorization": f"Bearer {args.api_key}", "Content-Type": "application/json"}
        payload = {"model": args.model, "max_tokens": 16, "messages": [{"role": "user", "content": "ping"}]}

    st2, ms2, body = probe_http(target, hdrs, payload)
    print(f"Live test  : HTTP {st2} ({ms2} ms)")
    if st2 == 200:
        print("Result     : OK")
        return 0
    hints = {
        401: "401 Unauthorized -> check API key whitespace, disabled status, or zero token quota.",
        403: "403 Forbidden -> model does not match this API key's routing group.",
        404: "404 Not Found -> verify whether your client already appends /v1 (avoid /v1/v1).",
        429: "429 Rate Limit -> retry with exponential backoff or switch routing group.",
    }
    if st2 in hints:
        print(f"Hint       : {hints[st2]}")
    print(f"Body       : {body}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
