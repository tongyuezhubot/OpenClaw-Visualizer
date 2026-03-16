# 🦞 OpenClaw Visualizer (旁路动作可视化面板)

An elegant, real-time dashboard for visualizing [OpenClaw](https://github.com/openclaw/openclaw) agent actions and execution pipelines.

OpenClaw Visualizer 作为一个轻量级的“旁路监听器 (Sidecar)”，通过实时截获 OpenClaw 的底层 Debug 日志，将 AI 的黑盒思考过程和工具调用动作转化为类似 GitHub Actions 的精美流水线卡片。

## ✨ 特性 (Features)
* **零侵入性 (Zero-Intrusion):** 无需修改 OpenClaw 核心代码，不作为插件运行，绝不影响 AI 主进程。
* **极低延迟 (Low Latency):** 基于 FastAPI 和 WebSocket 的异步数据流。
* **直观呈现 (Clear UI):** Tailwind CSS 打造的暗黑极客风格，自动区分思考 (`Thought`)、动作 (`Action`) 和报错 (`Error`)。

## 🚀 快速开始 (Quick Start)

### 1. 配置 OpenClaw
在运行本工具前，请确保您的 OpenClaw 开启了文件日志输出。编辑 `~/.openclaw/openclaw.json`，确保包含以下配置：

\`\`\`json
{
  "logging": {
    "level": "debug", 
    "file": "/tmp/openclaw/openclaw-runtime.log"
  }
}
\`\`\`

### 2. 启动可视化器
克隆本仓库后，直接运行一键启动脚本：

\`\`\`bash
git clone https://github.com/yourusername/openclaw-visualizer.git
cd openclaw-visualizer

# 赋予脚本执行权限
chmod +x start.sh

# 一键安装依赖并启动服务
./start.sh
\`\`\`

### 3. 查看效果
1. 在浏览器中打开本地的 `index.html` 文件。
2. 开启一个新的终端标签页，执行任意 OpenClaw 任务（例如 `openclaw run "检查飞书日程"`）。
3. 切回浏览器，享受实时动作流水线的视觉盛宴！

## 📂 目录结构 (Structure)
* `app.py`: FastAPI 后端，负责解析 `.log` 文件并通过 WebSocket 广播 JSON 数据。
* `index.html`: 前端界面，负责接收 WebSocket 信号并动态渲染 DOM。
* `start.sh`: 环境校验与启动脚手架。

## 🛠️ 下一步计划 (Roadmap)
- [x] 实时动作流水线展示
- [ ] 实体/3D 机器人形象同步联动 (Three.js)
- [ ] 动作状态的回溯与录像功能

---
*Powered by Vibe Coding.*