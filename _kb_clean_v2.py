# -*- coding: utf-8 -*-
"""对已合并的 股市交易知识库.txt 做切片友好化清理：
1) 目录区（85+ 条书名各占一段，被平台切成 3-28 字符碎片）压成一段「收录书目」
2) 正文里 <45 字符的孤立短段（去井号的小标题、图注残行）与后续段合并，减少碎片
不改变知识点内容，只改分段结构。
"""
import re, os, statistics

SRC = r'E:\doubao\小智知识库\股市交易知识库.txt'
DST = r'E:\doubao\小智知识库\股市交易知识库_v2.txt'

raw = open(SRC, encoding='utf-8').read()
blocks = [b.strip() for b in re.split(r'\n\s*\n', raw)]
blocks = [b for b in blocks if b]

def is_protected(s):
    t = s.strip()
    if t.startswith('【'):
        return True
    if re.match(r'^第[0-9一二三四五六七八九十]+部分', t):
        return True
    return False

# ---------- 1. 目录区处理 ----------
dir_idx = None
for idx, b in enumerate(blocks):
    if b.startswith('【目录】'):
        dir_idx = idx
        break

def is_catalog_block(b):
    """整段只由 「《书名》」「第N部分…」「【目录】」 组成 → 属于目录区"""
    for line in b.split('\n'):
        t = line.strip()
        if not t:
            continue
        if t == '【目录】':
            continue
        if t.startswith('《') and t.endswith('》'):
            continue
        if re.match(r'^第[0-9]+部分', t):
            continue
        return False
    return True

out_blocks = blocks
cat_block = None
part = []
if dir_idx is not None:
    end = dir_idx
    while end < len(blocks) and is_catalog_block(blocks[end]):
        end += 1
    part = blocks[dir_idx:end]

    items = []
    for b in part:
        for line in b.split('\n'):
            line = line.strip()
            if not line or line == '【目录】':
                continue
            items.append(line)

    groups = []
    cur = None
    for it in items:
        if re.match(r'^第[0-9]+部分', it):
            cur = {'head': it, 'books': []}
            groups.append(cur)
        elif it.startswith('《'):
            if cur is None:
                cur = {'head': '其他', 'books': []}
                groups.append(cur)
            cur['books'].append(it)
        else:
            # 非书名非部分标题的零散行，并入当前组尾部
            if cur is not None:
                cur['books'].append(it)

    lines = ['【收录书目】本库收录 85 篇蒸馏笔记，按 9 个部分编排；另附月风《股市投机战法》全书正文。']
    for g in groups:
        body = '、'.join(g['books'])
        lines.append(('%s：%s' % (g['head'], body)) if body else g['head'])
    cat_block = '\n'.join(lines)

    out_blocks = blocks[:dir_idx] + [cat_block] + (blocks[end:] if end else [])

# ---------- 2. 短段合并 ----------
merged = []
i = 0
while i < len(out_blocks):
    b = out_blocks[i]
    if len(b) < 45 and not is_protected(b):
        acc = b
        j = i + 1
        while j < len(out_blocks) and len(acc) < 120 and not is_protected(out_blocks[j]):
            acc = acc + '\n' + out_blocks[j]
            j += 1
        merged.append(acc)
        i = j
    else:
        merged.append(b)
        i += 1

text2 = '\n\n'.join(merged) + '\n'
open(DST, 'w', encoding='utf-8', newline='\n').write(text2)

# ---------- 3. 报告 ----------
def stat(bs, label):
    L = [len(x) for x in bs]
    tiny = sum(1 for x in L if x < 45)
    print('[%s] 段数=%d 字符=%d 行=%d 最短=%d 中位=%d 最长=%d 小于45字符段=%d' % (
        label, len(bs), sum(L), text2.count('\n') if label == 'v2' else raw.count('\n'),
        min(L), int(statistics.median(L)), max(L), tiny))

stat(blocks, '原 v1')
stat(merged, '新 v2')
print('目录区原段数=%d -> 压缩为1段(%d字符)' % (len(part) if dir_idx is not None else 0,
                                       len(cat_block) if cat_block else 0))
print('文件大小: v1=%d B  v2=%d B' % (os.path.getsize(SRC), os.path.getsize(DST)))
print('首行检查:', text2.split('\n')[0][:40])
