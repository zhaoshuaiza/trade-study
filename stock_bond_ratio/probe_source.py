# -*- coding: utf-8 -*-
"""探测东财 K 线接口能否取到目标指数（全收益 / 债基指数）。"""
import urllib.request, json, sys

UA = {'User-Agent': 'Mozilla/5.0'}
HOST = 'https://push2his.eastmoney.com/api/qt/stock/kline/get'

CANDIDATES = [
    ('1.H00300', '沪深300全收益(沪)'),
    ('0.H00300', '沪深300全收益(深)'),
    ('1.H11023', '中证债券型基金指数(沪)'),
    ('0.H11023', '中证债券型基金指数(深)'),
    ('1.930610', '中证普通债基指数(沪)'),
    ('0.930610', '中证普通债基指数(深)'),
    ('1.000300', '沪深300价格指数(对照)'),
]

def fetch(secid):
    url = (f"{HOST}?secid={secid}&fields1=f1,f2,f3,f4,f5"
           f"&fields2=f51,f52,f53,f54,f55,f56&klt=101&fqt=0"
           f"&beg=19900101&end=20500101&lmt=5")
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.loads(r.read().decode('utf-8'))

for secid, label in CANDIDATES:
    try:
        d = fetch(secid)
        data = d.get('data')
        if not data or not data.get('klines'):
            print(f"[缺] {secid:12s} {label}: 无数据")
            continue
        kl = data['klines']
        first = kl[0].split(',')
        last = kl[-1].split(',')
        print(f"[OK] {secid:12s} {label}: name={data.get('name')} "
              f"条数(近5)={len(kl)} 首={first[0]} 收={first[2]} 末={last[0]} 收={last[2]}")
    except Exception as e:
        print(f"[错] {secid:12s} {label}: {type(e).__name__} {e}")
