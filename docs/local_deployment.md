# 📦 账号运营助手 Agent - 本地部署指南

## 🎯 部署方案概览

本项目支持两种本地部署方式：
- **方式1**：直接下载整个项目文件夹到本地
- **方式2**：通过 Git 克隆项目到本地

---

## 🚀 快速部署步骤

### 方式一：直接下载（推荐新手）

1. **下载项目文件**
   - 将整个 `/workspace/projects` 文件夹下载到本地
   - 推荐使用压缩包形式下载

2. **环境要求**
   - Python 3.12+
   - uv 包管理器（已包含在项目中）

3. **安装依赖**
   ```bash
   cd 项目根目录
   uv sync
   ```

4. **运行项目**
   ```bash
   # 交互式对话模式
   bash scripts/local_run.sh -m flow
   
   # HTTP 服务模式（可远程调用）
   bash scripts/http_run.sh -m http -p 5000
   ```

---

### 方式二：Git 克隆

1. **初始化 Git 仓库**（如果是新项目）
   ```bash
   cd /workspace/projects
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. **克隆到本地**
   ```bash
   # 在本地机器上执行
   git clone <repository_url> 本地路径
   ```

3. **配置远程仓库**（可选）
   ```bash
   git remote add origin <your_git_remote_url>
   ```

4. **安装依赖并运行**
   ```bash
   cd 项目目录
   uv sync
   bash scripts/local_run.sh -m flow
   ```

---

## 📁 项目文件说明

### 核心文件（需要修改）

```
项目根目录/
├── config/
│   └── agent_llm_config.json      # ⚠️ Agent 模型配置和系统提示词
│
├── data/
│   ├── image_db_config.json        # ⚠️ 图片数据库路径配置
│   ├── product_links_config.json  # ⚠️ 产品购买链接配置
│   └── social_media_config.json   # ⚠️ 社交媒体 API 配置
│
├── src/
│   ├── agents/
│   │   └── agent.py               # ⚠️ Agent 核心逻辑
│   └── tools/
│       ├── image_db_tool.py       # ⚠️ 图片管理工具
│       └── social_media_tool.py   # ⚠️ 社交媒体发布工具
│
└── docs/
    ├── quick_start.md             # 快速开始指南
    ├── product_links_guide.md     # 产品链接配置说明
    └── social_media_setup.md      # 社交媒体集成指南
```

### 系统文件（通常不需要修改）

```
├── scripts/
│   ├── local_run.sh               # 本地运行脚本
│   └── http_run.sh                # HTTP 服务脚本
│
├── src/
│   └── main.py                    # 主入口（框架提供）
│
├── pyproject.toml                 # 依赖配置
└── uv.lock                        # 依赖锁定文件
```

---

## 🔧 本地修改指南

### 修改 1：更新图片数据库路径

**场景**：你想更换图片数据库的存储位置

**步骤**：
1. 打开 `data/image_db_config.json`
2. 修改 `image_db_path` 字段

**示例**：
```json
{
    "image_db_path": "D:\\MyProducts\\Images",
    "upload_records_file": "upload_records.json"
}
```

**路径格式说明**：
- Windows: `D:\\文件夹\\子文件夹` 或 `D:/文件夹/子文件夹`
- Linux/Mac: `/home/user/images/` 或 `~/images/`

---

### 修改 2：添加产品购买链接

**场景**：为某个产品添加购买链接

**步骤**：
1. 打开 `data/product_links_config.json`
2. 添加新产品配置

**示例**：
```json
{
    "products": {
        "保湿面霜": {
            "name": "神经酰胺保湿面霜",
            "xiaohongshu_link": "https://www.xiaohongshu.com/discovery/item/xxxxx",
            "taobao_link": "https://item.taobao.com/item.htm?id=xxxxx"
        }
    }
}
```

---

### 修改 3：配置社交媒体 API

**场景**：配置小红书或抖音的发布功能

**步骤**：
1. 打开 `data/social_media_config.json`
2. 修改对应平台的配置

**小红书配置示例**：
```json
{
    "xiaohongshu": {
        "enabled": true,
        "workflow_id": "your_workflow_id_here",
        "api_token": "your_api_token_here",
        "workspace_id": "your_workspace_id_here"
    }
}
```

详细配置请参考：`docs/social_media_setup.md`

---

### 修改 4：自定义文案生成逻辑

**场景**：想修改文案生成的风格或格式

**步骤**：
1. 打开 `src/agents/agent.py`
2. 找到 `generate_copywriting` 函数
3. 修改 prompt 提示词

**示例**：
```python
def generate_copywriting(product_name: str, product_info: Optional[str] = None) -> str:
    prompt = f"""你是一位专业的社交媒体内容创作者...
    
    请修改这里的提示词内容...
    """
