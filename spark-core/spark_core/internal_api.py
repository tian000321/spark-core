"""
星火科技内部 API 层
供 Node.js 后端通过 localhost 调用
星是规则，火是相信。
"""

from fastapi import FastAPI, Query
from pydantic import BaseModel
from typing import Optional
from datetime import datetime, timezone

app = FastAPI(title="Spark Internal API")

# ── 模拟数据（后续接入 spark_core 确定性引擎）──

@app.get("/internal/trust/aggregate")
async def trust_aggregate(user_id: Optional[str] = Query(None), period: str = "30d"):
    """聚合 Aura 与 Spark One 的信任数据"""
    return {
        "total_compensations": 2,
        "total_amount": 43.50,
        "aura_events": [
            {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "type": "ambiance_outage",
                "amount": 20.00,
                "hash": "0xabc123..."
            }
        ],
        "spark_events": [
            {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "type": "gpu_deploy_failed",
                "amount": 23.50,
                "hash": "0xdef456..."
            }
        ],
        "fuse_status": "GREEN",
        "reserve_balance": 10000.00,
        "device_status": {
            "aura_box_online": True,
            "soul_knob_last_heartbeat": "3s ago",
            "current_ambiance_mode": "MODE_B"
        },
        "veto_events": [
            {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "type": "L1",
                "device_serial": "SK-001",
                "recovery_time": "15s"
            }
        ]
    }

class SyncRequest(BaseModel):
    device_id: str
    offline_events: list[dict]

@app.post("/internal/aura/sync")
async def aura_sync(request: SyncRequest):
    """接收 Aura Box 离线恢复后的批量上报数据"""
    conflicts_resolved = 0
    events_accepted = len(request.offline_events)
    return {
        "status": "synced",
        "conflicts_resolved": conflicts_resolved,
        "events_accepted": events_accepted
    }
@app.get("/")
async def root():
    return {"status": "ok", "service": "Spark Internal API"}