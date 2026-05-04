# 📦 项目导出说明

## ✅ 项目已成功打包！

### 📦 导出文件信息

- **文件名**：`account_operator_agent_20260504_152034.tar.gz`
- **文件大小**：185 KB
- **文件位置**：`/tmp/account_operator_agent_20260504_152034.tar.gz`

---

## 🚀 如何下载到本地

### 方法一：通过文件管理器下载（如果可用）

在文件系统中导航到：
```
/tmp/account_operator_agent_20260504_152034.tar.gz
```

直接下载该文件。

---

### 方法二：使用 scp 命令下载

如果你通过 SSH 连接到服务器，可以在本机（你自己的电脑）上运行：

```bash
# 在你的本地电脑上运行
scp 用户名@服务器IP:/tmp/account_operator_agent_20260504_152034.tar.gz ./
```

**示例**：
```bash
scp root@example.com:/tmp/account_operator_agent_20260504_20260504_152034.tar.gz ~/
```

---

### 方法三：使用 rsync 同步

```bash
# 在你的本地电脑上运行
rsync -avz 用户名@服务器IP:/tmp/account_operator_agent_20260504_152034.tar.gz ./
```

---

## 📥 下载后操作

### 1. 解压文件
```bash
tar -xzf account_operator_agent_20260504_152034.tar.gz
```

### 2. 进入项目目录
```bash
cd account_operator_agent
```

### 3. 查看项目结构
```bash
ls -la
```

你应该看到：
```
account_operator_agent/
├── config/
├── data/
├── docs/
├── scripts/
├── src/
├── README.md
├── pyproject.toml
└── uv.lock
```

### 4. 安装依赖
```bash
uv sync
```

### 5. 配置项目（重要！）
根据你的本地环境，修改以下文件：

#### a) 配置图片数据库路径
打开 `data/image_db_config.json`，修改 `image_db_path`：

**Windows 示例**：
```json
{
    "image_db_path": "D:\\MyProducts\\product_pic"
}
```

**Linux/Mac 示例**：
```json
{
    "image_db_path": "/home/user/product_pic"
}
```

#### b) 配置产品链接（可选）
编辑 `data/product_links_config.json`

#### c) 配置社交媒体 API（可选）
编辑 `data/social_media_config.json`

详细说明请查看 `docs/` 目录下的文档。

---

### 6. 运行项目
```bash
# 交互式对话模式
bash scripts/local_run.sh -m flow

# HTTP 服务模式（可远程调用）
bash scripts/http_run.sh -m http -p 5000
```

---

## 📋 导出的完整文件清单

```
account_operator_agent/
├── config/
│   └── agent_llm_config.json          # Agent 模型配置
│
├── data/
│   ├── image_db_config.json           # 图片数据库配置
│   ├── product_links_config.json      # 产品链接配置
│   └── social_media_config.json       # 社交媒体 API 配置
│
├── docs/
│   ├── quick_start.md                # 快速开始指南
│   ├── local_deployment.md           # 本地部署指南
│   ├── deployment_checklist.md       # 部署检查清单
│   ├── product_links_guide.md        # 产品链接配置说明
│   └── social_media_setup.md         # 社交媒体集成指南
│
├── scripts/
│   ├── local_run.sh                  # 本地运行脚本
│   ├── http_run.sh                   # HTTP 服务脚本
│   ├── load_env.sh                   # 环境变量加载
│   └── load_env.py                   # 环境变量 Python 脚本
│
├── src/
│   ├── agents/
│   │   ├── __init__.py
│   │   └── agent.py                  # Agent 核心逻辑
│   │
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── image_db_tool.py         # 图片数据库工具
│   │   └── social_media_tool.py      # 社交媒体发布工具
│   │
│   ├── storage/                       # 存储模块（框架提供）
│   ├── graphs/                        # 图模块（框架提供）
│   │
│   └── main.py                       # 主入口
│
├── README.md                         # 项目说明
├── pyproject.toml                    # 依赖配置
└── uv.lock                          # 依赖锁定
```

---

## ⚠️ 重要提醒

### 1. 配置图片数据库路径
**必须**修改 `data/image_db_config.json` 中的 `image_db_path`，指向你本地的图片文件夹。

### 2. 创建图片数据库结构
建议创建以下目录结构：
```
product_pic/
├── 产品1/
│   ├── real_001.jpg
│   ├── prop_001.jpg
│   └── deta_001.jpg
├── 产品2/
│   └── ...
└── ...
```

### 3. 环境要求
- Python 3.12+
- uv 包管理器

如果还没有 uv，先安装：
```bash
pip install uv
```

---

## 🆘 常见问题

### Q1: 无法下载文件？
检查文件是否存在：
```bash
ls -lh /tmp/account_operator_agent_*.tar.gz
```

### Q2: 解压失败？
确保已安装 tar：
```bash
# Ubuntu/Debian
sudo apt install tar

# Mac (通常已自带)
# 直接使用 tar 命令
```

### Q3: 依赖安装失败？
```bash
# 更新 uv
pip install --upgrade uv

# 重新安装依赖
uv sync
```

---

## 🎉 完成！

按照以上步骤，你应该能够成功将项目导出并部署到本地。祝你使用愉快！
