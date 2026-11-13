# -*- coding: utf-8 -*-
import re, os
WORK = 'E:/Work Buddy/交易学习'
BASE = WORK + '/raw/distilled'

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
        slug = sn + '-' + (seg.group(1) if seg else sn)
        books.append((sn, kw, slug))

done, partial, todo = [], [], []
for sn, kw, slug in books:
    out = f'{BASE}/{kw}-OCR-简体.txt'
    skel = f'{WORK}/books/{slug}/source.txt'
    ocr_ok = os.path.exists(out) and os.path.getsize(out) > 50000
    skel_ok = os.path.exists(skel) and os.path.getsize(skel) > 1000
    if ocr_ok and skel_ok:
        done.append(sn)
    elif ocr_ok or os.path.isdir(f'{BASE}/shards_{kw}'):
        partial.append(sn)
    else:
        todo.append(sn)

print(f'总数: {len(books)}  完成: {len(done)}  半成品: {len(partial)}  未开始: {len(todo)}')
print('完成:', ','.join(done))
print('半成品:', ','.join(partial))
print('未开始:', ','.join(todo))
