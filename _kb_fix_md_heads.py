# -*- coding: utf-8 -*-
"""Markdown 版知识库转纯文本：把 #/##/### 标题与其后首段合并，避免标题单独成为空切片。
用法: python _kb_fix_md_heads.py <输入.md> <输出.txt>
"""
import re
import sys
import pathlib

HEAD = re.compile(r'^#{1,6}\s+(.+)$')
COMMENT = re.compile(r'<!--.*?-->', re.S)


def main(src, dst):
    text = pathlib.Path(src).read_text(encoding='utf-8')
    text = COMMENT.sub('', text)

    blocks = []  # (is_head, text)
    buf = []

    def flush():
        if buf:
            blocks.append((False, ' '.join(x.strip() for x in buf if x.strip()).strip()))
            buf.clear()

    for line in text.split('\n'):
        m = HEAD.match(line.strip())
        if m:
            flush()
            blocks.append((True, m.group(1).strip()))
        elif not line.strip():
            flush()
        else:
            buf.append(line)
    flush()

    # 行内多余空格压一压，但不动中文
    out = []
    i = 0
    merged = 0
    while i < len(blocks):
        is_head, t = blocks[i]
        if is_head or (len(t) <= 45 and not re.search(r'[。！？；]$', t)):
            cluster = [t]
            j = i + 1
            while j < len(blocks) and (blocks[j][0] or (len(blocks[j][1]) <= 45 and not re.search(r'[。！？；]$', blocks[j][1]))):
                cluster.append(blocks[j][1])
                j += 1
            if j < len(blocks):
                out.append('｜'.join(cluster) + '｜' + blocks[j][1])
                merged += len(cluster)
                i = j + 1
            else:
                out.append('｜'.join(cluster))
                merged += len(cluster)
                i = j
        else:
            out.append(t)
            i += 1

    out = [re.sub(r'\s{2,}', ' ', x).strip() for x in out if x.strip()]
    result = '\n\n'.join(out) + '\n'
    pathlib.Path(dst).write_text(result, encoding='utf-8')

    short = sum(1 for x in out if len(x) < 45)
    print(f'段数 {len(out)}｜<45 字符段 {short}｜最长段 {max(len(x) for x in out)}｜并入标题行 {merged}')
    print(f'字符 {len(result)}｜字节 {pathlib.Path(dst).stat().st_size}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
