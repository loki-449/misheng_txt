# 🚀 一键上传到 GitHub（Windows PowerShell / Git Bash）

## ⚠️ 上传前准备

1. **安装 Git**：https://git-scm.com/download/win
2. **获取 Personal Access Token**：
   - 登录 GitHub
   - Settings → Developer settings → Personal access tokens → Generate new token
   - 勾选 `repo` 权限
   - 保存 Token（关闭后无法再查看）

---

## 📋 完整命令（按顺序执行）

### 在项目目录下打开 Git Bash 或 PowerShell，然后执行：

```powershell
# 1. 初始化 Git 仓库
git init

# 2. 配置用户信息（替换为你的邮箱）
git config user.name "loki-449"
git config user.email "你的邮箱@example.com"

# 3. 添加远程仓库
git remote add origin https://github.com/loki-449/misheng_txt.git

# 4. 创建 .gitignore 文件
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

# 5. 添加所有文件到暂存区
git add .

# 6. 提交代码
git commit -m "feat: 初始化账号运营助手 Agent 项目

- Agent 核心逻辑
- 图片数据库管理工具
- 社交媒体发布工具
- 完整配置文件和文档
- 支持小红书、抖音发布功能"

# 7. 推送到 GitHub
git push -u origin main
```

---

## 🔑 推送时的认证

当提示输入用户名和密码时：

| 提示 | 输入内容 |
|------|---------|
| Username | `loki-449` |
| Password | **你的 Personal Access Token**（不是 GitHub 登录密码）|

---

## 🔧 如果遇到错误

### 错误1：remote origin already exists
```powershell
git remote set-url origin https://github.com/loki-449/misheng_txt.git
```

### 错误2：! [rejected] main -> main (fetch first)
```powershell
git pull origin main --rebase
git push -u origin main
```

### 错误3：Permission denied
- 确认使用的是 Personal Access Token
- Token 需要有 `repo` 权限

---

## ✅ 验证成功

访问：https://github.com/loki-449/misheng_txt

应该能看到所有项目文件！

---

## 💡 以后更新代码

每次修改代码后，运行：

```powershell
git add .
git commit -m "你的提交说明"
git push
```

---

## 📞 获取帮助

如果遇到问题，查看完整文档：
`docs/github_upload_windows.md`
