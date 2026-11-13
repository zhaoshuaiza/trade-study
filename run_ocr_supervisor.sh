#!/bin/bash
# OCR 批量 supervisor：批量脚本异常退出自动续跑；全部完成才退出。
cd "E:/Work Buddy/交易学习"
LOG="raw/distilled/_ocr_batch52_log.txt"
PY="E:/Python310/python.exe"
for i in $(seq 1 50); do
  echo ">>> SUPERVISOR 第 $i 次拉起 run_ocr_batch52.py @ $(date '+%Y-%m-%d %H:%M:%S')" >> "$LOG"
  "$PY" run_ocr_batch52.py >> "$LOG" 2>&1
  rc=$?
  echo ">>> run_ocr_batch52.py 退出 rc=$rc @ $(date '+%Y-%m-%d %H:%M:%S')" >> "$LOG"
  if grep -q "=== 批量OCR结束 ===" "$LOG"; then
    echo ">>> 全部完成，supervisor 退出" >> "$LOG"
    break
  fi
  echo ">>> 疑似中断，5s 后自动续跑" >> "$LOG"
  sleep 5
done
