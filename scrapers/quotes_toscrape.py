#!/usr/bin/env python3
"""抓取 quotes.toscrape.com 首页名言，用于任务一本地闭环测试。"""

import json
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "proxy.json"
TARGET_URL = "https://quotes.toscrape.com/"


def load_proxy_config() -> dict:
    with CONFIG_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def build_proxies(config: dict) -> dict | None:
    if not config.get("enabled"):
        return None
    return {"http": config["http"], "https": config["https"]}


def fetch_quotes(url: str, proxies: dict | None) -> list[str]:
    response = requests.get(url, proxies=proxies, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    quotes = [span.get_text(strip=True) for span in soup.select("span.text")]
    if not quotes:
        raise ValueError("页面解析成功但未找到任何 quote，可能选择器已失效")
    return quotes


def main() -> int:
    print(f"[INFO] target={TARGET_URL}")
    config = load_proxy_config()
    proxies = build_proxies(config)
    print(f"[INFO] proxy_enabled={config.get('enabled')} proxy={proxies}")

    try:
        quotes = fetch_quotes(TARGET_URL, proxies)
    except requests.exceptions.ProxyError as exc:
        print(f"[ERROR] type=PROXY_ERROR detail={exc}", file=sys.stderr)
        return 1
    except requests.exceptions.ConnectionError as exc:
        print(f"[ERROR] type=CONNECTION_ERROR detail={exc}", file=sys.stderr)
        return 1
    except requests.exceptions.HTTPError as exc:
        print(f"[ERROR] type=HTTP_ERROR detail={exc}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"[ERROR] type=CODE_ERROR detail={exc}", file=sys.stderr)
        return 1

    print(f"[INFO] fetched_quotes={len(quotes)}")
    for i, quote in enumerate(quotes[:3], start=1):
        print(f"[INFO] sample_{i}={quote!r}")
    print("[SUCCESS] scrape completed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
