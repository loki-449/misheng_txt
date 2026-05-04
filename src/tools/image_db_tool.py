"""
图片数据库管理工具
功能：扫描产品图片、记录上传历史、管理图片分类
"""
import os
import json
import glob
from typing import List, Dict, Optional
from datetime import datetime
from langchain.tools import tool
from coze_coding_utils.log.write_log import request_context
from coze_coding_utils.runtime_ctx.context import new_context


def _load_image_db_config() -> dict:
    """加载图片数据库配置"""
    workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
    config_path = os.path.join(workspace_path, "data/image_db_config.json")
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        raise RuntimeError(f"无法加载图片数据库配置: {str(e)}")


def _load_upload_records(config: dict) -> dict:
    """加载上传记录"""
    records_path = os.path.join(config["image_db_path"], config["upload_records_file"])
    try:
        if os.path.exists(records_path):
            with open(records_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"images": {}}
    except Exception as e:
        raise RuntimeError(f"无法加载上传记录: {str(e)}")


def _save_upload_records(config: dict, records: dict) -> None:
    """保存上传记录"""
    records_path = os.path.join(config["image_db_path"], config["upload_records_file"])
    with open(records_path, 'w', encoding='utf-8') as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


@tool
def list_products() -> str:
    """
    列出图片数据库中所有可用的产品。
    
    返回格式：
    - 产品名称列表
    - 每个产品的图片统计
    - 图片类型分布（实物图/宣传图/产品图）
    
    使用场景：当用户想要了解有哪些产品可以选择时使用
    """
    ctx = request_context.get() or new_context(method="list_products")
    
    try:
        config = _load_image_db_config()
        image_db_path = config["image_db_path"]
        
        # 检查路径是否存在
        if not os.path.exists(image_db_path):
            return f"❌ 图片数据库路径不存在: {image_db_path}\n\n请检查 config/image_db_config.json 中的 image_db_path 配置是否正确。"
        
        # 扫描产品文件夹
        product_folders = []
        for item in os.listdir(image_db_path):
            item_path = os.path.join(image_db_path, item)
            if os.path.isdir(item_path):
                # 统计该产品下的图片数量
                images = {
                    "real": [],
                    "prop": [],
                    "deta": []
                }
                for ext in config["supported_formats"]:
                    for img_path in glob.glob(os.path.join(item_path, f"*{ext}")):
                        img_name = os.path.basename(img_path).lower()
                        if img_name.startswith("real_"):
                            images["real"].append(os.path.basename(img_path))
                        elif img_name.startswith("prop_"):
                            images["prop"].append(os.path.basename(img_path))
                        elif img_name.startswith("deta_"):
                            images["deta"].append(os.path.basename(img_path))
                
                total_images = len(images["real"]) + len(images["prop"]) + len(images["deta"])
                product_folders.append({
                    "name": item,
                    "total": total_images,
                    "real_count": len(images["real"]),
                    "prop_count": len(images["prop"]),
                    "deta_count": len(images["deta"]),
                    "images": images
                })
        
        if not product_folders:
            return f"📭 图片数据库为空\n路径: {image_db_path}\n\n请在该路径下创建产品文件夹，并按命名规范放置图片。"
        
        # 格式化输出
        result = f"📦 **图片数据库产品列表**\n\n"
        result += f"📁 数据库路径: `{image_db_path}`\n\n"
        result += f"总计 **{len(product_folders)}** 个产品\n\n"
        result += "---\n\n"
        
        for i, product in enumerate(product_folders, 1):
            result += f"### {i}. {product['name']}\n"
            result += f"- 📊 总图片数: {product['total']}\n"
            result += f"  - 🖼️ 实物图 (real_): {product['real_count']} 张\n"
            result += f"  - 📣 宣传图 (prop_): {product['prop_count']} 张\n"
            result += f"  - 📋 产品图 (deta_): {product['deta_count']} 张\n"
            result += "\n"
        
        return result
        
    except Exception as e:
        return f"❌ 查询产品列表失败: {str(e)}"


