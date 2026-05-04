#!/bin/bash
# 项目打包脚本 - 将项目导出到本地
# 使用方法：bash scripts/export_project.sh

set -eo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
OUTPUT_NAME="account_operator_agent"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

echo "=========================================="
echo "  账号运营助手 Agent - 项目导出工具"
echo "=========================================="
echo ""

# 切换到项目根目录
cd "$PROJECT_ROOT"

# 创建临时导出目录
TEMP_DIR="/tmp/${OUTPUT_NAME}_${TIMESTAMP}"
EXPORT_DIR="${TEMP_DIR}/${OUTPUT_NAME}"
mkdir -p "$EXPORT_DIR"

echo "[1/6] 创建导出目录..."
echo "      导出路径: $EXPORT_DIR"

# 定义需要导出的文件/目录
echo "[2/6] 复制核心项目文件..."

# 复制配置文件
mkdir -p "$EXPORT_DIR/config"
cp config/agent_llm_config.json "$EXPORT_DIR/config/"

# 复制数据配置
mkdir -p "$EXPORT_DIR/data"
cp data/image_db_config.json "$EXPORT_DIR/data/"
cp data/product_links_config.json "$EXPORT_DIR/data/"
cp data/social_media_config.json "$EXPORT_DIR/data/"

# 复制源代码
mkdir -p "$EXPORT_DIR/src/agents"
cp src/agents/agent.py "$EXPORT_DIR/src/agents/"
cp src/agents/__init__.py "$EXPORT_DIR/src/agents/"

mkdir -p "$EXPORT_DIR/src/tools"
cp src/tools/image_db_tool.py "$EXPORT_DIR/src/tools/"
cp src/tools/social_media_tool.py "$EXPORT_DIR/src/tools/"
cp src/tools/__init__.py "$EXPORT_DIR/src/tools/"

# 复制主入口和存储
cp src/main.py "$EXPORT_DIR/src/"
cp -r src/storage "$EXPORT_DIR/src/"
cp -r src/graphs "$EXPORT_DIR/src/"

# 复制脚本
mkdir -p "$EXPORT_DIR/scripts"
cp scripts/local_run.sh "$EXPORT_DIR/scripts/"
cp scripts/http_run.sh "$EXPORT_DIR/scripts/"
cp scripts/load_env.sh "$EXPORT_DIR/scripts/"
cp scripts/load_env.py "$EXPORT_DIR/scripts/"

# 复制文档
mkdir -p "$EXPORT_DIR/docs"
cp docs/*.md "$EXPORT_DIR/docs/"

# 复制配置文件
cp pyproject.toml "$EXPORT_DIR/"
cp uv.lock "$EXPORT_DIR/"
cp README.md "$EXPORT_DIR/"

echo "[3/6] 创建项目说明文件..."

# 创建 README 文件
cat > "$EXPORT_DIR/README.md" << 'EOF'
# 账号运营助手 Agent

专业的社交媒体账号运营助手，支持产品图片管理、营销文案生成、多平台内容发布。

## 🚀 快速开始

### 1. 安装依赖
```bash
uv sync
```

### 2. 配置项目
- 编辑 `data/image_db_config.json`，配置图片数据库路径
- 编辑 `data/product_links_config.json`，配置产品链接
- （可选）编辑 `data/social_media_config.json`，配置社交媒体 API

详细配置说明请查看 `docs/` 目录下的文档。

### 3. 运行项目
```bash
# 交互式对话模式
bash scripts/local_run.sh -m flow

# HTTP 服务模式
bash scripts/http_run.sh -m http -p 5000
```

## 📁 项目结构

```
.
├── config/                 # Agent 配置
├── data/                  # 数据配置
├── docs/                  # 文档
├── scripts/               # 运行脚本
└── src/
    ├── agents/           # Agent 核心
    ├── tools/             # 工具集
    └── main.py           # 入口
```

## 📖 详细文档

- `docs/quick_start.md` - 快速开始指南
- `docs/local_deployment.md` - 本地部署指南
- `docs/deployment_checklist.md` - 部署检查清单
- `docs/product_links_guide.md` - 产品链接配置说明
- `docs/social_media_setup.md` - 社交媒体集成指南
EOF

echo "[4/6] 创建空目录..."
# 创建空目录（保持目录结构）
mkdir -p "$EXPORT_DIR/assets"

echo "[5/6] 打包项目..."
cd /tmp
tar -czf "${OUTPUT_NAME}_${TIMESTAMP}.tar.gz" -C /tmp "${OUTPUT_NAME}_${TIMESTAMP}/${OUTPUT_NAME}"

echo "[6/6] 清理临时文件..."
rm -rf "$TEMP_DIR"

echo ""
echo "=========================================="
echo "  ✅ 导出完成！"
echo "=========================================="
echo ""
echo "📦 导出文件位置："
echo "   /tmp/${OUTPUT_NAME}_${TIMESTAMP}.tar.gz"
echo ""
echo "📋 文件大小："
ls -lh "/tmp/${OUTPUT_NAME}_${TIMESTAMP}.tar.gz" | awk '{print "   " $5}'
echo ""
echo "📝 下一步操作："
echo "   1. 下载压缩包到本地"
echo "   2. 解压：tar -xzf ${OUTPUT_NAME}_${TIMESTAMP}.tar.gz"
echo "   3. 进入目录：cd ${OUTPUT_NAME}"
echo "   4. 安装依赖：uv sync"
echo "   5. 运行项目：bash scripts/local_run.sh -m flow"
echo ""
echo "=========================================="
