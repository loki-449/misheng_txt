# 账号运营助手 Agent - 快速开始指南

## 📋 项目概述

这是一个专业的社交媒体账号运营助手 Agent，可以帮助你：
- 📦 管理本地产品图片数据库
- ✍️ 根据产品图片自动生成多版本营销文案
- 📤 一键发布图文内容到小红书、抖音等平台
- 🔗 自动附加产品购买链接

---

## 🏗️ 项目结构

```
/workspace/projects/
├── config/
│   └── agent_llm_config.json    # Agent 模型配置和系统提示词
├── data/
│   ├── image_db_config.json      # 图片数据库配置
│   ├── product_links_config.json # 产品链接配置
│   └── social_media_config.json  # 社交媒体 API 配置
├── docs/
│   ├── product_links_guide.md    # 产品链接配置说明
│   └── social_media_setup.md    # 社交媒体集成指南
├── src/
│   ├── agents/
│   │   └── agent.py              # Agent 核心逻辑
│   └── tools/
│       ├── image_db_tool.py     # 图片数据库管理工具
│       └── social_media_tool.py # 社交媒体发布工具
└── assets/                       # 资源文件目录
```

---

## 🚀 快速配置

### 1️⃣ 图片数据库配置

**路径**: `data/image_db_config.json`

```json
{
    "image_db_path": "E:\\python_script\\misheng\\workflow\\product_pic",
    "upload_records_file": "upload_records.json",
    "image_naming_convention": {
        "real": "实物图",
        "prop": "宣传图",
        "deta": "产品图"
    },
    "supported_formats": [".jpg", ".jpeg", ".png", ".webp"],
    "auto_scan": true
}
```

**图片文件夹结构**:
```
E:\python_script\misheng\workflow\product_pic\
├── 产品A\
│   ├── real_001.jpg   # 实物图
│   ├── prop_001.jpg   # 宣传图
│   └── deta_001.jpg   # 产品图
├── 产品B\
│   └── ...
└── ...
```

**上传记录文件**:
- 路径: `E:\python_script\misheng\workflow\product_pic\upload_records.json`
- 自动创建，无需手动配置

---

### 2️⃣ 产品链接配置

**路径**: `data/product_links_config.json`

**配置步骤**:
1. 查看 `docs/product_links_guide.md` 获取详细说明
2. 编辑配置文件：

```json
{
    "products": {
        "产品A": {
            "name": "产品A全名",
            "description": "产品简短描述",
            "xiaohongshu_link": "https://www.xiaohongshu.com/discovery/item/xxxxx",
            "douyin_link": "https://www.douyin.com/share/video/xxxxx",
            "taobao_link": "https://item.taobao.com/item.htm?id=xxxxx",
            "jingdong_link": "https://item.jd.com/xxxxx.html",
            "keywords": ["护肤", "保湿", "温和"]
        }
    }
}
```

---

### 3️⃣ 社交媒体平台配置

**路径**: `data/social_media_config.json`

#### 小红书配置（待完成）

1. 在 Coze 平台创建小红书发布工作流
2. 获取工作流 ID 和 API Token
3. 编辑配置：

```json
{
    "xiaohongshu": {
        "enabled": true,
        "workflow_id": "your_workflow_id_here",
        "api_token": "your_api_token_here",
        "workspace_id": "your_workspace_id_here",
        "description": "小红书发布工作流"
    },
    "douyin": {
        "enabled": false,
        "workflow_id": "",
        "api_token": "",
        "workspace_id": "",
        "description": "抖音发布工作流（待配置）"
    }
}
```

详细配置请查看 `docs/social_media_setup.md`

---

## 💡 使用示例

### 查看可用产品
```
用户: 查看一下有哪些产品
Agent: 调用 list_products 工具，列出所有产品及其图片统计
```

### 查看产品图片
```
用户: 查看"产品A"的所有图片
Agent: 调用 list_product_images 工具，列出该产品的所有图片
```

### 生成营销文案
```
用户: 为"产品A"生成5个不同风格的营销文案
Agent: 分析产品图片，生成多版本文案供选择
```

### 发布到平台
```
用户: 将"产品A"的文案发布到小红书
Agent: 调用 publish_to_xiaohongshu 工具，完成发布并记录上传历史
```

---

## ⚙️ Agent 工具列表

| 工具名称 | 功能 | 参数 |
|---------|------|------|
| `list_products` | 列出所有可用产品 | 无 |
| `list_product_images` | 列出指定产品的所有图片 | `product_name` |
| `get_upload_history` | 查询上传历史记录 | `product_name` (可选), `image_name` (可选) |
| `publish_to_xiaohongshu` | 发布内容到小红书 | `product_name`, `title`, `content`, `image_names`, `tags` |
| `publish_to_douyin` | 发布内容到抖音 | `product_name`, `title`, `content`, `image_names`, `tags` |
| `check_platform_status` | 检查平台集成状态 | 无 |

---

## 📝 注意事项

1. **图片数据库路径**: 配置为 Windows 路径，实际使用时需要确保路径可访问
2. **上传记录**: 自动管理，无需手动干预
3. **社交媒体 API**: 需要先完成 Coze 工作流的配置才能使用发布功能
4. **产品链接**: 可以逐步配置，无需一次性完成所有配置

---

## 🆘 常见问题

### Q1: 如何测试 Agent 是否正常工作？
直接对话测试即可，例如："查看有哪些产品" 或 "生成一个护肤品的文案"

### Q2: 图片上传记录在哪里查看？
上传记录保存在图片数据库根目录下的 `upload_records.json` 文件中

### Q3: 如何添加新的产品？
直接在图片数据库路径下创建新的产品文件夹，并按命名规范放置图片

### Q4: 配置完成后不生效？
检查 JSON 格式是否正确，参考示例确保字段名称匹配

---

## 📞 获取帮助

- 产品链接配置说明: `docs/product_links_guide.md`
- 社交媒体集成指南: `docs/social_media_setup.md`
