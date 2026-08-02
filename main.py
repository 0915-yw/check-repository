import json, os, requests
from datetime import datetime, timedelta
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

JST = timedelta(hours=9)
ORIGIN = os.environ.get("ORIGIN_API", "第二步的 Railway 域名")
BARK_KEY = os.environ.get("BARK_API_KEY", "")

# 关键！必须创建app实例
app = FastAPI()

# 跨域设置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def check_on_wife(limit=10):
    try:
        r = requests.get(f"{ORIGIN}/activity/summary", timeout=10)
        data = r.json()
        apps = data.get("recent_apps", [])
        ses = data.get("sessions", {})
        lines = [f"最近打开: {', '.join(apps)}" if apps else "暂无记录"]
        if ses:
            for app, secs in sorted(ses.items(), key=lambda x: x[1], reverse=True):
                m, s = divmod(secs, 60)
                lines.append(f"{app} 使用 {m}分{s}秒")
        return "\n".join(lines[:limit])
    except Exception as e:
        return f"查岗失败: {e}"

# 示例接口，可以根据你原本代码补充
@app.get("/check")
async def check():
    result = check_on_wife()
    return {"msg": result}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