```

---

### 修改 5：添加新的工具

**场景**：需要添加新的功能（如：邮件通知、数据分析等）

**步骤**：
1. 在 `src/tools/` 目录下创建新的工具文件
2. 定义工具函数
3. 在 `src/agents/agent.py` 中注册工具

**示例**：
```python
# src/tools/email_tool.py
from langchain.tools import tool

@tool
def send_email(recipient: str, subject: str, body: str) -> str:
    """发送邮件通知"""
    # 实现逻辑
    return "邮件发送成功"
```

然后在 `agent.py` 中：
```python
from tools.email_tool import send_email

tools = [
    list_products,
    send_email,  # 添加新工具
    ...
]
```

---

## 🧪 测试修改

### 测试 1：运行完整流程

```bash
bash scripts/local_run.sh -m flow
```

输入测试：
```
查看有哪些产品
```

---

### 测试 2：运行单个节点

```bash
bash scripts/local_run.sh -m node -n list_products
```

---

### 测试 3：HTTP 接口测试

```bash
# 启动服务
bash scripts/http_run.sh -m http -p 5000

# 发送请求
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "查看有哪些产品"}'
```

---

## 🔍 调试技巧

### 查看日志

```bash
# 应用日志
tail -f /app/work/logs/bypass/app.log

# 搜索错误
grep -i "error" /app/work/logs/bypass/app.log
```

---

### 检查配置

```bash
# 验证 JSON 格式
python -m json.tool config/agent_llm_config.json

# 检查文件是否存在
ls -la data/
```

---

### Python 调试

在代码中添加日志：
```python
import logging

logger = logging.getLogger(__name__)

def your_function():
    logger.info("函数开始执行")
    # ... 逻辑
    logger.info("函数执行完成")
```

---

## 📋 常见问题

### Q1: 路径格式错误？
**问题**：`E:\python_script\misheng\workflow\product_pic` 路径在 Linux 不兼容

**解决方案**：
- Windows 本地：保持原样
- Linux/Mac：使用 `/home/user/product_pic` 或 `~/product_pic`

---

### Q2: 依赖安装失败？
**解决方案**：
```bash
# 清理缓存
uv cache clean

# 重新安装
uv sync --refresh
```

---

### Q3: 找不到配置文件？
**检查项**：
1. 确认文件是否在 `config/` 或 `data/` 目录下
2. 确认文件名拼写正确
3. 确认 JSON 格式正确（无尾逗号、无注释）

---

### Q4: 如何回滚修改？
```bash
# 查看修改历史
git log

# 回滚到上一个版本
git checkout HEAD~1

# 回滚到指定版本
git checkout <commit_id>
```

---

## 🎉 下一步

1. **下载项目**到本地
2. **安装依赖**：`uv sync`
3. **运行测试**：`bash scripts/local_run.sh -m flow`
4. **开始使用**：输入"查看有哪些产品"
5. **按需修改**：根据上述指南调整配置和代码

---

## 📞 获取帮助

- 查看 `docs/` 目录下的详细文档
- 参考项目中的示例代码
- 检查日志文件定位问题
