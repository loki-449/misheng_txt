"""
社交媒体发布工具
功能：通过 Coze 工作流发布内容到小红书、抖音等平台
"""
import os
import json
import httpx
from typing import List, Optional, Dict
from langchain.tools import tool
from coze_coding_utils.log.write_log import request_context
from coze_coding_utils.runtime_ctx.context import new_context
from tools.image_db_tool import record_upload


def _load_social_media_config() -> dict:
    """加载社交媒体配置"""
    workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
    config_path = os.path.join(workspace_path, "data/social_media_config.json")
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {"xiaohongshu": {"enabled": False}, "douyin": {"enabled": False}}


def _load_product_links(product_name: str) -> Dict[str, str]:
    """加载产品链接配置"""
    workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
    config_path = os.path.join(workspace_path, "data/product_links_config.json")
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
            return config.get("products", {}).get(product_name, {})
    except Exception:
        return {}


def _call_coze_workflow(workflow_id: str, api_token: str, parameters: dict) -> dict:
    """
    调用 Coze 工作流
    
    参数:
    - workflow_id: 工作流 ID
    - api_token: API Token
    - parameters: 工作流输入参数
    
    返回:
    - API 响应结果
    """
    base_url = os.getenv("COZE_API_BASE_URL", "https://api.coze.cn")
    url = f"{base_url}/v1/workflows/RUN"
    
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "workflow_id": workflow_id,
        "parameters": parameters
    }
    
    try:
        with httpx.Client(timeout=120.0) as client:
            response = client.post(url, headers=headers, json=payload)
            response.raise_for_status()
            return response.json()
    except httpx.HTTPStatusError as e:
        return {
            "success": False,
            "error": f"HTTP错误: {e.response.status_code}",
            "detail": e.response.text
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"请求失败: {str(e)}"
        }


@tool
def publish_to_xiaohongshu(
    product_name: str,
    title: str,
    content: str,
    image_names: List[str],
    tags: Optional[List[str]] = None
) -> str:
    """
    将图文内容发布到小红书平台。
    
    参数:
    - product_name: 产品名称（用于定位图片和产品链接）
    - title: 文案标题
    - content: 文案正文内容
    - image_names: 要使用的图片名称列表（从 list_product_images 获取）
    - tags: 可选，推荐话题标签列表
    
    返回:
    - 发布状态和结果
    - 如果成功，返回发布链接
    """
    ctx = request_context.get() or new_context(method="publish_to_xiaohongshu")
    
    try:
        # 加载配置
        config = _load_social_media_config()
        xhs_config = config.get("xiaohongshu", {})
        
        if not xhs_config.get("enabled", False):
            return (
                "⚠️ **小红书集成未配置**\n\n"
                "请完成以下配置后重试：\n"
                "1. 在 Coze 平台创建小红书发布工作流\n"
                "2. 编辑 `config/social_media_config.json` 文件\n"
                "3. 填入 workflow_id、api_token 等信息\n"
                "4. 将 enabled 设置为 true\n\n"
                "详细配置说明请查看：`docs/social_media_setup.md`"
            )
        
        # 检查配置完整性
        if not xhs_config.get("workflow_id"):
            return "❌ 小红书配置不完整：缺少 workflow_id"
        if not xhs_config.get("api_token"):
            return "❌ 小红书配置不完整：缺少 api_token"
        
        # 获取图片路径
        from tools.image_db_tool import _load_image_db_config
        img_config = _load_image_db_config()
        product_path = os.path.join(img_config["image_db_path"], product_name)
        
        image_paths = []
        for img_name in image_names:
            img_path = os.path.join(product_path, img_name)
            if os.path.exists(img_path):
                image_paths.append(img_path)
            else:
                return f"❌ 图片不存在: {img_name}\n\n产品路径: {product_path}"
        
        # 获取产品链接
        product_links = _load_product_links(product_name)
        product_link = product_links.get("xiaohongshu_link", "")
        
        # 准备工作流参数
        workflow_params = {
            "title": title,
            "content": content,
            "images": image_paths,
            "product_link": product_link,
            "tags": tags or [],
            "product_name": product_name
        }
        
        # 调用工作流
        result = _call_coze_workflow(
            workflow_id=xhs_config["workflow_id"],
            api_token=xhs_config["api_token"],
            parameters=workflow_params
        )
        
        if result.get("success") is False or result.get("code") != 0:
            error_msg = result.get("error", result.get("message", "未知错误"))
            return f"❌ **小红书发布失败**\n\n错误: {error_msg}"
        
        # 获取发布结果
        data = result.get("data", {})
        publish_url = data.get("publish_url", "")
        
        # 记录上传历史
        for img_name in image_names:
            record_upload(product_name, img_name, "小红书", publish_url, title)
        
        # 格式化输出
        output = "✅ **小红书发布成功！**\n\n"
        output += f"📌 标题: {title}\n"
        output += f"📦 产品: {product_name}\n"
        output += f"🖼️ 使用图片: {len(image_names)} 张\n"
        
        if publish_url:
            output += f"\n🔗 发布链接: {publish_url}"
        else:
            output += "\n⚠️ 发布成功，但未获取到发布链接"
        
        return output
        
    except Exception as e:
        return f"❌ **小红书发布异常**\n\n{str(e)}"


