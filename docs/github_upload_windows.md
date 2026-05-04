# 🚀 Windows 系统上传项目到 GitHub 指南

## 📋 前提条件

### 1. 安装 Git（如果还没有）
1. 访问 https://git-scm.com/download/win
2. 下载 Windows 版本的 Git
3. 运行安装程序，一路"Next"即可
4. 安装完成后，右键菜单会多了 "Git Bash Here" 选项

### 2. 登录 GitHub 账号
1. 访问 https://github.com
2. 登录你的账号（loki-449）
3. 确保可以访问仓库 https://github.com/loki-449/misheng_txt

---

## 📦 完整上传步骤

### 第一步：解压项目文件

1. 将下载的压缩包解压到合适的位置
2. 建议路径：`D:\GitHub\misheng_txt` 或 `C:\Users\你的用户名\misheng_txt`

```
D:\GitHub\misheng_txt\
├── config/
├── data/
├── docs/
├── scripts/
├── src/
├── README.md
├── pyproject.toml
└── uv.lock
```

---

### 第二步：打开 Git Bash

1. 进入项目目录
2. 右键选择 "Git Bash Here"
3. 或者在 PowerShell/命令提示符中：

```powershell
cd D:\GitHub\misheng_txt
```

---

### 第三步：初始化 Git 仓库

```bash
git init
```

**预期输出**：
```
Initialized empty Git repository in D:/GitHub/misheng_txt/.git/
```

---

### 第四步：配置 Git（如果是第一次使用）

```bash
# 设置用户名（替换为你的 GitHub 用户名）
git config user.name "loki-449"

# 设置邮箱（替换为你的 GitHub 邮箱）
git config user.email "你的邮箱@example.com"
```

---

### 第五步：添加远程仓库

```bash
# 添加远程仓库
git remote add origin https://github.com/loki-449/misheng_txt.git

# 验证远程仓库是否添加成功
git remote -v
```

**预期输出**：
```
origin  https://github.com/loki-449/misheng_txt.git (fetch)
origin  https://github.com/loki-449/misheng_txt.git (push)
```

---

### 第六步：创建 .gitignore 文件

在项目根目录创建 `.gitignore` 文件，排除不需要上传的文件：

```bash
# 创建 .gitignore
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
ENV/
env/
.venv/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Temporary files
*.tmp
*.bak
*.cache

# Dependencies (使用 uv sync 安装，不需要上传)
# 或者如果想保留，可以注释掉下面这行
# .venv/
EOF
```

---

### 第七步：检查 Git 状态

```bash
git status
```

**预期输出**：显示所有待提交的文件

---

### 第八步：添加所有文件到暂存区

```bash
git add .
```

或者只添加核心文件：

```bash
git add config/
git add data/
git add docs/
git add scripts/
git add src/
git add README.md
git add pyproject.toml
git add .gitignore
```

---

### 第九步：提交代码

```bash
git commit -m "feat: 初始化账号运营助手 Agent 项目

- 添加 Agent 核心逻辑
- 添加图片数据库管理工具
- 添加社交媒体发布工具
- 添加完整配置文件和文档
- 支持小红书、抖音发布功能
"
```

---

### 第十步：推送到 GitHub

#### 情况一：首次推送（仓库为空）

```bash
git push -u origin main
```

**注意**：如果仓库默认分支是 `master`，改为：
```bash
git push -u origin master
```

#### 情况二：仓库已有文件

```bash
# 先拉取远程内容
git pull origin main --allow-unrelated-histories

# 然后推送
git push -u origin main
```

**提示**：可能需要输入 GitHub 用户名和密码（或者 Personal Access Token）

---

## 🔑 GitHub 密码问题（重要！）

### GitHub 已不再支持密码登录，需要使用 Personal Access Token

#### 获取 Personal Access Token：

1. 登录 GitHub
2. 点击右上角头像 → Settings
3. 左侧菜单选择 "Developer settings"
4. 选择 "Personal access tokens" → "Tokens (classic)"
5. 点击 "Generate new token"
6. 填写信息：
   - Note: "Git Push Token"
   - Expiration: 选择过期时间（如 30 days）
   - Select scopes: 勾选 `repo`
7. 点击 "Generate token"
8. **重要**：立即复制并保存 Token（关闭页面后无法再查看）

#### 使用 Token 推送：

```bash
# 用户名输入：loki-449
# 密码输入：刚才生成的 Token（不是 GitHub 密码）
git push -u origin main
```

---

## ✅ 验证上传成功

1. 打开浏览器
2. 访问 https://github.com/loki-449/misheng_txt
3. 查看文件是否已上传

---

## 📝 完整命令脚本（直接复制运行）

创建一个 `push_to_github.sh` 脚本，一键推送：

```bash
#!/bin/bash
# Windows Git Bash 运行

echo "=========================================="
echo "  上传项目到 GitHub"
echo "=========================================="

# 初始化（如果需要）
git init 2>/dev/null || echo "Git 仓库已初始化"

# 配置用户信息
git config user.name "loki-449"
git config user.email "你的邮箱@example.com"

# 添加远程仓库
git remote add origin https://github.com/loki-449/misheng_txt.git 2>/dev/null || echo "远程仓库已存在"

# 创建 .gitignore
cat > .gitignore << 'EOF'
__pycache__/
*.py[cod]
venv/
.venv/
.vscode/
.idea/
*.log
.DS_Store
EOF

# 添加所有文件
git add .

# 提交
git commit -m "feat: 初始化账号运营助手 Agent

- Agent 核心逻辑
- 图片数据库管理工具
- 社交媒体发布工具
- 完整配置文件和文档
"

# 推送到 GitHub
echo ""
echo "正在推送到 GitHub..."
echo "请输入 GitHub 用户名：loki-449"
echo "请输入 Personal Access Token（不是密码）"
echo ""

git push -u origin main

echo ""
echo "=========================================="
echo "  完成！"
echo "=========================================="
```

---

## 🔧 常见问题解决

### Q1: 推送被拒绝？

**错误信息**：`! [rejected] main -> main (fetch first)`

**解决方案**：
```bash
git pull origin main --rebase
git push -u origin main
```

---

### Q2: 权限问题？

**错误信息**：`Permission denied`

**解决方案**：
1. 确认使用的是 Personal Access Token 而不是密码
2. Token 是否有 `repo` 权限
3. Token 是否过期

---

### Q3: 远程仓库已存在？

**错误信息**：`fatal: remote origin already exists.`

**解决方案**：
```bash
git remote set-url origin https://github.com/loki-449/misheng_txt.git
```

---

### Q4: 找不到 git 命令？

**解决方案**：
1. 确认已安装 Git
2. 重启终端
3. 或使用完整路径：`C:\Program Files\Git\bin\git.exe`

---

### Q5: 推送时要求输入密码？

**原因**：GitHub 不再支持密码认证

**解决方案**：
1. 使用 Personal Access Token
2. 或者配置 Git Credential Manager
```bash
git config --global credential.helper manager
```

---

## 🎉 完成后

成功推送后，访问你的 GitHub 仓库：

**https://github.com/loki-449/misheng_txt**

应该能看到：
- ✅ config/ 目录
- ✅ data/ 目录
- ✅ docs/ 目录
- ✅ scripts/ 目录
- ✅ src/ 目录
- ✅ README.md
- ✅ pyproject.toml
- ✅ .gitignore

---

## 📚 相关文档

- [Git 官方文档](https://git-scm.com/doc)
- [GitHub 官方文档](https://docs.github.com/)
- [创建 Personal Access Token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)
