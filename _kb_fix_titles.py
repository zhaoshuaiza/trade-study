# -*- coding: utf-8 -*-
"""把标题行并入其后首段，去掉分隔线，避免标题单独成为一个空切片。
用法: python _kb_fix_titles.py <输入.txt> <输出.txt>
"""
import re
import sys
import pathlib

TITLE_PAT = re.compile(
    r'^(【[^】]{1,24}】'
    r'|[一二三四五六七八九十]+、'
    r'|第[一二三四五六七八九十百]+部分'
    r'|第[一二三四五六七八九十百]+节'
    r'|第[一二三四五六七八九十百]+讲'
    r'|第[0-9]+章'
    r'|铁律\s?\d+｜'
    r'|矛盾\s?\d+｜'
    r'|\d{1,2}、)'
)


def is_title(p):
    return len(p) <= 45 and bool(TITLE_PAT.match(p)) and not re.search(r'[。！？；]$', p)


def main(src, dst):
    text = pathlib.Path(src).read_text(encoding='utf-8')
    lines = [l.rstrip() for l in text.split('\n')]
    lines = [l for l in lines if not re.fullmatch(r'[-=]{3,}', l.strip())]
    paras = [l.strip() for l in lines if l.strip()]

    out = []
    i = 0
    merged_titles = 0
    while i < len(paras):
        p = paras[i]
        if is_title(p):
            cluster = [p]
            j = i + 1
            while j < len(paras) and is_title(paras[j]):
                cluster.append(paras[j])
                j += 1
            if j < len(paras):
                out.append('｜'.join(cluster) + '｜' + paras[j])
                merged_titles += len(cluster)
                i = j + 1
            else:
                out.append('｜'.join(cluster))
                merged_titles += len(cluster)
                i = j
        else:
            out.append(p)
            i += 1

    result = '\n\n'.join(out) + '\n'
    pathlib.Path(dst).write_text(result, encoding='utf-8')

    short = sum(1 for x in out if len(x) < 45)
    longest = max(len(x) for x in out)
    print(f'段数 {len(out)}｜<45 字符段 {short}｜最长段 {longest} 字符｜并入标题 {merged_titles} 条')
    print(f'字符 {len(result)}｜字节 {pathlib.Path(dst).stat().st_size}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
