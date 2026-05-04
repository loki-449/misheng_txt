#!/bin/bash
# 快速下载脚本 - 在本地电脑上运行此脚本下载项目
# 使用方法：复制此脚本内容到本地电脑，运行即可

echo "=========================================="
echo "  账号运营助手 Agent - 快速下载"
echo "=========================================="
echo ""

# 获取服务器信息
read -p "请输入服务器 IP 或主机名: " SERVER_HOST
read -p "请输入用户名: " SERVER_USER

# 远程文件路径
REMOTE_FILE="/tmp/account_operator_agent_20260504_152034.tar.gz"
LOCAL_DIR="${HOME}/Downloads"

echo ""
echo "=========================================="
echo "  开始下载..."
echo "=========================================="
echo ""

# 创建本地目录
mkdir -p "$LOCAL_DIR"

# 下载文件
scp "${SERVER_USER}@${SERVER_HOST}:${REMOTE_FILE}" "$LOCAL_DIR/"

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "  ✅ 下载成功！"
    echo "=========================================="
    echo ""
    echo "📦 文件已保存到："
    echo "   $LOCAL_DIR/account_operator_agent_20260504_152034.tar.gz"
    echo ""
    echo "📝 下一步操作："
    echo ""
    echo "1. 解压文件："
    echo "   cd ~/Downloads"
    echo "   tar -xzf account_operator_agent_20260504_152034.tar.gz"
    echo ""
    echo "2. 进入目录："
    echo "   cd account_operator_agent"
    echo ""
    echo "3. 安装依赖："
    echo "   uv sync"
    echo ""
    echo "4. 运行项目："
    echo "   bash scripts/local_run.sh -m flow"
    echo ""
    echo "=========================================="
else
    echo ""
    echo "❌ 下载失败，请检查服务器连接和文件路径"
    echo ""
fi
