# 🦞 OpenClaw Visualizer

> **A real-time, sidecar dashboard for the [OpenClaw](https://github.com/openclaw/openclaw) AI ecosystem.**

---

## 🌍 Language / 语言

- [English](#english)
- [中文说明](#中文)

---

<a name="english"></a>
## 🇺🇸 English

This tool provides a high-fidelity visual pipeline for OpenClaw's internal actions by parsing runtime logs. It translates raw JSON debug data into a human-readable "Command Center" UI.

### ✨ Key Features

- **Zero-Invasive:** Runs as a sidecar process. No modifications to OpenClaw core are required.
- **Real-time Pipeline:** Visualizes "Awakening", "Browser Hijacking", "Tool Use", and "Reasoning" steps.
- **Safety Monitoring:** Instantly flags API rate limits or execution errors in glowing red.

### 🛠️ Quick Start

1. **Configure OpenClaw:** Enable file logging in `~/.openclaw/openclaw.json`:

   ```json
   "logging": { "level": "debug", "file": "/tmp/openclaw/openclaw-runtime.log" }
   ```

2. **Launch:**

   ```bash
   chmod +x start.sh
   ./start.sh
   ```

3. **Visualize:** Open `index.html` in your browser.

---

<a name="中文"></a>
## 🇨🇳 中文

本工具通过解析 OpenClaw 的运行日志，为 AI 的内部执行过程提供高保真的实时流水线。它将原始的 JSON 调试数据转化为直观的「指挥中心」界面。

### ✨ 核心特性

- **零侵入性：** 以旁路进程运行。无需修改 OpenClaw 核心代码，不影响 AI 运行。
- **实时流水线：** 可视化「AI 觉醒」「浏览器接管」「工具调用」和「逻辑推理」全过程。
- **安全监控：** 实时通过红色高亮反馈 API 频率限制或执行错误。

### 🛠️ 快速上手

1. **配置 OpenClaw：** 在 `~/.openclaw/openclaw.json` 中开启日志：

   ```json
   "logging": { "level": "debug", "file": "/tmp/openclaw/openclaw-runtime.log" }
   ```

2. **启动：**

   ```bash
   chmod +x start.sh
   ./start.sh
   ```

3. **查看：** 在浏览器中打开 `index.html` 即可看到效果。

---

### ✅ Final Check & Next Step

1. **Run `./start.sh`** one more time to ensure everything is initialized correctly.
2. **Verify the UI:** The header should now proudly say **OpenClaw Action Pipeline**.
3. **Check logs:** Any API errors should now appear as **Execution Blocked** in a striking red card.

**Now that the visualization is complete, would you like to move on to the 3D Robot integration?** We can start by adding a simple 3D claw to the right side of your dashboard that moves when a "Browser Hijack" or "Shell Execution" event is detected!

---

*Created with Passion & Vibe Coding.*
