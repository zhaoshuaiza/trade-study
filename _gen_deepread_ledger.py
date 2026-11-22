# -*- coding: utf-8 -*-
"""生成全库深度精读总台账。"""
import json, io, re

rows = json.load(open('raw/distilled/_full_deepread_manifest.json', encoding='utf-8'))

def deepname(r):
    s = re.sub(r'[\\/:*?"<>|（）()【】\[\]，,、：:\s]', '', r['name'])
    return (str(r['n']) + s)[:30]

out = []
out.append('# 全库六阶段深度精读 · 总进度台账（158 本）\n')
out.append('> 用户 2026-11-22 拍板「新增精读页，仓颉六阶段深度 全部书精读」。规格 `_FULL_DEEPREAD_SPEC.md`。')
out.append('> 断点依据：每本 `books/{slug}/PIPELINE_STATE.md` + 本表状态列。每阶段落盘、只增不改、不覆盖既有。\n')
out.append('## 状态说明\n')
out.append('- `SKIP-DIST`：已有完整六阶段 dist（19 本），本轮只补 `wiki/deep-read/` 精读页。')
out.append('- `TODO`：需跑完整六阶段 + 精读页。')
out.append('- `DONE`：精读页已落盘且验收通过。\n')
out.append('| # | 书名 | 全文 | 六阶段目录 | 精读页 | 状态 |')
out.append('|---|---|---|---|---|---|')
for r in rows:
    st = 'SKIP-DIST' if r['status'] == 'DONE_DIST' else 'TODO'
    out.append('| %s | %s | `%s` | `%s` | `wiki/deep-read/%s.md` | %s |' % (
        r['n'], r['name'][:28], r['file'][:40], r['slug'], deepname(r), st))

with io.open('books/_FULL_DEEPREAD_PIPELINE.md', 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')

print('写入台账', len(rows), '行')
print('TODO', sum(1 for r in rows if r['status'] != 'DONE_DIST'),
      'SKIP-DIST', sum(1 for r in rows if r['status'] == 'DONE_DIST'))
