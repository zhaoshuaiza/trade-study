# -*- coding: utf-8 -*-
"""探测中证官网 perf 接口：目标指数可得性 + 字段结构。"""
import urllib.request, json

UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
BASE = 'https://www.csindex.com.cn/csindex-home/perf/index-perf'

CODES = ['H00300', 'H11023', '930610', '000300']

def fetch(code):
    url = f"{BASE}?indexCode={code}&startDate=20041231&endDate=20270101"
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode('utf-8'))

for code in CODES:
    try:
        d = fetch(code)
        data = d.get('data') or []
        if not data:
            print(f"[缺] {code}: code={d.get('code')} 无记录")
            continue
        first, last = data[0], data[-1]
        print(f"[OK] {code}: 条数={len(data)} 字段={list(first.keys())}")
        print(f"     首={first}")
        print(f"     末={last}")
    except Exception as e:
        print(f"[错] {code}: {type(e).__name__} {e}")