@tool
def list_product_images(product_name: str) -> str:
    """
    列出指定产品的所有图片详情。
    
    参数:
    - product_name: 产品文件夹名称（精确匹配）
    
    返回：
    - 图片完整列表
    - 每张图片的上传历史记录
    - 建议的配图顺序
    """
    ctx = request_context.get() or new_context(method="list_product_images")
    
    if not product_name:
        return "❌ 请提供产品名称"
    
    try:
        config = _load_image_db_config()
        records = _load_upload_records(config)
        
        product_path = os.path.join(config["image_db_path"], product_name)
        
        if not os.path.exists(product_path):
            available = [p for p in os.listdir(config["image_db_path"]) 
                        if os.path.isdir(os.path.join(config["image_db_path"], p))]
            return f"❌ 产品 '{product_name}' 不存在\n\n可用产品: {', '.join(available) if available else '无'}"
        
        # 扫描图片
        all_images = []
        for ext in config["supported_formats"]:
            for img_path in glob.glob(os.path.join(product_path, f"*{ext}")):
                img_name = os.path.basename(img_path)
                img_lower = img_name.lower()
                
                # 分类
                img_type = "other"
                type_cn = "其他"
                if img_lower.startswith("real_"):
                    img_type = "real"
                    type_cn = "实物图"
                elif img_lower.startswith("prop_"):
                    img_type = "prop"
                    type_cn = "宣传图"
                elif img_lower.startswith("deta_"):
                    img_type = "deta"
                    type_cn = "产品图"
                
                # 获取上传记录
                upload_history = records["images"].get(img_name, [])
                
                all_images.append({
                    "name": img_name,
                    "type": img_type,
                    "type_cn": type_cn,
                    "path": img_path,
                    "upload_count": len(upload_history),
                    "upload_history": upload_history
                })
        
        if not all_images:
            return f"📭 产品 '{product_name}' 下暂无图片\n\n路径: {product_path}"
        
        # 按类型分组
        by_type = {"real": [], "prop": [], "deta": [], "other": []}
        for img in all_images:
            by_type[img["type"]].append(img)
        
        # 格式化输出
        result = f"🖼️ **产品图片详情: {product_name}**\n\n"
        result += f"📁 路径: `{product_path}`\n"
        result += f"📊 总计: {len(all_images)} 张图片\n\n"
        
        type_names = {"real": "实物图", "prop": "宣传图", "deta": "产品图", "other": "其他图片"}
        
        for img_type in ["prop", "real", "deta", "other"]:
            if by_type[img_type]:
                result += f"---\n### {type_names[img_type]} ({len(by_type[img_type])}张)\n\n"
                for img in sorted(by_type[img_type], key=lambda x: x["name"]):
                    result += f"- `{img['name']}`"
                    if img["upload_count"] > 0:
                        platforms = [h["platform"] for h in img["upload_history"]]
                        result += f" - 已上传至: {', '.join(platforms)} ({img['upload_count']}次)"
                    else:
                        result += " - ⭐ 尚未使用"
                    result += "\n"
        
        return result
        
    except Exception as e:
        return f"❌ 查询产品图片失败: {str(e)}"


@tool
def get_upload_history(product_name: Optional[str] = None, image_name: Optional[str] = None) -> str:
    """
    查询图片上传历史记录。
    
    参数:
    - product_name: 可选，产品名称（过滤特定产品）
    - image_name: 可选，图片名称（精确查询单张图片）
    
    返回：
    - 上传记录列表
    - 包含平台、时间、发布链接等信息
    """
    ctx = request_context.get() or new_context(method="get_upload_history")
    
    try:
        config = _load_image_db_config()
        records = _load_upload_records(config)
        
        result = "📋 **图片上传历史记录**\n\n"
        
        if not records["images"]:
            result += "暂无上传记录"
            return result
        
        filtered_records = []
        
        for img_name, history in records["images"].items():
            # 如果指定了产品名称，需要匹配
            if product_name:
                img_path = os.path.join(config["image_db_path"], product_name, img_name)
                if not os.path.exists(img_path):
                    continue
            
            # 如果指定了图片名称，需要匹配
            if image_name and img_name != image_name:
                continue
            
            for h in history:
                filtered_records.append({
                    "image": img_name,
                    "product": product_name or "未知",
                    **h
                })
        
        if not filtered_records:
            result += "未找到匹配的上传记录"
            return result
        
        # 按时间倒序
        filtered_records.sort(key=lambda x: x.get("upload_time", ""), reverse=True)
        
        result += f"共 {len(filtered_records)} 条记录\n\n"
        
        for i, record in enumerate(filtered_records[:20], 1):
            result += f"### {i}. {record['image']}\n"
            result += f"- 平台: {record['platform']}\n"
            result += f"- 时间: {record.get('upload_time', '未知')}\n"
            if record.get("publish_url"):
                result += f"- 链接: {record['publish_url']}\n"
            if record.get("title"):
                result += f"- 标题: {record['title']}\n"
            result += "\n"
        
        if len(filtered_records) > 20:
            result += f"\n... 还有 {len(filtered_records) - 20} 条记录"
        
        return result
        
    except Exception as e:
        return f"❌ 查询上传历史失败: {str(e)}"


def record_upload(product_name: str, image_name: str, platform: str, 
                  publish_url: Optional[str] = None, title: Optional[str] = None) -> bool:
    """
    记录图片上传信息到上传记录。
    
    参数:
    - product_name: 产品名称
    - image_name: 图片名称
    - platform: 发布平台
    - publish_url: 发布后的链接
    - title: 文案标题
    
    返回:
    - 是否记录成功
    """
    try:
        config = _load_image_db_config()
        records = _load_upload_records(config)
        
        # 初始化图片记录
        if image_name not in records["images"]:
            records["images"][image_name] = []
        
        # 添加新记录
        new_record = {
            "platform": platform,
            "upload_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "product": product_name
        }
        
        if publish_url:
            new_record["publish_url"] = publish_url
        if title:
            new_record["title"] = title
        
        records["images"][image_name].append(new_record)
        
        _save_upload_records(config, records)
        return True
        
    except Exception as e:
        print(f"记录上传失败: {str(e)}")
        return False


def get_product_link(product_name: str) -> Dict[str, str]:
    """
    获取产品的购买链接。
    
    参数:
    - product_name: 产品名称
    
    返回:
    - 各平台的购买链接字典
    """
    try:
        workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
        config_path = os.path.join(workspace_path, "data/product_links_config.json")
        
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        return config.get("products", {}).get(product_name, {})
        
    except Exception:
        return {}
