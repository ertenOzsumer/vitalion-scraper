import os, json, hmac, hashlib, time
import httpx
from typing import Dict, List
from .storage.db import SessionLocal
from sqlalchemy import text

WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL","http://localhost:5678/webhook/vitalion/ingest")
SECRET = os.getenv("N8N_HMAC_SECRET","replace_me_hmac_secret")

def _sign(body: bytes) -> str:
    mac = hmac.new(SECRET.encode(), body, hashlib.sha256).hexdigest()
    return f"sha256={mac}"

def deliver_batch(items: List[Dict]) -> bool:
    batch = {"batch_id": str(int(time.time()*1000)), "items": items}
    raw = json.dumps(batch).encode()
    headers = {"Content-Type": "application/json", "X-Signature": _sign(raw)}
    with httpx.Client(timeout=30) as client:
        r = client.post(WEBHOOK_URL, content=raw, headers=headers)
        ok = r.status_code < 400
        if not ok:
            _to_dlq(batch, f"HTTP {r.status_code}: {r.text[:500]}")
        return ok

def deliver_assignment(a: Dict):
    ok = deliver_batch([a])
    return ok, {"webhook": WEBHOOK_URL}

def _to_dlq(payload: Dict, reason: str):
    with SessionLocal() as s:
        s.execute(text("insert into dlq (payload, reason) values (:p, :r)"),
                  {"p": json.dumps(payload), "r": reason})
        s.commit()
