# 股债累计收益比 · 定时增量更新包装
# 用法：右键“使用 PowerShell 运行”，或由计划任务调用本脚本。
# 只做增量：拉取尾部缺失交易日，更新 ratio_light.json / ratio_report.json / ratio_series.json。

$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Definition
$py   = 'E:\Python310\python.exe'
$log  = Join-Path $here 'raw\update.log'

$ts = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
Add-Content -LiteralPath $log -Encoding UTF8 -Value "[$ts] update start"

Push-Location $here
try {
    & $py (Join-Path $here 'stock_bond_ratio.py')
    $code = $LASTEXITCODE
    $ts2 = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
    if ($code -eq 0) {
        Add-Content -LiteralPath $log -Encoding UTF8 -Value "[$ts2] update ok"
    } else {
        Add-Content -LiteralPath $log -Encoding UTF8 -Value "[$ts2] update exit=$code"
    }
    exit $code
} finally {
    Pop-Location
}
