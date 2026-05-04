# 📥 从 Coze 云端下载项目到本地

## 📦 项目文件信息

- **文件位置**：`/tmp/account_operator_agent_20260504_152509.tar.gz`
- **文件大小**：190 KB
- **解压后内容**：完整的账号运营助手 Agent 项目

---

## 🔽 Windows 下载方式

### 方式一：SCP 命令下载（推荐）

#### 1. 打开 PowerShell 或 Git Bash

在本地电脑上打开 **PowerShell** 或 **Git Bash**

#### 2. 执行下载命令

```powershell
scp root@9.129.158.196:/tmp/account_operator_agent_20260504_152509.tar.gz C:\Users\你的用户名\Downloads\
```

**注意**：
- `root` 是服务器用户名
- `9.129.158.196` 是服务器 IP
- `你的用户名` 替换为你实际的 Windows 用户名

**示例**：
```powershell
scp root@9.129.158.196:/tmp/account_operator_agent_20260504_152509.tar.gz C:\Users\John\Downloads\
```

#### 3. 输入密码

系统会提示输入密码，输入你的服务器 root 密码即可。

---

### 方式二：使用 WinSCP 下载（图形界面）

#### 1. 下载安装 WinSCP
- 官网：https://winscp.net/eng/download.php

#### 2. 连接到服务器

打开 WinSCP，填写：
- **协议**：SFTP
- **主机名**：9.129.158.196
- **端口**：22
- **用户名**：root
- **密码**：你的服务器密码

#### 3. 下载文件

1. 左侧选择本地保存位置（如 `Downloads`）
2. 右侧导航到 `/tmp/`
3. 找到 `account_operator_agent_20260504_152509.tar.gz`
4. 拖拽到左侧，或右键选择"下载"

---

### 方式三：使用 FileZilla

#### 1. 下载安装 FileZilla
- 官网：https://filezilla-project.org/

#### 2. 连接到服务器

填写：
- **主机**：9.129.158.196
- **用户名**：root
- **密码**：你的服务器密码
- **端口**：22

#### 3. 下载文件

1. 左侧选择本地目录
2. 右侧导航到 `/tmp/`
3. 找到并下载文件

---

## 📁 解压文件

### 使用 PowerShell 解压

```powershell
# 进入下载目录
cd C:\Users\你的用户名\Downloads

# 解压（Windows 10+ 内置 tar）
tar -xzf account_operator_agent_20260504_152509.tar.gz
```

### 使用 7-Zip 解压

1. 安装 7-Zip：https://www.7-zip.org/
2. 右键点击压缩包
3. 选择"7-Zip" → "解压到..."
4. 选择保存位置

---

## 📂 验证解压成功

解压后，你应该看到以下目录结构：

```
C:\Users\你的用户名\Downloads\account_operator_agent\
├── config/
│   └── agent_llm_config.json
├── data/
│   ├── image_db_config.json
│   ├── product_links_config.json
│   └── social_media_config.json
├── docs/
│   ├── github_upload_windows.md
│   ├── github_quick_push.md
│   ├── quick_start.md
│   ├── local_deployment.md
│   └── ...
├── scripts/
│   ├── local_run.sh
│   ├── http_run.sh
│   └── ...
├── src/
│   ├── agents/
│   │   └── agent.py
│   └── tools/
│       ├── image_db_tool.py
│       └── social_media_tool.py
├── README.md
├── pyproject.toml
└── uv.lock
```

---

## 🚀 下一步：上传到 GitHub

解压后，查看 `docs/github_quick_push.md` 获取快速上传命令。

### 快速上传步骤：

1. 将项目文件夹移到 GitHub 目录（如 `D:\GitHub\misheng_txt`）

2. 打开 **Git Bash**，进入项目目录：
```bash
cd D:/GitHub/misheng_txt
```

3. 执行上传命令：
```bash
git init
git config user.name "loki-449"
git config user.email "你的邮箱@example.com"
git remote add origin https://github.com/loki-449/misheng_txt.git
git add .
git commit -m "feat: 初始化账号运营助手 Agent"
git push -u origin main
```

4. 认证时使用 **Personal Access Token**

---

## 🆘 常见问题

### Q1: SCP 连接被拒绝？
检查：
- 服务器 IP 是否正确（9.129.158.196）
- 服务器 SSH 端口是否为 22
- 用户名密码是否正确

### Q2: 找不到 scp 命令？
确保已安装 Git，Git Bash 中包含 scp 命令。

### Q3: 解压失败？
- 确认下载完成，文件完整
- 尝试重新下载
- 使用 7-Zip 解压

### Q4: 权限不足？
- 以管理员身份运行 PowerShell
- 或将文件保存到有权限的目录

---

## 📞 如果以上方法都不行

如果无法通过 SSH/SCP 下载，请告诉我：
1. 你是否有服务器的 SSH 访问权限？
2. 服务器的登录信息（用户名/IP/端口）
3. 或者你希望我用其他方式提供文件？

---

## ✅ 检查清单

- [ ] 下载了压缩包到本地
- [ ] 成功解压到本地目录
- [ ] 确认目录结构完整
- [ ] 准备上传到 GitHub

---

**下载完成后，请告诉我！** 我会继续帮你完成 GitHub 上传步骤。
