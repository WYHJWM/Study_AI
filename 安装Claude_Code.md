# Claude Code 安装指南（Windows）

Claude Code 是 Anthropic 的命令行编码助手，在终端里用 `claude` 命令与 AI 协作写代码。

---

## 方式一：PowerShell 一键安装（推荐）

1. **以管理员身份打开 PowerShell**（右键开始菜单 → Windows PowerShell（管理员））
2. 执行：
   ```powershell
   irm https://claude.ai/install.ps1 | iex
   ```
3. 按提示完成安装，**关闭并重新打开终端**后可用。

---

## 方式二：WinGet 安装

若已安装 [Windows 程序包管理器 WinGet](https://github.com/microsoft/winget-cli)：

```powershell
winget install Anthropic.ClaudeCode --accept-package-agreements
```

---

## 方式三：npm 安装（需已安装 Node.js 18+）

```bash
npm install -g @anthropic-ai/claude-code
```

---

## 验证安装

打开**新的** PowerShell 或 CMD，执行：

```bash
claude --version
claude doctor
```

若能看到版本号和诊断信息，说明安装成功。

---

## 使用

在项目目录下执行：

```bash
cd c:\PycharmProject\AKulaku\study
claude
```

会进入 Claude Code 对话，可在终端里让 Claude 帮你写代码、改文件等。

---

## 登录 / 认证

首次运行 `claude` 时可能会提示登录：

- 需要 **Claude Pro/Max** 订阅，或通过 **Anthropic Console** 的 API 账单认证
- 按终端里的链接在浏览器中完成登录即可

---

## 官方文档

- 英文：https://code.claude.com/docs  
- 中文设置：https://code.claude.com/docs/zh-CN/setup  
