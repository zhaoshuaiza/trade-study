#!/usr/bin/env python3
# 生成 batch52 的 slug->PDF 路径映射（供蒸馏子代理写 frontmatter）
import re, os, json
BASE = 'E:/Work Buddy/交易学习'
DIST = BASE + '/raw/distilled'
SRC_DIRS = [
    'E:/笔记Obsidian/电子书',
    'E:/笔记Obsidian/电子书/黑马王子系列',
    'E:/电子书/202061010投资电子书',
    'E:/电子书/202061010投资电子书/01价值投资',
    'E:/电子书/202061010投资电子书/02趋势技术',
    'E:/电子书/202061010投资电子书/03游资超短',
    'E:/电子书/202061010投资电子书/04基金、可转债',
    'E:/电子书/202061010投资电子书/05其他',
    'E:/Work Buddy/电子书/电子书资料每日更新（公众号私信 01 获取）',
    'E:/电子书/电子书资料每日更新（公众号私信 01 获取）',
]

def find_pdf(k):
    hits = []
    for d in SRC_DIRS:
        if not os.path.isdir(d):
            continue
        for root, _, files in os.walk(d):
            for fn in files:
                if k in fn and fn.lower().endswith('.pdf'):
                    hits.append(os.path.join(root, fn))
    seen = set(); uniq = []
    for h in hits:
        bn = os.path.basename(h)
        if bn not in seen:
            seen.add(bn); uniq.append(h)
    hits = uniq
    if not hits:
        return None, 0
    if len(hits) == 1:
        return hits[0], 1
    def stem(fn):
        base = os.path.splitext(os.path.basename(fn))[0]
        base = re.sub(r'[（(][^）)]*[）)]\s*$', '', base)
        base = re.sub(r'\s*\(.*?\)\s*', ' ', base)
        return re.sub(r'[\s_]+', '', base)
    exact = [h for h in hits if stem(h) == re.sub(r'[\s_]+', '', k)]
    return (exact[0] if len(exact) == 1 else None), len(hits)

# 收集所有 batch52 的 OCR 文件（带 书号-书名段 前缀）
books = []
for fn in os.listdir(DIST):
    if fn.endswith('-OCR-简体.txt'):
        slug = fn[:-len('-OCR-简体.txt')]
        # 只取书号开头的（排除旧无前缀名）
        if re.match(r'^\d{3}', slug):
            books.append(slug)
books.sort()

out = {}
for slug in books:
    r, n = find_pdf(slug)
    out[slug] = {'pdf': r, 'pdf_hits': n, 'ocr': f'raw/distilled/{slug}-OCR-简体.txt',
                 'ocr_size': os.path.getsize(os.path.join(DIST, slug+'-OCR-简体.txt')) if os.path.exists(os.path.join(DIST, slug+'-OCR-简体.txt')) else 0}
    print(f'{slug}\t{n}\t{r if r else "!!NOTFOUND"}')

with open(BASE + '/_book_map.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('--- 共', len(books), '本，映射写入 _book_map.json')
