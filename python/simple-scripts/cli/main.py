#!/usr/bin/env python3
"""
Nabz Search CLI Tool

Usage:
    python3 nabz_search.py search "your query"
    python3 nabz_search.py scrape https://example.com
    python3 nabz_search.py map https://example.com
    python3 nabz_search.py extract https://example.com "Extract title and description"
"""

import sys
import requests

API_BASE = "https://developer.nabzclan.vip/api/nabzsearch"
API_TOKEN = "YOUR_TOKEN"  # Replace with your token find here https://developer.nabzclan.vip/dashboard/tokens


HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}


def search(query, limit=5):
    res = requests.get(
        f"{API_BASE}/search",
        headers=HEADERS,
        params={"query": query, "limit": limit}
    )
    data = res.json()
    for r in data.get("results", []):
        print(f"\n🔗 {r['title']}")
        print(f"{r['url']}")
        print(f"{r['description']}")


def scrape(url):
    res = requests.post(
        f"{API_BASE}/scrape",
        headers=HEADERS,
        json={"url": url, "format": "markdown", "only_main_content": True}
    )
    data = res.json()
    print(data.get("results", {}).get("markdown", "No content"))


def map_site(url):
    res = requests.get(
        f"{API_BASE}/map",
        headers=HEADERS,
        params={"url": url, "limit": 50}
    )
    data = res.json()
    for u in data.get("results", []):
        print(u)


def extract(url, prompt):
    res = requests.post(
        f"{API_BASE}/extract",
        headers=HEADERS,
        json={
            "urls": [url],
            "prompt": prompt
        }
    )
    data = res.json()
    print(data.get("results", {}))


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 nabz_search.py [search|scrape|map|extract] <args>")
        sys.exit(1)

    command = sys.argv[1]

    if command == "search":
        query = sys.argv[2]
        search(query)

    elif command == "scrape":
        url = sys.argv[2]
        scrape(url)

    elif command == "map":
        url = sys.argv[2]
        map_site(url)

    elif command == "extract":
        if len(sys.argv) < 4:
            print("Usage: extract <url> <prompt>")
            sys.exit(1)
        url = sys.argv[2]
        prompt = sys.argv[3]
        extract(url, prompt)

    else:
        print("Unknown command")


if __name__ == "__main__":
    main()
