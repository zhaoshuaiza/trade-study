# -*- coding: utf-8 -*-
"""短区间探测：全收益 / 债基指数在中证官网是否有数据（避免全量超时）。"""
import urllib.request, json

UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
BASE = 'https://www.csindex.com.cn/csindex-home/perf/index-perf'

CASES = [
    ('H00300', '20250101', '20261231', '沪深300全收益'),
    ('H11023', '20250101', '20261231', '中证债券型基金'),
    ('930610', '20250101', '20261231', '中证普通债基'),
    ('H11023', '20100101', '20101231', '中证债券型基金(2010)'),
    ('930610', '20150101', '20151231', '中证普通债基(2015)'),
]

def fetch(code, s, e):
    url = f"{BASE}?indexCode={code}&startDate={s}&endDate={e}"
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode('utf-8'))

for code, s, e, label in CASES:
    try:
        d = fetch(code, s, e)
        data = d.get('data') or []
        if not data:
            print(f"[缺] {code} {label} {s}-{e}: 无记录 code={d.get('code')}")
            continue
        print(f"[OK] {code} {label} {s}-{e}: 条数={len(data)} "
              f"末={data[-1]['tradeDate']} close={data[-1]['close']}")
    except Exception as ex:
        print(f"[错] {code} {label}: {type(ex).__name__} {ex}")
