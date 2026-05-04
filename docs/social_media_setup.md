# 社交媒体平台配置说明

## 📋 配置文件位置
`config/social_media_config.json`

---

## 🟠 小红书配置

### 配置步骤

#### 方式一：通过 Coze 工作流（推荐）

1. **在 Coze 平台创建小红书发布工作流**
   - 登录 [Coze 平台](https://www.coze.cn)
   - 创建新的工作流，集成小红书发布 API
   - 填写小红书开放平台的应用凭证
   - 发布工作流

2. **获取工作流信息**
   - 工作流 ID（workflow_id）
   - API Token（PAT 或 SAT）
   - Workspace ID

3. **编辑配置文件**

```json
{
    "xiaohongshu": {
        "enabled": true,
        "workflow_id": "your_workflow_id_here",
        "api_token": "your_api_token_here",
        "workspace_id": "your_workspace_id_here",
        "description": "小红书发布工作流"
    }
}
```

#### 方式二：直接 API（需要自行开发）

如果您有完整的小红书 API 凭证，可以：

```json
{
    "xiaohongshu": {
        "enabled": true,
        "api_type": "direct",
        "app_id": "your_app_id",
        "app_secret": "your_app_secret",
        "access_token": "your_access_token",
        "description": "小红书直接API"
    }
}
```

---

## 🔴 抖音配置

### 配置步骤（预留接口）

抖音发布功能目前预留接口，待您完成抖音店铺配置后填写。

#### 方式一：通过 Coze 工作流

1. 在 Coze 平台创建抖音发布工作流
2. 集成抖音开放平台的发布 API
3. 发布工作流

4. 编辑配置文件：

```json
{
    "douyin": {
        "enabled": true,
        "workflow_id": "your_douyin_workflow_id_here",
        "api_token": "your_api_token_here",
        "workspace_id": "your_workspace_id_here",
        "description": "抖音发布工作流"
    }
}
```

#### 方式二：直接 API（待抖音店铺完成后）

```json
{
    "douyin": {
        "enabled": true,
        "api_type": "direct",
        "client_key": "your_client_key",
        "client_secret": "your_client_secret",
        "access_token": "your_access_token",
        "description": "抖音直接API"
    }
}
```

---

## 📌 快速检查清单

### 小红书
- [ ] Coze 工作流已创建并发布
- [ ] 工作流 ID 已复制
- [ ] API Token 已获取
- [ ] Workspace ID 已确认
- [ ] 配置文件已更新

### 抖音
- [ ] 抖音店铺已配置完成
- [ ] 抖音开放平台应用已创建
- [ ] 工作流已创建并发布（可选）
- [ ] 配置文件已更新

---

## 🔍 验证配置

配置完成后，Agent 会自动检测配置状态并提示：

- ✅ "小红书集成已就绪"
- ⚠️ "小红书集成未配置，请检查 config/social_media_config.json"

---

## 🆘 常见问题

### Q1: 如何获取 Coze API Token?
- 登录 Coze 平台
- 进入个人设置 → API Token
- 创建新的 PAT（Personal Access Token）或 SAT（Service Account Token）

### Q2: 如何获取 Workspace ID?
- 登录 Coze 平台
- 进入目标 Workspace
- 在设置中可以查看 Workspace ID

### Q3: 工作流需要哪些输入参数?
Agent 会自动传递以下参数给工作流：
- `title`: 文案标题
- `content`: 文案正文
- `images`: 图片路径列表
- `product_link`: 产品购买链接
- `tags`: 推荐话题标签

---

如需更多帮助，请查看项目 README 或联系技术支持。
