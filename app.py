import json
import asyncio
import os
from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

LOG_FILE = "/tmp/openclaw/openclaw-runtime.log"

def translate_log(line):
    """Translates raw OpenClaw JSONL logs into structured UI action cards."""
    try:
        raw_data = json.loads(line)
        msg = raw_data.get("1", "")
        meta = raw_data.get("_meta", {})
        level = meta.get("logLevelName", "INFO")
        timestamp = raw_data.get("time", "")

        # Default payload structure
        payload = {
            "time": timestamp,
            "title": "System Heartbeat",
            "icon": "⚙️",
            "color": "gray",
            "desc": msg
        }

        # --- Semantic Mapping Rules ---
        if "run_started" in msg:
            payload.update({"title": "AI Awakening", "icon": "⚡", "color": "blue", "desc": "New instructions received. Initializing workflow..."})
        elif "run_completed" in msg:
            payload.update({"title": "Task Finalized", "icon": "✅", "color": "green", "desc": "All queues cleared. Entering standby mode."})
        elif "pre-prompt" in msg:
            payload.update({"title": "Assembling Context", "icon": "🧠", "color": "indigo", "desc": "Reading history and system prompts. Preparing to think..."})
        elif "tool=browser" in msg:
            payload.update({"title": "Browser Hijack", "icon": "🌐", "color": "blue", "desc": "Invoking headless browser for web operations..."})
        elif "Browser control service ready" in msg:
            payload.update({"title": "Browser Ready", "icon": "🚀", "color": "green", "desc": "Kernel active. Pages are now interactable."})
        elif "tool=exec" in msg:
            payload.update({"title": "Shell Execution", "icon": "💻", "color": "yellow", "desc": "Executing low-level system commands..."})
        elif "isError=true" in msg or level in ["ERROR", "WARN"]:
            err_text = msg.split("error=")[-1] if "error=" in msg else msg
            payload.update({"title": "Execution Blocked", "icon": "⚠️", "color": "red", "desc": err_text})
        elif "lane task done" in msg or "queueDepth" in msg:
            return None # Filter out internal scheduling noise

        return payload
    except Exception:
        return None

async def log_reader():
    if not os.path.exists(LOG_FILE):
        while not os.path.exists(LOG_FILE): await asyncio.sleep(1)
    with open(LOG_FILE, "r") as f:
        f.seek(0, 2)
        while True:
            line = f.readline()
            if not line:
                await asyncio.sleep(0.1)
                continue
            yield line

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    async for line in log_reader():
        action = translate_log(line)
        if action:
            await websocket.send_json(action)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)