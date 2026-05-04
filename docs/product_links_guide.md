# 产品链接配置说明

## 📋 配置文件位置
`config/product_links_config.json`

## 📝 配置格式

```json
{
    "products": {
        "产品文件夹名称": {
            "name": "产品显示名称",
            "description": "产品简短描述",
            "xiaohongshu_link": "https://www.xiaohongshu.com/discovery/item/xxxxx",
            "douyin_link": "https://www.douyin.com/share/video/xxxxx",
            "taobao_link": "https://item.taobao.com/item.htm?id=xxxxx",
            "jingdong_link": "https://item.jd.com/xxxxx.html",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        }
    }
}
```

## 🔧 配置步骤

### 步骤1：查看产品文件夹
图片数据库中的每个子文件夹代表一个产品：
```
E:\python_script\misheng\workflow\product_pic\
├── 产品A\
│   ├── real_001.jpg
│   ├── prop_001.jpg
│   └── deta_001.jpg
├── 产品B\
│   ├── real_001.jpg
│   └── prop_001.jpg
└── ...
```

### 步骤2：编辑配置文件
根据产品文件夹名称，添加对应的链接信息：

```json
{
    "products": {
        "产品A": {
            "name": "产品A全名",
            "description": "产品A的简短描述",
            "xiaohongshu_link": "https://www.xiaohongshu.com/discovery/item/xxxxx",
            "douyin_link": "https://www.douyin.com/share/video/xxxxx",
            "taobao_link": "https://item.taobao.com/item.htm?id=xxxxx",
            "jingdong_link": "https://item.jd.com/xxxxx.html",
            "keywords": ["护肤", "保湿", "温和"]
        },
        "产品B": {
            "name": "产品B全名",
            "description": "产品B的简短描述",
            "xiaohongshu_link": "",
            "douyin_link": "",
            "taobao_link": "https://item.taobao.com/item.htm?id=yyyyy",
            "jingdong_link": "",
            "keywords": ["彩妆", "口红", "持久"]
        }
    }
}
```

## ⚠️ 注意事项

1. **文件夹名称匹配**：JSON中的key必须与产品文件夹名称完全一致
2. **链接可为空**：如果某个平台链接暂未准备好，可以留空字符串 `""`
3. **关键词**：用于文案生成时的标签推荐

## 🚀 立即生效
保存配置文件后，Agent会自动读取并使用这些链接信息。

---
如需进一步帮助，请查看 `docs/social_media_setup.md`
