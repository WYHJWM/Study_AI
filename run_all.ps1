# 在终端运行此脚本即可看到三个示例的输出
# 用法：在当前目录执行 .\run_all.ps1

$env:PYTHONIOENCODING = "utf-8"
Set-Location $PSScriptRoot

Write-Host "`n========== 1. 基础示例 ==========`n" -ForegroundColor Cyan
py 01_basic_function_call.py

Write-Host "`n========== 2. 进阶示例 ==========`n" -ForegroundColor Cyan
py 02_advanced_function_call.py

Write-Host "`n========== 3. 实践练习 ==========`n" -ForegroundColor Cyan
py 03_function_call_practice.py

Write-Host "`n全部运行完成。`n" -ForegroundColor Green
