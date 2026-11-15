#!/usr/bin/env python3
# 精确盘点：按 frontmatter 的 extracted / source_file 字段匹配 52 本 OCR
import re, os, json, glob, datetime
WORK = 'E:/Work Buddy/交易学习'
q = json.load(open(WORK + '/_distill_queue.json', encoding='utf-8'))

# 扫描所有 source 页 → 记录其引用的 OCR slug（去 "-OCR-简体.txt"）
page_ocr = {}
for f in glob.glob(WORK + '/wiki/sources/*.md'):
    bn = os.path.basename(f)
    txt = ''.join(open(f, encoding='utf-8').readlines()[:30])
    slugs = set()
    for m in re.finditer(r'raw/distilled/([^\s"\']+?)-OCR-简体\.txt', txt):
        slugs.add(m.group(1))
    # source_file 里的书号（PDF 名以 3 位数字开头）
    sns = set()
    for m in re.finditer(r'[/\\](\d{3})[^/\\]*\.pdf', txt):
        sns.add(m.group(1))
    page_ocr[bn] = {'slugs': slugs, 'sns': sns, 'mtime': os.path.getmtime(f)}

# 每本书的精确匹配
covered = {}
for row in q:
    slug = row['slug'] or row['sn']
    sn = row['sn']
    hits = []
    for bn, info in page_ocr.items():
        if slug in info['slugs']:
            hits.append((bn, 'exact-ocr', info['mtime']))
        elif sn in info['sns'] and any(s.startswith(sn) for s in info['slugs']):
            hits.append((bn, 'sn+pdf', info['mtime']))
    if hits:
        covered[sn] = hits

print('=== 精确覆盖（extracted 字段命中）===')
for sn in sorted(covered):
    for bn, how, mt in covered[sn]:
        t = datetime.datetime.fromtimestamp(mt).strftime('%m-%d %H:%M')
        print(f'  {sn} [{how}] {t}  {bn}')

light_todo = [r for r in q if r['route'] == '轻量' and r['sn'] not in covered and
              not (r['slug'] and r['slug'] in covered)]
cj_todo = [r for r in q if r['route'] == 'cangjie' and r['sn'] not in covered]
print()
print(f'=== 轻量仍缺 {len(light_todo)} 本 ===')
print('  ' + ', '.join(f"{r['sn']}:{r['slug']}" for r in light_todo))
print(f'=== cangjie 仍缺 {len(cj_todo)} 本 ===')
print('  ' + ', '.join(f"{r['sn']}:{r['slug']}" for r in cj_todo))

# 11-14 当天所有新建 wiki 页（评估并行会话规模）
print()
newpages = []
for sub in ['sources', 'concepts', 'claims', 'entities', 'comparisons', 'syntheses', 'questions']:
    for f in glob.glob(f'{WORK}/wiki/{sub}/*.md'):
        d = datetime.datetime.fromtimestamp(os.path.getmtime(f))
        if d.strftime('%Y-%m-%d') == '2026-11-14':
            newpages.append((d.strftime('%H:%M'), sub, os.path.basename(f)))
from collections import Counter
print(f'=== 11-14 当天新建/修改 wiki 页共 {len(newpages)} 个 ===')
print('  按目录:', dict(Counter(s for _, s, _ in newpages)))
hrs = Counter(t[:2] for t, _, _ in newpages)
print('  按小时:', dict(sorted(hrs.items())))

json.dump({'covered': {k: [(b, h) for b, h, _ in v] for k, v in covered.items()},
           'light_todo': [r['slug'] for r in light_todo],
           'cj_todo': [r['slug'] for r in cj_todo]},
          open(WORK + '/_audit_exact_result.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
