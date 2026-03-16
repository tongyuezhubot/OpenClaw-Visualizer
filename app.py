import json
import asyncio
import os
from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 允许跨域
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

LOG_FILE = "/tmp/openclaw/openclaw-runtime.log"

async def log_reader():
    """异步迭代日志新行"""
    if not os.path.exists(LOG_FILE):
        # 初始等待文件创建
        while not os.path.exists(LOG_FILE):
            await asyncio.sleep(1)
            
    with open(LOG_FILE, "r") as f:
        f.seek(0, 2)  # 移到末尾
        while True:
            line = f.readline()
            if not line:
                await asyncio.sleep(0.1)
                continue
            yield line

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("🚀 可视化端已连接")
    
    async for line in log_reader():
        try:
            raw_data = json.loads(line)
            # 解析 OpenClaw 特有的日志结构
            msg = raw_data.get("1", "")
            meta = raw_data.get("_meta", {})
            level = meta.get("logLevelName", "INFO")
            timestamp = raw_data.get("time", "")

            # 结构化输出
            payload = {
                "time": timestamp,
                "level": level,
                "message": msg,
                "subsystem": meta.get("name", "core"),
                "status": "success" if level != "ERROR" else "error"
            }
            
            # 过滤噪音（可选，只发送有意义的动作）
            if msg:
                await websocket.send_json(payload)
        except Exception as e:
            print(f"解析错误: {e}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)