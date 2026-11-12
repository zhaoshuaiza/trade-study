# -*- coding: utf-8 -*-
"""第三批之后：台账『排队OCR』52 本批量 OCR + 建骨架（文本层预处理）。
- 从 books/_BATCH2_PIPELINE.md 解析 status=='排队OCR' 的书（书号+书名→kw）
- kw 唯一匹配权威目录 PDF；输出 raw/distilled/{kw}-OCR-简体.txt
- OCR 完成后建 books/{slug} 骨架：source.txt(复制) + chunks + lexical.sqlite
- slug = 书号-书名段（避免台账 046 重复书号冲突）
- 断点续跑：OCR 文本已存在(>50KB)则 SKIP；骨架已存在则 SKIP
- 并发 MAXPAR 本 OCR；每本 OCR 后同步建骨架（幂等）
- 日志: raw/distilled/_ocr_batch52_log.txt
用法: python run_ocr_batch52.py   （后台运行，被杀后可重启续跑）
"""
import subprocess, sys, io, os, time, re, shutil

PY = sys.executable
WORK = 'E:/Work Buddy/交易学习'
BASE = WORK + '/raw/distilled'
OCR = WORK + '/ocr_book.py'
SKILL = 'C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts'
LOG = BASE + '/_ocr_batch52_log.txt'
MAXPAR = 2  # 并发 OCR 数（保守，防 RAM 争抢）


def log(m):
    with io.open(LOG, 'a', encoding='utf-8') as f:
        f.write(m + '\n')
    print(m, flush=True)


def parse_queue():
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
            slug = sn + '-' + seg.group(1) if seg else sn
            books.append((sn, kw, slug))
    return books


def build_skeleton(slug, out):
    d = f'{WORK}/books/{slug}'
    os.makedirs(f'{d}/.cangjie/index', exist_ok=True)
    shutil.copyfile(out, f'{d}/source.txt')
    subprocess.run([PY, f'{SKILL}/build_chunks.py', f'{d}/source.txt', '--sidecar', f'{d}/.cangjie'],
                   check=True, capture_output=True)
    subprocess.run([PY, f'{SKILL}/build_index.py', f'{d}/.cangjie/chunks/chunks.jsonl',
                   '--db', f'{d}/.cangjie/index/lexical.sqlite'], check=True, capture_output=True)


def ensure_skeleton(sn, slug, kw):
    out = f'{BASE}/{kw}-OCR-简体.txt'
    if not (os.path.exists(out) and os.path.getsize(out) > 50000):
        log(f'NO-SKEL {sn} {slug} (OCR 未完成)')
        return False
    sd = f'{WORK}/books/{slug}'
    if os.path.exists(f'{sd}/source.txt') and os.path.getsize(f'{sd}/source.txt') > 1000:
        log(f'SKIP-SKEL {sn} {slug}')
        return True
    try:
        build_skeleton(slug, out)
        log(f'DONE-SKEL {sn} {slug}')
        return True
    except Exception as e:
        log(f'FAIL-SKEL {sn} {slug}: {e}')
        return False


def main():
    queue = parse_queue()
    log(f'=== 批量OCR启动 {time.strftime("%Y-%m-%d %H:%M:%S")} 共{len(queue)}本 并发{MAXPAR} ===')
    running = []  # [Popen, sn, kw, slug, t0]
    while queue or running:
        while len(running) < MAXPAR and queue:
            sn, kw, slug = queue.pop(0)
            out = f'{BASE}/{kw}-OCR-简体.txt'
            if os.path.exists(out) and os.path.getsize(out) > 50000:
                log(f'SKIP-OCR {sn} {slug} (已有 {os.path.getsize(out)}B)')
                ensure_skeleton(sn, slug, kw)
                continue
            p = subprocess.Popen([PY, OCR, kw])
            running.append([p, sn, kw, slug, time.time()])
            log(f'START-OCR {sn} {slug} {kw} @ {time.strftime("%H:%M:%S")}')
        for i in range(len(running)):
            p, sn, kw, slug, t0 = running[i]
            if p.poll() is not None:
                out = f'{BASE}/{kw}-OCR-简体.txt'
                ok = os.path.exists(out) and os.path.getsize(out) > 50000
                log(f'{"DONE" if ok else "FAIL"}-OCR {sn} {slug} {kw} {int(time.time()-t0)}s rc={p.returncode}')
                if ok:
                    ensure_skeleton(sn, slug, kw)
                else:
                    try:
                        log((p.stdout + p.stderr)[-1200:] if hasattr(p, 'stdout') else 'no capture')
                    except Exception:
                        pass
                running.pop(i)
                break
        time.sleep(8)
    log('=== 批量OCR结束 ===')


if __name__ == '__main__':
    main()
