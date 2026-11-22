# -*- coding: utf-8 -*-
"""深度精读进度追踪：查询待办 / 打勾完成 / 统计。

用法:
  python _deepread_progress.py list [N]       # 列出前N个待办(默认20)
  python _deepread_progress.py done <编号>     # 标记某编号精读页完成
  python _deepread_progress.py stat            # 统计
"""
import json, sys, io, os, re

LEDGER = 'books/_FULL_DEEPREAD_PIPELINE.md'
STATE = 'raw/distilled/_deepread_done.json'

def load():
    rows = json.load(open('raw/distilled/_full_deepread_manifest.json', encoding='utf-8'))
    done = set()
    if os.path.exists(STATE):
        done = set(json.load(open(STATE, encoding='utf-8')))
    return rows, done

def deepname(r):
    s = re.sub(r'[\\/:*?"<>|（）()【】\[\]，,、：:\s]', '', r['name'])
    return (str(r['n']) + s)[:30]

def main():
    rows, done = load()
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'stat'
    if cmd == 'list':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 20
        todo = [r for r in rows if str(r['n']) not in done]
        for r in todo[:n]:
            print('%s\t%s\t%s\t%s\t%s' % (r['n'], r['name'][:28], r['file'], r['slug'], deepname(r)))
        print('# 剩余 %d 本' % len(todo))
    elif cmd == 'done':
        num = str(sys.argv[2])
        done.add(num)
        with io.open(STATE, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(sorted(done, key=lambda x: int(x) if x.isdigit() else 0), f, ensure_ascii=False)
        print('marked done', num, '| total done', len(done))
    elif cmd == 'stat':
        skip = sum(1 for r in rows if r['status'] == 'DONE_DIST')
        print('总%d | 已有dist跳过六阶段(仅补精读页): %d' % (len(rows), skip))
        print('精读页已打勾:', len(done))
        print('剩余:', len(rows) - len(done))
    elif cmd == 'pending-with-page':
        # 精读页文件已落盘但未打勾的（补打勾用）
        for r in rows:
            if str(r['n']) not in done and os.path.exists('wiki/deep-read/%s.md' % deepname(r)):
                print('PAGE-ONLY', r['n'], deepname(r))

if __name__ == '__main__':
    main()
