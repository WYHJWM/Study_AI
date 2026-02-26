# 连接 Git 仓库脚本
# 使用前请确保已安装 Git: https://git-scm.com/download/win

param(
    [Parameter(Mandatory=$false)]
    [string]$RemoteUrl = "https://github.com/WYHJWM/ai_agent.git"
)

Set-Location $PSScriptRoot

# 1. 若尚未初始化，则初始化 Git
if (-not (Test-Path ".git")) {
    Write-Host "正在初始化 Git 仓库..." -ForegroundColor Cyan
    git init
}

# 2. 检查是否已有 origin 远程
$remotes = git remote 2>$null
if ($remotes -match "origin") {
    Write-Host "已存在 origin，正在更新地址..." -ForegroundColor Yellow
    git remote set-url origin $RemoteUrl
} else {
    Write-Host "正在添加远程仓库 origin..." -ForegroundColor Cyan
    git remote add origin $RemoteUrl
}

# 3. 显示当前远程
Write-Host "`n当前远程仓库：" -ForegroundColor Green
git remote -v

Write-Host "`n连接完成！接下来你可以：" -ForegroundColor Green
Write-Host "  git add ." 
Write-Host "  git commit -m `"Initial commit`""
Write-Host "  git branch -M main"
Write-Host "  git push -u origin main"
