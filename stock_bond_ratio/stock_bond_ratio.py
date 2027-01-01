# -*- coding: utf-8 -*-
"""股债累计收益比（H00300 全收益 / H11023 债基指数）—— 大盘估值位置最小看板。

口径（务必先读）：
- 分子：沪深300全收益指数 H00300（分红再投资累计）
- 分母：中证债券型基金指数 H11023（历史长、连续；930610 普通债基 2015 年后断续，仅作对照）
- 比值 R = 股票累计 / 债基累计。两条指数基日不同，**R 的绝对值不能当"碰线=1"用**，
  本脚本一律用 **历史分位** 判断贵贱：R 分位越低 → 股票相对债券越便宜 → 越偏底部区域。

数据源：中证指数官网公开接口（免费、免 token）。首次按年分段拉取并落 CSV 缓存，
之后默认读缓存；加 --refresh 强制重拉。

⚠️ 本脚本只刻画大盘估值大环境，不构成任何买卖建议。
"""
import os, sys, json, time, urllib.request, datetime as dt
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'raw')
os.makedirs(RAW, exist_ok=True)

STOCK_CODE = 'H00300'
STOCK_NAME = '沪深300全收益'
BOND_CODE = 'H11023'
BOND_NAME = '中证债券型基金'
START_YEAR = 2003
NOW = dt.date.today()

UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
PERF = 'https://www.csindex.com.cn/csindex-home/perf/index-perf'

# 视频复盘提到的历次低点窗口（近似，用于对照当时比值落在什么分位）
LOW_WINDOWS = [
    ('2008 全球金融危机底', '2008-09-01', '2008-11-30'),
    ('2012-13 磨底段',       '2012-11-01', '2013-07-31'),
    ('2016 熔断底',          '2016-01-01', '2016-02-29'),
    ('2019 年初底',          '2019-01-01', '2019-01-31'),
    ('2022 震荡底',          '2022-03-01', '2022-10-31'),
]


def _fetch_year(code: str, year: int, retries: int = 3):
    url = (f"{PERF}?indexCode={code}&startDate={year}0101&endDate={year}1231")
    last_exc = None
    for k in range(retries):
        try:
            req = urllib.request.Request(url, headers={
                **UA, 'Referer': 'https://www.csindex.com.cn/', 'Accept': 'application/json'})
            with urllib.request.urlopen(req, timeout=15) as r:
                d = json.loads(r.read().decode('utf-8'))
            rows = []
            for item in (d.get('data') or []):
                close = item.get('close')
                if close is not None:
                    rows.append((item['tradeDate'], float(close)))
            return rows
        except Exception as e:
            last_exc = e
            time.sleep(2.0 * (k + 1))  # 403 限流退避
    raise last_exc


def fetch_full(code: str, refresh: bool = False) -> pd.DataFrame:
    cache = os.path.join(RAW, f'{code}.csv')
    old = pd.DataFrame(columns=['date', 'close'])
    if os.path.exists(cache):
        old = pd.read_csv(cache, parse_dates=['date'])
        if old.empty:
            old = pd.DataFrame(columns=['date', 'close'])

    # 全量：无缓存或 --refresh；增量：有缓存时只补尾部年份，减少请求
    years = list(range(START_YEAR, NOW.year + 1))
    if not refresh and not old.empty:
        tail_year = old['date'].max().year
        years = list(range(tail_year, NOW.year + 1))

    rows = []
    for y in years:
        try:
            rows += _fetch_year(code, y)
        except Exception as e:
            print(f'  [警告] {code} {y} 年拉取失败：{type(e).__name__} {e}')
        time.sleep(0.6)

    new = pd.DataFrame(rows, columns=['date', 'close'])
    if new.empty and old.empty:
        return pd.DataFrame(columns=['date', 'close'])

    if new.empty:
        df = old
    elif old.empty:
        df = new
    else:
        df = pd.concat([old, new], ignore_index=True)
    df['date'] = pd.to_datetime(df['date'], format='%Y%m%d')
    df = df.dropna(subset=['close']).drop_duplicates('date', keep='last')
    df = df.sort_values('date').reset_index(drop=True)
    df.to_csv(cache, index=False)
    return df


