# 📥 项目下载指南

## ✅ 项目已成功打包！

**打包时间**：2026-05-04 15:20:34  
**文件大小**：185 KB  
**文件名**：`account_operator_agent_20260504_152034.tar.gz`

---

## 🔽 三种下载方式

### 方式一：SCP 命令下载（推荐）

在你的**本地电脑**上打开终端，运行以下命令：

```bash
# 格式
scp 用户名@服务器IP:/tmp/account_operator_agent_20260504_152034.tar.gz 本地目录

# 示例（请替换为你的实际信息）
scp root@192.168.1.100:/tmp/account_operator_agent_20260504_152034.tar.gz ~/Downloads/
```

**提示**：系统会要求输入密码，输入你的服务器密码即可。

---

### 方式二：使用 WinSCP（Windows 用户）

1. 下载并安装 [WinSCP](https://winscp.net/eng/download.php)
2. 连接到你的服务器
3. 导航到 `/tmp/`
4. 下载 `account_operator_agent_20260504_152034.tar.gz`

---

### 方式三：使用 FileZilla（跨平台）

1. 下载并安装 [FileZilla](https://filezilla-project.org/)
2. 连接到服务器
3. 导航到 `/tmp/`
4. 下载文件

---

## 📦 下载后操作

### 1. 解压文件
```bash
# 进入下载目录
cd ~/Downloads

# 解压
tar -xzf account_operator_agent_20260504_152034.tar.gz
```

### 2. 查看项目结构
```bash
cd account_operator_agent
ls -la
```

### 3. 安装依赖
```bash
uv sync
```

### 4. 配置图片数据库路径
**重要！** 修改 `data/image_db_config.json`：

**Windows 用户**：
```json
{
    "image_db_path": "E:\\python_script\\misheng\\workflow\\product_pic"
}
```

**Linux/Mac 用户**：
```json
{
    "image_db_path": "/home/你的用户名/product_pic"
}
```

### 5. 运行项目
```bash
# 交互式对话模式
bash scripts/local_run.sh -m flow

# HTTP 服务模式
bash scripts/http_run.sh -m http -p 5000
```

---

## 📋 项目包含内容

```
account_operator_agent/
├── config/                    # Agent 配置
├── data/                      # 数据配置
│   ├── image_db_config.json   # ⚠️ 需要修改
│   ├── product_links_config.json
│   └── social_media_config.json
├── docs/                      # 文档
│   ├── quick_start.md
│   ├── local_deployment.md
│   ├── deployment_checklist.md
│   ├── product_links_guide.md
│   ├── social_media_setup.md
│   └── export_guide.md
├── scripts/                   # 运行脚本
├── src/                       # 源代码
│   ├── agents/               # Agent 核心
│   └── tools/                 # 工具集
├── README.md
├── pyproject.toml
└── uv.lock
```

---

## ⚠️ 重要提醒

### 1. 图片数据库路径
必须修改 `data/image_db_config.json` 中的 `image_db_path`

### 2. 创建图片目录结构
```
你的图片数据库路径/
├── 产品A/
│   ├── real_001.jpg  # 实物图
│   ├── prop_001.jpg  # 宣传图
│   └── deta_001.jpg  # 产品图
├── 产品B/
│   └── ...
└── upload_records.json  # 上传记录（自动生成）
```

### 3. 环境要求
- Python 3.12+
- uv 包管理器

---

## 🆘 常见问题

### Q1: SCP 命令不识别？
确保你的本地电脑已安装 SSH 客户端：
- **Windows**：使用 PowerShell 或安装 [Git Bash](https://git-scm.com/downloads)
- **Mac/Linux**：通常已自带，直接使用即可

### Q2: 连接被拒绝？
检查：
- 服务器 IP 是否正确
- 用户名是否正确
- 服务器 SSH 端口是否默认的 22

### Q3: 权限不足？
```bash
# 给脚本添加执行权限
chmod +x scripts/*.sh
```

### Q4: 解压失败？
```bash
# 先检查文件是否完整
ls -lh account_operator_agent_20260504_152034.tar.gz

# 强制解压
tar -xzf account_operator_agent_20260504_152034.tar.gz --overwrite
```

---

## 🎉 完成！

按照以上步骤，你应该能够成功下载并运行项目。如有问题，请查看 `docs/` 目录下的详细文档。
