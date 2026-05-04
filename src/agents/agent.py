"""
账号运营助手 Agent
功能：
1. 根据产品图片自动生成多版本营销文案
2. 管理本地图片数据库，记录上传历史
3. 将图文内容发布到小红书、抖音等平台
4. 为图文稿件附加产品购买链接
"""
import os
import json
from typing import List, Annotated, Optional, Dict, Any, Sequence
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langgraph.graph import MessagesState
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage, HumanMessage, SystemMessage, AIMessage, BaseMessage
from coze_coding_utils.runtime_ctx.context import default_headers, Context, new_context
from storage.memory.memory_saver import get_memory_saver

from tools.image_db_tool import list_products, list_product_images, get_upload_history
from tools.social_media_tool import publish_to_xiaohongshu, publish_to_douyin, check_platform_status

LLM_CONFIG = "config/agent_llm_config.json"
MAX_MESSAGES = 40


def _get_text_content(content: Any) -> str:
    """安全获取文本内容"""
    if isinstance(content, str):
        return content
    elif isinstance(content, list):
        if content and isinstance(content[0], str):
            return " ".join(content)
        else:
            return " ".join(
                item.get("text", "") 
                for item in content 
                if isinstance(item, dict) and item.get("type") == "text"
            )
    return str(content)


def _windowed_messages(old: List[BaseMessage], new: List[BaseMessage]) -> List[BaseMessage]:
    """滑动窗口: 只保留最近 MAX_MESSAGES 条消息"""
    combined: List[BaseMessage] = list(add_messages(old, new))
    return combined[-MAX_MESSAGES:] if len(combined) > MAX_MESSAGES else combined


class AgentState(MessagesState):
    messages: Annotated[List[AnyMessage], _windowed_messages]


def build_agent(ctx: Optional[Context] = None):
    """
    构建账号运营助手 Agent
    
    参数:
    - ctx: 请求上下文，用于链路追踪
    
    返回:
    - 配置好的 Agent 实例
    """
    workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
    config_path = os.path.join(workspace_path, LLM_CONFIG)
    
    # 加载配置
    with open(config_path, 'r', encoding='utf-8') as f:
        cfg = json.load(f)
    
    # 初始化 LLM
    api_key = os.getenv("COZE_WORKLOAD_IDENTITY_API_KEY")
    base_url = os.getenv("COZE_INTEGRATION_MODEL_BASE_URL")
    
    llm = ChatOpenAI(
        model=cfg['config'].get("model"),
        api_key=api_key,
        base_url=base_url,
        temperature=cfg['config'].get('temperature', 0.7),
        streaming=True,
        timeout=cfg['config'].get('timeout', 600),
        extra_body={
            "thinking": {
                "type": cfg['config'].get('thinking', 'disabled')
            }
        },
        default_headers=default_headers(ctx) if ctx else {}
    )
    
    # 注册工具
    tools = [
        list_products,
        list_product_images,
        get_upload_history,
        publish_to_xiaohongshu,
        publish_to_douyin,
        check_platform_status
    ]
    
    # 构建 Agent
    agent = create_agent(
        model=llm,
        system_prompt=cfg.get("sp"),
        tools=tools,
        checkpointer=get_memory_saver(),
        state_schema=AgentState,
    )
    
    return agent


def generate_copywriting(product_name: str, product_info: Optional[str] = None) -> str:
    """
    根据产品生成多版本营销文案。
    这个函数会被 Agent 调用来生成文案。
    
    参数:
    - product_name: 产品名称
    - product_info: 可选，产品补充信息（描述、特点等）
    
    返回:
    - 多版本文案内容
    """
    from coze_coding_dev_sdk import LLMClient
    from langchain_core.messages import HumanMessage
    
    ctx = new_context(method="generate_copywriting")
    client = LLMClient(ctx=ctx)
    
    prompt = f"""你是一位专业的社交媒体内容创作者，擅长为美妆/护肤产品撰写吸引人的营销文案。

请为产品「{product_name}」生成5个不同风格的文案版本：

1. **种草安利型** - 真实分享使用感受，强调产品优点
2. **产品测评型** - 客观分析产品成分、功效、适用人群
3. **故事叙述型** - 融入生活场景，引发情感共鸣
4. **优惠促销型** - 突出性价比，配合限时优惠
5. **日常分享型** - 轻松自然，像是朋友推荐

每个版本需要包含：
- 文案标题（15字以内）
- 正文内容（100-200字）
- 推荐话题标签（3-5个）
- 建议配图说明

请用 Markdown 格式输出。"""
    
    if product_info:
        prompt += f"\n\n产品补充信息：{product_info}"
    
    messages = [HumanMessage(content=prompt)]
    
    response = client.invoke(
        messages=messages,
        model="doubao-seed-1-6-251015",
        temperature=0.8
    )
    
    return _get_text_content(response.content)