def pct_rank(series: pd.Series, value: float) -> float:
    """value 在 series 中的升序分位（0~1）：越小越便宜。"""
    return float((series <= value).mean())


def main():
    refresh = '--refresh' in sys.argv
    print('=' * 64)
    print('股债累计收益比 · 大盘估值位置（最小看板）')
    print('=' * 64)

    print(f'\n拉取 {STOCK_NAME} {STOCK_CODE} ...')
    stock = fetch_full(STOCK_CODE, refresh)
    print(f'  区间 {stock.date.min().date() if not stock.empty else "NA"} ~ '
          f'{stock.date.max().date() if not stock.empty else "NA"}，{len(stock)} 条')
    print(f'拉取 {BOND_NAME} {BOND_CODE} ...')
    bond = fetch_full(BOND_CODE, refresh)
    print(f'  区间 {bond.date.min().date() if not bond.empty else "NA"} ~ '
          f'{bond.date.max().date() if not bond.empty else "NA"}，{len(bond)} 条')

    if stock.empty or bond.empty:
        print('\n✗ 数据源不可用（指数为空）。可能是官网临时限流 403，稍后加 --refresh 重试；')
        print('  详见 ratio_report 同目录 README.md 的「数据源现状」。')
        return

    m = pd.merge(stock, bond, on='date', suffixes=('_s', '_b'))
    m['ratio'] = m['close_s'] / m['close_b']
    m = m.sort_values('date').reset_index(drop=True)

    cur = m.iloc[-1]
    R = float(cur['ratio'])
    rng = lambda y: m[m['date'] >= pd.Timestamp(NOW.year - y, 1, 1)]['ratio']

    def stats(sub: pd.Series):
        if sub.empty:
            return None
        return {
            'pct': pct_rank(sub, R),
            'min': float(sub.min()),
            'min_date': m.loc[sub.idxmin(), 'date'].date().isoformat(),
        }

    full = stats(m['ratio'])
    s10 = stats(rng(10))
    s5 = stats(rng(5))

    def fmt(s, key, scale=100):
        return 'NA' if s is None else f"{s[key]*scale:.1f}"

    print('\n' + '-' * 64)
    print(f"当前比值 R = {R:.4f}   （{cur['date'].date()}）")
    print(f"  全样本分位  {fmt(full,'pct'):>5}%   历史最低 {full['min']:.4f}（{full['min_date']}）")
    print(f"  近10年分位  {fmt(s10,'pct'):>5}%   " +
          (f"区间最低 {s10['min']:.4f}（{s10['min_date']}）" if s10 else '数据不足'))
    print(f"  近 5年分位  {fmt(s5,'pct'):>5}%   " +
          (f"区间最低 {s5['min']:.4f}（{s5['min_date']}）" if s5 else '数据不足'))
    print(f"  距全样本最低点 {(R/full['min']-1)*100:+.1f}%")

    # 历史低点对照
    print('\n' + '-' * 64)
    print('视频历次低点 · 当时比值与分位对照')
    print('-' * 64)
    rows = []
    for label, s, e in LOW_WINDOWS:
        win = m[(m['date'] >= s) & (m['date'] <= e)]
        if win.empty:
            print(f'  {label}: 无重叠数据')
            continue
        i = win['ratio'].idxmin()
        wr = float(m.loc[i, 'ratio'])
        wp = pct_rank(m['ratio'], wr)
        rows.append({
            '低点': label, '日期': m.loc[i, 'date'].date().isoformat(),
            '比值': round(wr, 4), '全样本分位': f'{wp*100:.1f}%',
        })
        print(f"  {label:16s} {m.loc[i,'date'].date()}  R={wr:.4f}  分位 {wp*100:.1f}%")

    # 结论区间
    def zone(p):
        if p <= 0.10:
            return '历史极便宜区（估值底特征）'
        if p <= 0.30:
            return '偏低估区'
        if p <= 0.70:
            return '中性区'
        if p <= 0.90:
            return '偏贵区'
        return '历史偏贵区'

    print('\n' + '-' * 64)
    print(f"判读（全样本分位 {full['pct']*100:.1f}%）：{zone(full['pct'])}")
    print('注：分位低≠马上涨（可能磨底），分位高≠马上跌；仅作大盘大环境参考。')

    # 灯号映射：股债越便宜（分位越低）→ 偏多分越高，对齐现有仓位灯阈值
    pct_main = s10['pct'] if s10 else full['pct']   # 近10年受基日扭曲小，优先
    bull_score = round((1 - pct_main) * 100, 1)
    light_color = 'green' if bull_score >= 70 else ('yellow' if bull_score >= 50 else 'red')

    # 落 JSON + Markdown 报告
    out = {
        'as_of': cur['date'].date().isoformat(),
        'updated_at': dt.datetime.now().isoformat(timespec='seconds'),
        'stock': f'{STOCK_NAME} {STOCK_CODE}',
        'bond': f'{BOND_NAME} {BOND_CODE}',
        'ratio': round(R, 4),
        'pct_full': round(full['pct'], 4),
        'pct_10y': round(s10['pct'], 4) if s10 else None,
        'pct_5y': round(s5['pct'], 4) if s5 else None,
        'pct_main': round(pct_main, 4),
        'bull_score': bull_score,
        'light': light_color,
        'min_full': {'ratio': round(full['min'], 4), 'date': full['min_date']},
        'distance_to_min_pct': round((R / full['min'] - 1) * 100, 1),
        'low_windows': rows,
        'zone': zone(full['pct']),
        'source_ok': True,
    }
    with open(os.path.join(HERE, 'ratio_report.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    # 只读灯号接口（供 TSP 后端桥 / 扩展页读取，schema 保持稳定）
    light = {
        'schema': 'stock-bond-ratio-light/v1',
        'as_of': out['as_of'],
        'updated_at': out['updated_at'],
        'ratio': out['ratio'],
        'pct_main': out['pct_main'],
        'pct_full': out['pct_full'],
        'pct_10y': out['pct_10y'],
        'pct_5y': out['pct_5y'],
        'bull_score': out['bull_score'],
        'light': out['light'],
        'zone': out['zone'],
        'source_ok': True,
        'note': '股债性价比背景灯：便宜→偏多分高；仅作大盘估值背景参考，不触发下单。',
    }
    with open(os.path.join(HERE, 'ratio_light.json'), 'w', encoding='utf-8') as f:
        json.dump(light, f, ensure_ascii=False, indent=2)

    # 比值历史序列（供后续画曲线，可选）
    series = [{'date': d.date().isoformat(), 'ratio': round(float(r), 4)}
              for d, r in zip(m['date'], m['ratio'])]
    with open(os.path.join(HERE, 'ratio_series.json'), 'w', encoding='utf-8') as f:
        json.dump({'as_of': out['as_of'], 'series': series}, f, ensure_ascii=False)

    pct10 = 'NA' if out['pct_10y'] is None else f"{out['pct_10y']*100:.1f}%"
    pct5 = 'NA' if out['pct_5y'] is None else f"{out['pct_5y']*100:.1f}%"
    md = [
        '# 股债累计收益比 · 大盘估值位置',
        '',
        f"- 截止日期：{out['as_of']}",
        f"- 分子：{out['stock']}　分母：{out['bond']}",
        f"- 当前比值 R：**{out['ratio']}**",
        f"- 全样本分位：**{out['pct_full']*100:.1f}%**　近10年：{pct10}　近5年：{pct5}",
        f"- 距历史最低点：{out['distance_to_min_pct']:+.1f}%（最低 {out['min_full']['ratio']}，{out['min_full']['date']}）",
        f"- 判读：**{out['zone']}**",
        '',
        '## 历次低点对照',
        '',
        '| 低点 | 日期 | 比值 | 全样本分位 |',
        '|---|---|---|---|',
    ]
    for r in rows:
        md.append(f"| {r['低点']} | {r['日期']} | {r['比值']} | {r['全样本分位']} |")
    md += ['', '> ⚠️ 仅刻画大盘估值大环境，不构成买卖建议。']
    with open(os.path.join(HERE, 'ratio_report.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(md))

    print(f"\n灯号：{light_color}（偏多分 {bull_score}，主分位 {pct_main*100:.1f}%）")
    print('\n已写出：ratio_report.json / ratio_report.md / ratio_light.json / ratio_series.json（raw 为缓存）')


if __name__ == '__main__':
    main()
