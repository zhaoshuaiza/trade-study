# -*- coding: utf-8 -*-
"""102-107 台账外新书：5本需OCR串行 + 1本有文字层直抽。断点续跑。
复用 _ocr_94_101.py 模式，修正直抽文件名重复书号前缀的旧 bug。"""
import subprocess, sys, os, io, glob, time
PY = sys.executable
WORK = 'E:/Work Buddy/交易学习'
BASE = WORK + '/raw/distilled'
OCR = WORK + '/ocr_book.py'
LOG = BASE + '/_ocr_102_107_log.txt'
SRC = 'E:/电子书/电子书资料每日更新（公众号私信 01 获取）'
SKILL = 'C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts'

# (编号, OCR关键词, books下的slug)
OCR_BOOKS = [
    ('102', '0102价量入门两星期', '102-价量入门两星期'),
    ('103', '0103螺旋规律', '103-螺旋规律'),
    ('104', '0104先避风险后赚钱', '104-先避风险后赚钱'),
    ('105', '0105挑出穩賺股', '105-挑出稳赚股'),
    ('106', '0106GPT时代的量化交易', '106-GPT时代量化交易'),
]
# (编号, PDF文件名, 输出全文名)  —— 107两副本MD5相同，取无(1)的一份
DIRECT = [
    ('107', '0107价值投资的秘密：小投资者战胜基金经理的长线方法(高清).pdf', '107价值投资的秘密-全文.txt'),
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

def direct_extract(sn, fn, outname):
    out = f'{BASE}/{outname}'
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
    log(f'DONE-DIRECT {sn} {npages}页 {len(txt)}字 {outname}')
    return out

def main():
    log('=== 102-107 启动 ===')
    # 直抽1本
    for sn,fn,outname in DIRECT:
        try: direct_extract(sn,fn,outname)
        except Exception as e: log(f'FAIL-DIRECT {sn} {type(e).__name__}: {e}')
    # OCR 5本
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
    log('=== 102-107 结束 ===')

if __name__=='__main__': main()
