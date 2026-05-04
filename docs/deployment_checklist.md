# 📋 本地部署检查清单

## ✅ 部署前检查

### 1. 环境要求
- [ ] Python 3.12+
- [ ] uv 包管理器（如果没有，运行：`pip install uv`）

### 2. 项目文件
- [ ] 下载完整的 `/workspace/projects` 文件夹
- [ ] 包含以下核心文件：
  - [ ] `config/agent_llm_config.json`
  - [ ] `data/image_db_config.json`
  - [ ] `data/product_links_config.json`
  - [ ] `data/social_media_config.json`
  - [ ] `src/agents/agent.py`
  - [ ] `src/tools/image_db_tool.py`
  - [ ] `src/tools/social_media_tool.py`
  - [ ] `scripts/local_run.sh`
  - [ ] `scripts/http_run.sh`

---

## 🚀 部署步骤

### 步骤 1：安装依赖
```bash
cd 项目根目录
uv sync
```

✅ **验证**：运行 `python --version` 确认 Python 版本

---

### 步骤 2：配置图片数据库（重要！）

1. 打开 `data/image_db_config.json`
2. 修改 `image_db_path` 为本地实际路径

**Windows 示例**：
```json
{
    "image_db_path": "E:\\python_script\\misheng\\workflow\\product_pic"
}
```

**Linux/Mac 示例**：
```json
{
    "image_db_path": "/home/user/product_pic"
}
```

3. 确保路径包含产品文件夹和图片文件

✅ **验证**：运行以下命令测试
```bash
python -c "import os; print(os.path.exists('你的路径'))"
```

---

### 步骤 3：配置产品链接（可选）

1. 打开 `data/product_links_config.json`
2. 添加产品购买链接

```json
{
    "products": {
        "你的产品名": {
            "name": "产品全名",
            "xiaohongshu_link": "https://...",
            "taobao_link": "https://..."
        }
    }
}
```

---

### 步骤 4：配置社交媒体 API（可选）

**小红书配置**：
1. 在 Coze 平台创建工作流
2. 获取 workflow_id、api_token、workspace_id
3. 打开 `data/social_media_config.json`
4. 修改 `xiaohongshu` 部分

```json
{
    "xiaohongshu": {
        "enabled": true,
        "workflow_id": "你的工作流ID",
        "api_token": "你的API Token",
        "workspace_id": "你的Workspace ID"
    }
}
```

---

## 🧪 部署验证

### 测试 1：运行 Agent
```bash
bash scripts/local_run.sh -m flow
```

**预期输出**：进入交互式对话模式

---

### 测试 2：测试基本功能
在交互式对话中输入：

```
查看有哪些产品
```

**预期输出**：列出产品列表（或提示配置问题）

---

### 测试 3：测试文案生成
```
生成一个"洗面奶"的5个推广文案
```

**预期输出**：生成多版本文案

---

## 🔧 常见问题快速修复

| 问题 | 快速解决方案 |
|------|-------------|
| 路径不存在 | 修改 `data/image_db_config.json` 中的路径 |
| JSON 格式错误 | 使用 https://json.cn 检查格式 |
| 依赖安装失败 | 运行 `uv sync --refresh` |
| 找不到文件 | 检查当前工作目录是否正确 |

---

## 📝 本地修改记录

### 修改日期：_________

### 修改内容：

1. ________________________________
2. ________________________________
3. ________________________________

### 修改原因：

1. ________________________________
2. ________________________________

---

## ✅ 部署完成确认

- [ ] 依赖安装成功
- [ ] 图片数据库路径配置正确
- [ ] 可以运行 `bash scripts/local_run.sh -m flow`
- [ ] Agent 可以响应基本命令
- [ ] （可选）社交媒体 API 配置完成

---

## 🎯 下一步使用

### 日常使用流程

1. **启动 Agent**
   ```bash
   bash scripts/local_run.sh -m flow
   ```

2. **对话使用**
   ```
   用户：查看有哪些产品
   用户：为"产品A"生成5个文案
   用户：发布到小红书
   ```

3. **停止服务**
   按 `Ctrl+C` 退出

---

### 定期维护

- [ ] 每周检查上传记录 `upload_records.json`
- [ ] 每月备份配置文件
- [ ] 及时更新社交媒体 API 配置
- [ ] 定期更新产品图片库

---

## 📞 快速参考

### 关键文件路径
```
项目根目录/
├── config/agent_llm_config.json      # 模型配置
├── data/image_db_config.json        # 图片数据库
├── data/product_links_config.json   # 产品链接
├── data/social_media_config.json    # 社交媒体
└── docs/                           # 文档
```

### 常用命令
```bash
# 运行 Agent
bash scripts/local_run.sh -m flow

# HTTP 服务
bash scripts/http_run.sh -m http -p 5000

# 检查配置
python -m json.tool data/image_db_config.json

# 查看日志
tail -f /app/work/logs/bypass/app.log
```

---

**祝你使用愉快！** 🎉
