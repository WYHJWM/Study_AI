# 让 Cursor 连接你的 Git 仓库（仓库里已有代码）

## 方案一：克隆仓库，用 Cursor 打开（推荐）

你的远程仓库已有代码，建议直接克隆一份，然后用 Cursor 打开该文件夹。

### 步骤

1. **打开 Git Bash 或 CMD**（在电脑上，不要用 Cursor 里的终端）

2. **选一个目录并克隆**，例如克隆到 `C:\PycharmProject\AKulaku` 下：
   ```bash
   cd c:\PycharmProject\AKulaku
   git clone https://github.com/WYHJWM/ai_agent.git
   ```
   会得到文件夹：`c:\PycharmProject\AKulaku\ai_agent`

3. **用 Cursor 打开这个文件夹**
   - Cursor 菜单：**文件 (File)** → **打开文件夹 (Open Folder)**
   - 选择：`c:\PycharmProject\AKulaku\ai_agent`
   - 确定

4. **连接完成**
   - 左侧点 **源代码管理（分支图标）** 即可看到 Git 状态
   - 可以提交、推送、拉取、查看历史

---

## 方案二：当前 study 文件夹想和远程仓库同步

如果你希望**当前** `study` 文件夹就对应 `ai_agent` 仓库（把远程代码拉下来或和本地合并）：

1. 在 **Git Bash** 里执行：
   ```bash
   cd c:\PycharmProject\AKulaku\study
   git init
   git remote add origin https://github.com/WYHJWM/ai_agent.git
   git fetch origin
   git branch -M main
   git reset --hard origin/main
   ```
   （注意：`reset --hard` 会用远程代码覆盖本地，当前 study 里未提交的内容会丢失，如有重要文件请先备份。）

2. 然后在 Cursor 里 **文件 → 打开文件夹**，选择 `c:\PycharmProject\AKulaku\study`。

这样 Cursor 打开的也是 Git 仓库，就会自动“连接” Git。

---

## 总结

| 需求 | 做法 |
|------|------|
| 用仓库里的代码在 Cursor 里开发 | 克隆到新文件夹 → Cursor 打开该文件夹 |
| 让当前 study 变成和远程一致 | 在 study 里 init + remote + fetch + reset |

**Cursor 连接 Git 的本质**：用 Cursor 打开的文件夹本身是一个 Git 仓库（含 `.git`），Cursor 就会识别并显示源代码管理。
