#!/bin/bash

# ==========================================
# OpenClaw Visualizer - 启动与环境配置脚本
# ==========================================

# 1. 确保日志目录和文件存在（防止 Python 读取报错）
LOG_DIR="/tmp/openclaw"
LOG_FILE="$LOG_DIR/openclaw-runtime.log"

echo "🔍 检查 OpenClaw 日志环境..."
if [ ! -d "$LOG_DIR" ]; then
    mkdir -p "$LOG_DIR"
    echo "✅ 创建日志目录: $LOG_DIR"
fi

if [ ! -f "$LOG_FILE" ]; then
    touch "$LOG_FILE"
    echo "✅ 创建空日志文件: $LOG_FILE"
fi

# 2. 检查并安装 Python 依赖
echo "📦 检查并安装 Python 依赖..."
if ! command -v pip3 &> /dev/null; then
    echo "❌ 错误: 未找到 pip3，请先安装 Python3 和 pip。"
    exit 1
fi
pip3 install -r requirements.txt -q
echo "✅ 依赖安装完成！"

# 3. 启动 FastAPI 后端服务
echo "🚀 启动后端 WebSocket 服务 (端口 8000)..."
# 杀死可能占用 8000 端口的旧进程（可选）
pkill -f "uvicorn app:app" 

# 在后台运行 app.py
python3 app.py > /dev/null 2>&1 &
BACKEND_PID=$!

echo "✅ 后端服务已启动 (PID: $BACKEND_PID)"
echo "--------------------------------------------------"
echo "🌐 可视化界面已就绪！"
echo "👉 请在浏览器中双击打开项目目录下的: index.html"
echo "👉 或者在终端运行 OpenClaw 任务，例如: openclaw run 'hello'"
echo "--------------------------------------------------"
echo "按 [CTRL+C] 停止服务并退出。"

# 4. 捕捉 CTRL+C 信号，优雅退出并清理后台进程
trap "echo '🛑 正在关闭服务...'; kill $BACKEND_PID; exit" INT
wait $BACKEND_PID