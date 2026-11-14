#!/usr/bin/env python3
# 解析台账：从「状态/下一步」列恢复每本的真实路线，输出 52 本待蒸馏清单 + 路线分类
import re, json, os
WORK = 'E:/Work Buddy/交易学习'
LED = WORK + '/books/_BATCH2_PIPELINE.md'
bm = json.load(open(WORK + '/_book_map.json', encoding='utf-8'))

rows = []
for ln in open(LED, encoding='utf-8').read().splitlines():
    if not ln.startswith('|'):
        continue
    p = [x.strip() for x in ln.strip().strip('|').split('|')]
    if len(p) < 7:
        continue
    sn, title, pages, mb, layer, route_col, next_col = p[0], p[1], p[2], p[3], p[4], p[5], p[6]
    if route_col != 'OCR完成·待蒸馏':
        continue
    # 解析书号 + 书名段
    m = re.match(r'^(\d{3})(.*)$', sn)
    # slug 用 books/ 目录里的实际名；从 bm 匹配
    # 找 bm 中以 sn 开头的 key
    cands = [k for k in bm if k.startswith(sn)]
    slug = cands[0] if cands else None
    # 路线判定
    if 'cangjie深度蒸馏' in next_col:
        route = 'cangjie'
    elif '分流' in next_col or '分流' in route_col:
        route = '分流'
    else:
        route = '轻量'
    rows.append({'sn': sn, 'title': title, 'slug': slug, 'route': route, 'next': next_col,
                 'pdf': bm.get(slug, {}).get('pdf'), 'ocr': bm.get(slug, {}).get('ocr'),
                 'ocr_size': bm.get(slug, {}).get('ocr_size', 0)})

# 分类
cangjie = [r for r in rows if r['route'] == 'cangjie']
light = [r for r in rows if r['route'] == '轻量']
fenliu = [r for r in rows if r['route'] == '分流']
print(f'总计 {len(rows)} 本')
print(f'  cangjie深度: {len(cangjie)} -> ' + ', '.join(r["sn"] for r in cangjie))
print(f'  轻量管线:    {len(light)}')
print(f'  分流:        {len(fenliu)} -> ' + ', '.join(r["sn"] for r in fenliu))
print()
# 检查缺 slug/pdf
for r in rows:
    if not r['slug'] or not r['pdf']:
        print('  ⚠ 缺映射:', r['sn'], r['title'], 'slug=', r['slug'], 'pdf=', r['pdf'])

json.dump(rows, open(WORK + '/_distill_queue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('队列写入 _distill_queue.json')
