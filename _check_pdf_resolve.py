# -*- coding: utf-8 -*-
import re, os
WORK = 'E:/Work Buddy/交易学习'
SRC_DIRS = ['E:/笔记Obsidian/电子书', 'E:/笔记Obsidian/电子书/黑马王子系列',
            'E:/电子书/202061010投资电子书', 'E:/电子书/202061010投资电子书/01价值投资',
            'E:/电子书/202061010投资电子书/02趋势技术', 'E:/电子书/202061010投资电子书/03游资超短',
            'E:/电子书/202061010投资电子书/04基金、可转债', 'E:/电子书/202061010投资电子书/05其他',
            'E:/Work Buddy/电子书/电子书资料每日更新（公众号私信 01 获取）',
            'E:/电子书/电子书资料每日更新（公众号私信 01 获取）']

def find_pdf(k):
    hits = []
    for d in SRC_DIRS:
        if not os.path.isdir(d):
            continue
        for root, _, files in os.walk(d):
            for fn in files:
                if k in fn and fn.lower().endswith('.pdf'):
                    hits.append(os.path.join(root, fn))
    uniq, seen = [], set()
    for h in hits:
        bn = os.path.basename(h)
        if bn not in seen:
            seen.add(bn)
            uniq.append(h)
    hits = uniq
    if not hits:
        return None, 0, 'none'
    if len(hits) == 1:
        return hits[0], 1, 'exact'
    def stem(fn):
        base = os.path.splitext(os.path.basename(fn))[0]
        base = re.sub(r'[（(][^）)]*[）)]\s*$', '', base)
        base = re.sub(r'\s*\(.*?\)\s*', ' ', base)
        return re.sub(r'[\s_]+', '', base)
    exact = [h for h in hits if stem(h) == re.sub(r'[\s_]+', '', k)]
    return (exact[0] if len(exact) == 1 else None), len(hits), ('amb' if not exact else 'multi')

books = []
for ln in open(WORK + '/books/_BATCH2_PIPELINE.md', encoding='utf-8').read().splitlines():
    if not ln.startswith('|'):
        continue
    p = [x.strip() for x in ln.strip().strip('|').split('|')]
    if len(p) < 6:
        continue
    sn, title, status = p[0], p[1], p[5]
    if status == '排队OCR' and re.match(r'^\d{3}$', sn):
        m = re.match(r'^(\d{3})(.*)$', title)
        rest = m.group(2) if m else title
        seg = re.match(r'^([\u4e00-\u9fff]+)', rest)
        kw = sn + (seg.group(1) if seg else '')
        books.append((sn, kw, seg.group(1) if seg else ''))

bad = 0
for sn, kw, seg in books:
    r, n, st = find_pdf(kw)
    if r is None:
        print('!! 解析失败', sn, kw, '状态', st, '候选', n)
        bad += 1
    else:
        print('OK', sn, kw, '->', os.path.basename(r))
print('--- 失败数:', bad, '/ 共', len(books))