@tool
def publish_to_douyin(
    product_name: str,
    title: str,
    content: str,
    image_names: List[str],
    tags: Optional[List[str]] = None
) -> str:
    """
    将图文内容发布到抖音平台。
    
    参数:
    - product_name: 产品名称（用于定位图片和产品链接）
    - title: 文案标题
    - content: 文案正文内容
    - image_names: 要使用的图片名称列表
    - tags: 可选，推荐话题标签列表
    
    返回:
    - 发布状态和结果
    """
    ctx = request_context.get() or new_context(method="publish_to_douyin")
    
    try:
        # 加载配置
        config = _load_social_media_config()
        dy_config = config.get("douyin", {})
        
        if not dy_config.get("enabled", False):
            return (
                "⚠️ **抖音集成未配置**\n\n"
                "请完成以下配置后重试：\n"
                "1. 在 Coze 平台创建抖音发布工作流（可选）\n"
                "2. 或直接配置抖音开放平台 API\n"
                "3. 编辑 `config/social_media_config.json` 文件\n"
                "4. 填入相应的凭证信息\n"
                "5. 将 enabled 设置为 true\n\n"
                "详细配置说明请查看：`docs/social_media_setup.md`"
            )
        
        # 检查配置完整性
        if not dy_config.get("workflow_id"):
            return "❌ 抖音配置不完整：缺少 workflow_id"
        if not dy_config.get("api_token"):
            return "❌ 抖音配置不完整：缺少 api_token"
        
        # 获取图片路径
        from tools.image_db_tool import _load_image_db_config
        img_config = _load_image_db_config()
        product_path = os.path.join(img_config["image_db_path"], product_name)
        
        image_paths = []
        for img_name in image_names:
            img_path = os.path.join(product_path, img_name)
            if os.path.exists(img_path):
                image_paths.append(img_path)
            else:
                return f"❌ 图片不存在: {img_name}\n\n产品路径: {product_path}"
        
        # 获取产品链接
        product_links = _load_product_links(product_name)
        product_link = product_links.get("douyin_link", "")
        
        # 准备工作流参数
        workflow_params = {
            "title": title,
            "content": content,
            "images": image_paths,
            "product_link": product_link,
            "tags": tags or [],
            "product_name": product_name
        }
        
        # 调用工作流
        result = _call_coze_workflow(
            workflow_id=dy_config["workflow_id"],
            api_token=dy_config["api_token"],
            parameters=workflow_params
        )
        
        if result.get("success") is False or result.get("code") != 0:
            error_msg = result.get("error", result.get("message", "未知错误"))
            return f"❌ **抖音发布失败**\n\n错误: {error_msg}"
        
        # 获取发布结果
        data = result.get("data", {})
        publish_url = data.get("publish_url", "")
        
        # 记录上传历史
        for img_name in image_names:
            record_upload(product_name, img_name, "抖音", publish_url, title)
        
        # 格式化输出
        output = "✅ **抖音发布成功！**\n\n"
        output += f"📌 标题: {title}\n"
        output += f"📦 产品: {product_name}\n"
        output += f"🖼️ 使用图片: {len(image_names)} 张\n"
        
        if publish_url:
            output += f"\n🔗 发布链接: {publish_url}"
        else:
            output += "\n⚠️ 发布成功，但未获取到发布链接"
        
        return output
        
    except Exception as e:
        return f"❌ **抖音发布异常**\n\n{str(e)}"


@tool
def check_platform_status() -> str:
    """
    检查各社交媒体平台的集成状态。
    
    返回:
    - 各平台的配置状态
    - 未配置平台的配置指引
    """
    try:
        config = _load_social_media_config()
        
        result = "🔍 **社交媒体平台集成状态**\n\n"
        
        # 小红书
        xhs = config.get("xiaohongshu", {})
        if xhs.get("enabled", False):
            status = "✅ 已配置"
            if xhs.get("workflow_id"):
                status += f"\n   工作流ID: `{xhs['workflow_id'][:20]}...`"
        else:
            status = "⚠️ 未配置"
        
        result += f"### 🟠 小红书\n{status}\n\n"
        
        # 抖音
        dy = config.get("douyin", {})
        if dy.get("enabled", False):
            status = "✅ 已配置"
            if dy.get("workflow_id"):
                status += f"\n   工作流ID: `{dy['workflow_id'][:20]}...`"
        else:
            status = "⚠️ 未配置"
        
        result += f"### 🔴 抖音\n{status}\n\n"
        
        # 检查是否有未配置的
        not_configured = []
        if not xhs.get("enabled", False):
            not_configured.append("小红书")
        if not dy.get("enabled", False):
            not_configured.append("抖音")
        
        if not_configured:
            result += "---\n\n"
            result += "📝 **配置指南**\n\n"
            result += f"未配置平台: {', '.join(not_configured)}\n\n"
            result += "请查看 `docs/social_media_setup.md` 了解如何配置。"
        
        return result
        
    except Exception as e:
        return f"❌ **检查平台状态失败**\n\n{str(e)}"
