# -*- coding: utf-8 -*-
"""剩余 OCR：043/051/063 三本 + 018 建骨架。断点续跑，后台运行。
OCR: ocr_book.py <kw> -> raw/distilled/{kw}-OCR-简体.txt
骨架: books/{slug}/source.txt + chunks + lexical.sqlite
日志: raw/distilled/_ocr_remaining_log.txt
"""
import subprocess, sys, io, os, shutil

PY = sys.executable
WORK = 'E:/Work Buddy/交易学习'
BASE = WORK + '/raw/distilled'
OCR = WORK + '/ocr_book.py'
SKILL = 'C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts'
LOG = BASE + '/_ocr_remaining_log.txt'

# (sn, kw, slug)
BOOKS = [
    ('043', '股市波浪派手册', '043-股市波浪派手册'),
    ('051', '亚当理论', '051-亚当理论'),
    ('063', 'MACD指标精讲', '063-MACD指标精讲'),
]


def log(m):
    with io.open(LOG, 'a', encoding='utf-8') as f:
        f.write(m + '\n')
    print(m, flush=True)


def build_skeleton(slug, src):
    d = f'{WORK}/books/{slug}'
    os.makedirs(f'{d}/.cangjie/index', exist_ok=True)
    shutil.copyfile(src, f'{d}/source.txt')
    subprocess.run([PY, f'{SKILL}/build_chunks.py', f'{d}/source.txt', '--sidecar', f'{d}/.cangjie'],
                   check=True, capture_output=True)
    subprocess.run([PY, f'{SKILL}/build_index.py', f'{d}/.cangjie/chunks/chunks.jsonl',
                    '--db', f'{d}/.cangjie/index/lexical.sqlite'], check=True, capture_output=True)


def main():
    log(f'=== 剩余OCR启动 {__import__("datetime").datetime.now():%m-%d %H:%M:%S} ===')
    for sn, kw, slug in BOOKS:
        out = f'{BASE}/{kw}-OCR-简体.txt'
        try:
            if not (os.path.exists(out) and os.path.getsize(out) > 50000):
                log(f'START-OCR {sn} {kw}')
                r = subprocess.run([PY, OCR, kw], capture_output=True, text=True)
                log(f'END-OCR {sn} rc={r.returncode} size={os.path.getsize(out) if os.path.exists(out) else 0}')
                if r.returncode != 0:
                    log(f'  stderr: {r.stderr[-500:]}')
            else:
                log(f'SKIP-OCR {sn} (已存在 {os.path.getsize(out)}B)')
            sd = f'{WORK}/books/{slug}'
            if os.path.exists(out) and os.path.getsize(out) > 50000:
                if not (os.path.exists(f'{sd}/source.txt') and os.path.getsize(f'{sd}/source.txt') > 1000):
                    build_skeleton(slug, out)
                    log(f'DONE-SKEL {sn} {slug}')
                else:
                    log(f'SKIP-SKEL {sn} {slug}')
        except Exception as e:
            log(f'FAIL {sn} {type(e).__name__}: {e}')

    # 018 建骨架（OCR 已存在，无书号前缀）
    src18 = BASE + '/止损 如何克服贪婪和恐惧-OCR-简体.txt'
    sd18 = f'{WORK}/books/018-止损'
    try:
        if os.path.exists(src18) and not (os.path.exists(f'{sd18}/source.txt') and os.path.getsize(f'{sd18}/source.txt') > 1000):
            build_skeleton('018-止损', src18)
            log(f'DONE-SKEL 018 (止损)')
        else:
            log(f'SKIP-SKEL 018 (已存在或无源)')
    except Exception as e:
        log(f'FAIL 018 {type(e).__name__}: {e}')
    log('=== 剩余OCR结束 ===')


if __name__ == '__main__':
    main()
