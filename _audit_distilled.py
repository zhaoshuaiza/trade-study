#!/usr/bin/env python3
# 全面盘点：wiki/sources 里已存在哪些 batch2 书的 source 页（含并行会话产物）
import re, os, json, glob
WORK = 'E:/Work Buddy/交易学习'
SRC = WORK + '/wiki/sources'
q = json.load(open(WORK + '/_distill_queue.json', encoding='utf-8'))
prog = json.load(open(WORK + '/_distill_progress.json', encoding='utf-8'))

# 收集所有 source 页的 frontmatter 文本（前 25 行）
pages = {}
for f in glob.glob(SRC + '/*.md'):
    bn = os.path.basename(f)
    try:
        head = ''.join(open(f, encoding='utf-8').readlines()[:28])
    except Exception:
        head = ''
    pages[bn] = head

# 对每本书，用 kw（书号+书名段）和书号 匹配 source 页
def match_pages(row):
    sn = row['sn']
    kw = (row['slug'] or sn)
    # 书号后第一段中文（截断到关键词）
    seg = re.match(r'^(\d{3})(.*)', kw)
    segtxt = seg.group(2) if seg else ''
    hits = []
    for bn, head in pages.items():
        # 优先：frontmatter 明确引用该 kw 的 OCR 或 书号 PDF
        if kw in head or (f'{sn}' in head and (segtxt[:4] in head or segtxt[:4] in bn)):
            hits.append(bn)
        elif sn in bn and segtxt[:3] and segtxt[:3] in bn:
            hits.append(bn)
    return hits

print('=== 52 本 source 页覆盖盘点 ===')
covered, uncovered = [], []
for row in q:
    hits = match_pages(row)
    tag = row['route']
    if hits:
        covered.append((row['sn'], row['slug'], tag, hits))
        print(f"[有页] {row['sn']:>3} {tag:<8} {row['slug']}")
        for h in hits:
            print(f"         └─ {h}")
    else:
        uncovered.append(row)
        print(f"[缺页] {row['sn']:>3} {tag:<8} {row['slug']}")

print()
print(f'=== 汇总：有 source 页 {len(covered)} 本 / 缺 {len(uncovered)} 本 ===')
print('缺页书号:', ', '.join(r['sn'] for r in uncovered))
print()
# 11-14 当天新建的 source 页（并行会话 + 本会话）
import datetime
today = []
for f in glob.glob(SRC + '/*.md'):
    m = os.path.getmtime(f)
    d = datetime.datetime.fromtimestamp(m)
    if d.strftime('%Y-%m-%d') == '2026-11-14':
        today.append((d.strftime('%H:%M'), os.path.basename(f)))
print(f'=== 11-14 当天生成/修改的 source 页（{len(today)} 个）===')
for t, bn in sorted(today):
    print(f'  {t}  {bn}')

json.dump({'covered': covered, 'uncovered': [r['sn'] for r in uncovered]},
          open(WORK + '/_audit_result.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
