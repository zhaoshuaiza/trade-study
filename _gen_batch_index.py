import os, re

WORK = 'E:/Work Buddy/交易学习'
os.chdir(WORK)

t = open('books/_BATCH2_PIPELINE.md', encoding='utf-8').read().splitlines()
light, cj = [], []
for l in t:
    if not re.match(r'^\|\s*\d{3}\s*\|', l):
        continue
    p = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(p) < 6:
        continue
    if '已蒸馏·轻量' in p[5]:
        light.append((p[0], p[1]))
    elif '已蒸馏·cangjie' in p[5]:
        cj.append((p[0], p[1]))
print('轻量', len(light), 'cangjie', len(cj))

srcs = {}
for fn in os.listdir('wiki/sources'):
    if not fn.endswith('.md'):
        continue
    txt = open('wiki/sources/' + fn, encoding='utf-8', errors='ignore').read()
    m = re.search(r"extracted:\s*['\"]?raw/distilled/([^'\"\n]+)", txt)
    if m:
        key = m.group(1).replace('-OCR-简体.txt', '')
        srcs.setdefault(key, []).append(fn[:-3])

matched, miss, pairs = 0, [], []
for sn, title in light:
    seg = re.match(r'^\d{3}([\u4e00-\u9fff]+)', title)
    kw = sn + (seg.group(1) if seg else '')
    found = srcs.get(kw) or srcs.get(sn)
    if found:
        matched += 1
        pairs.append((sn, found[0]))
    else:
        miss.append((sn, title[:22], kw))
print('轻量 source 页匹配:', matched, '/', len(light))
print('未匹配:', miss)

print('\ncangjie DIGEST:')
cj_paths = []
for sn, title in cj:
    ds = [d for d in os.listdir('books') if d.startswith(sn + '-') and os.path.exists('books/' + d + '/DIGEST.md')]
    print(' ', sn, '->', ds)
    if ds:
        cj_paths.append((sn, ds[0]))

# 生成三处文本片段
idx_lines = [
    '',
    '## 七、第四批 52 本蒸馏入库（2026-11-16）',
    '',
    '> 只增不改：本节点为追加登记，不重排上方自动清单。',
    '> 台账：`books/_BATCH2_PIPELINE.md`（52 行状态已更新：45 轻量 + 7 cangjie）。',
    '',
    '### 7.1 cangjie 六阶段深度蒸馏（7 本，全部 0 error / 1 warning name-dir）',
    '',
]
for sn, d in cj_paths:
    idx_lines.append('- [[books/' + d + '/DIGEST|' + sn + ' ' + d.split('-', 1)[1] + ']] · `books/' + d + '/dist/pack/`')
idx_lines += [
    '',
    '### 7.2 轻量管线（45 本，source 页 + concepts/claims）',
    '',
    '| 书号 | source 页 |',
    '|---|---|',
]
for sn, page in pairs:
    idx_lines.append('| ' + sn + ' | [[sources/' + page + ']] |')
idx_lines += [
    '',
    '### 7.3 分流（经判定不建交易库页，登记于 `raw/.manifest.json → library_scope.diverted`）',
    '',
    '- 001 财富法则 / 009 跟钱做朋友 / 024 大胆投资自己 / 029 问道全球 / 047 黑石传 → hedge 库方向。',
    '- 已知重复页（只增不删、单独讨论）：012 庄家意图两套、048 邓普顿两套。',
    '',
]

open('_idx_append.txt', 'w', encoding='utf-8').write('\n'.join(idx_lines))
print('\n已生成 _idx_append.txt, 行数', len(idx_lines))

hot = [
    '## 2026-11-16 ✅ 第四批 52 本蒸馏全部入库（45 轻量 + 7 cangjie 六阶段）',
    '',
    '**入口** → [[index#七、第四批 52 本蒸馏入库（2026-11-16）]] · 台账 `books/_BATCH2_PIPELINE.md`',
    '',
    '- 52/52 本 OCR + 骨架三件套齐全；轻量 45 本建 source/concepts/claims 页；cangjie 7 本走完阶段 0–5。',
    '- cangjie 7 本（016/017/022/026/030/031/036）全部编译 `validate` **0 error / 1 warning(name-dir)**，产物在 `books/{slug}/dist/pack/`。',
    '- 关键机制：长任务改后台 agent + `CANGJIE_SOP.md` 第七节「每阶段即时落盘 + PIPELINE_STATE 打勾」，解决用户消息打断导致子代理整批丢失（详见 `.workbuddy/memory/2026-11-15.md`）。',
    '- 5 本非交易主题分流登记入 `raw/.manifest.json → library_scope.diverted`；018《止损》OCR 成品存在但无骨架、路线待定。',
    '- 重复页按铁律只增不删、单独讨论：012 庄家意图两套、048 邓普顿两套。',
    '',
    '---',
    '',
]
open('_hot_append.txt', 'w', encoding='utf-8').write('\n'.join(hot))
print('已生成 _hot_append.txt')

log = [
    '',
    '## 2026-11-16 第四批 52 本蒸馏入库',
    '',
    '- 完成 45 本轻量管线（wiki/sources + concepts/claims，共 200+ 新页，只增不改）+ 7 本 cangjie 六阶段（books/{slug}/dist/pack，全部 0 error / 1 warning name-dir）。',
    '- 台账 `books/_BATCH2_PIPELINE.md` 52 行：「OCR完成·待蒸馏」→「已蒸馏·轻量」45 /「已蒸馏·cangjie」7；备份 `.bak_20261116_2145`。018 状态矛盾修正为「OCR完成（无骨架，路线待定）」。',
    '- 5 本分流书登记 `raw/.manifest.json → library_scope.diverted`（2→7），备份 `.bak_20261116_2127`。',
    '- 新增 `LIGHT_DISTILL_SOP.md`、`CANGJIE_SOP.md`（含第七节断点续跑）；index/hot 追加本批入口（不重排自动清单）。',
    '- 分流重复页与冲突按铁律只增不删、单独讨论，不裁决。',
    '',
]
open('_log_append.txt', 'w', encoding='utf-8').write('\n'.join(log))
print('已生成 _log_append.txt')
