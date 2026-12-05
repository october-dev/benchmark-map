#!/usr/bin/env python3
"""Optional helper to refresh data/mercor_benchmark_map.json.gz from Mercor's live public pages.

Not called during normal offline runs of benchmark_map.py.
"""
from __future__ import annotations

import json
import re
import tempfile
import urllib.request
from pathlib import Path

from build_snapshot import build

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
BASE = "https://www.mercor.com/research/labor-index/benchmark-map"


def fetch(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        dest.write_bytes(r.read())


def main() -> int:
    out_dir = Path(__file__).resolve().parent.parent / "data"
    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        map_html = td / "map.html"
        bench_html = td / "bench.html"
        meth_html = td / "meth.html"
        tasks_json = td / "tasks.json"

        fetch(f"{BASE}/", map_html)
        fetch(f"{BASE}/benchmarks/", bench_html)
        fetch(f"{BASE}/methodology/", meth_html)

        m = re.search(r'<script[^>]*id="__NEXT_DATA__"[^>]*>(.*?)</script>', map_html.read_text("utf-8"), re.S)
        if not m:
            raise RuntimeError("Could not locate __NEXT_DATA__ on Mercor benchmark-map page")
        task_url = json.loads(m.group(1))["props"]["pageProps"]["taskDetailUrl"]
        fetch(task_url, tasks_json)
        build(map_html, bench_html, meth_html, tasks_json, out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
