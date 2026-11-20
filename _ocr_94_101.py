# -*- coding: utf-8 -*-
"""094-101 台账外新书：4本需OCR串行 + 4本有文字层直抽。断点续跑。"""
import subprocess, sys, os, io, glob, time
PY = sys.executable
WORK = 'E:/Work Buddy/交易学习'
BASE = WORK + '/raw/distilled'
OCR = WORK + '/ocr_book.py'
LOG = BASE + '/_ocr_94_101_log.txt'
SRC = 'E:/电子书/电子书资料每日更新（公众号私信 01 获取）'
SKILL = 'C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts'

OCR_BOOKS = [
    ('095', '095聪明的交易者', '095-聪明的交易者'),
    ('097', '097股票资金流向分析', '097-股票资金流向分析'),
    ('098', '098选股决定盈亏', '098-选股决定盈亏'),
    ('099', '099聚沙成塔', '099-聚沙成塔T0'),
]
DIRECT = [
    ('094', '094风险与好的决策.pdf'),
    ('096', '096高胜算操盘：成功交易员完全教程.pdf'),
    ('100', '0100股市交易心理学投资中的人性弱点 (【美】乔治·查尔斯·塞尔登).pdf'),
    ('101', '0101即将出现的交易机会(Trades About to Happen) (大卫·维斯).pdf'),
]

def log(m):
    line = f'{time.strftime("%m-%d %H:%M:%S")} {m}'
    with io.open(LOG,'a',encoding='utf-8') as f: f.write(line+'\n')
    print(line, flush=True)

def build_skeleton(slug, src):
    d = f'{WORK}/books/{slug}'
    os.makedirs(f'{d}/.cangjie/index', exist_ok=True)
    if not (os.path.exists(f'{d}/source.txt') and os.path.getsize(f'{d}/source.txt')>1000):
        import shutil; shutil.copyfile(src, f'{d}/source.txt')
    subprocess.run([PY, f'{SKILL}/build_chunks.py', f'{d}/source.txt', '--sidecar', f'{d}/.cangjie'], check=True, capture_output=True)
    subprocess.run([PY, f'{SKILL}/build_index.py', f'{d}/.cangjie/chunks/chunks.jsonl', '--db', f'{d}/.cangjie/index/lexical.sqlite'], check=True, capture_output=True)

def direct_extract(sn, fn):
    out = f'{BASE}/{sn}{fn[:-4]}-全文.txt'
    if os.path.exists(out) and os.path.getsize(out)>50000:
        log(f'SKIP-DIRECT {sn} ({os.path.getsize(out)}B)'); return out
    import pymupdf
    p = os.path.join(SRC, fn)
    if not os.path.exists(p):
        log(f'MISS-PDF {sn} {fn}'); return None
    doc = pymupdf.open(p)
    parts=[]
    for i in range(doc.page_count):
        parts.append(f'\n=== 第{i+1}页 ===\n{doc[i].get_text()}')
    npages=doc.page_count; doc.close()
    txt=''.join(parts)
    with io.open(out,'w',encoding='utf-8') as f: f.write(txt)
    log(f'DONE-DIRECT {sn} {npages}页 {len(txt)}字 {os.path.basename(out)}')
    return out

def main():
    log('=== 094-101 启动 ===')
    # 直抽4本
    for sn,fn in DIRECT:
        try: direct_extract(sn,fn)
        except Exception as e: log(f'FAIL-DIRECT {sn} {type(e).__name__}: {e}')
    # OCR 4本
    for sn,kw,slug in OCR_BOOKS:
        out=f'{BASE}/{kw}-OCR-简体.txt'
        try:
            if not (os.path.exists(out) and os.path.getsize(out)>50000):
                log(f'START-OCR {sn} {kw}')
                r=subprocess.run([PY,OCR,kw],capture_output=True,text=True,encoding='utf-8',errors='replace')
                log(f'END-OCR {sn} rc={r.returncode} size={os.path.getsize(out) if os.path.exists(out) else 0}')
                if r.returncode!=0: log(f'  stderr: {(r.stderr or "")[-400:]}')
            else: log(f'SKIP-OCR {sn} ({os.path.getsize(out)}B)')
            if os.path.exists(out) and os.path.getsize(out)>50000:
                sd=f'{WORK}/books/{slug}'
                if not (os.path.exists(f'{sd}/source.txt') and os.path.getsize(f'{sd}/source.txt')>1000):
                    build_skeleton(slug,out); log(f'DONE-SKEL {sn} {slug}')
                else: log(f'SKIP-SKEL {sn}')
        except Exception as e: log(f'FAIL {sn} {type(e).__name__}: {e}')
    log('=== 094-101 结束 ===')

if __name__=='__main__': main()
