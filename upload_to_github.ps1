# 将 study 文件夹上传到 GitHub Study_AI 仓库
# 请在 Git Bash 或 已安装 Git 的 PowerShell 中运行此脚本

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$RemoteUrl = "https://github.com/WYHJWM/Study_AI.git"

Write-Host "=== Upload study to GitHub Study_AI ===" -ForegroundColor Cyan

# 1. 初始化或确认 Git
if (-not (Test-Path ".git")) {
    Write-Host "Init git repo..." -ForegroundColor Yellow
    git init
}

# 2. 设置远程（若已存在 origin 则更新地址）
$hasOrigin = git remote 2>$null | Select-String "origin"
if ($hasOrigin) {
    Write-Host "Update remote to Study_AI..." -ForegroundColor Yellow
    git remote set-url origin $RemoteUrl
} else {
    Write-Host "Add remote..." -ForegroundColor Yellow
    git remote add origin $RemoteUrl
}

Write-Host "Remote: $RemoteUrl" -ForegroundColor Gray
git remote -v

# 3. 添加所有文件并提交
Write-Host ""
Write-Host "Add and commit..." -ForegroundColor Yellow
git add .
$status = git status --short
if (-not $status) {
    Write-Host "No changes to commit." -ForegroundColor Gray
    exit 0
}
git commit -m "Upload study: function call demos, docs, scripts"

# 4. 推送到 main
Write-Host ""
Write-Host "Push to GitHub..." -ForegroundColor Yellow
git branch -M main
git push -u origin main

Write-Host ""
Write-Host "Done! Pushed to https://github.com/WYHJWM/Study_AI" -ForegroundColor Green
