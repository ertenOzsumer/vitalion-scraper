import os, datetime, uuid, time, random
from apscheduler.schedulers.background import BackgroundScheduler
from .adapters.base import BaseAdapter
from .adapters.freelance_nl import FreelanceNLAdapter
from .adapters.hinttech import HinttechAdapter
from .adapters.striive import StriiveAdapter
from .adapters.circle8 import Circle8Adapter
from .adapters.tenderned import TenderNedAdapter
from .storage.crud import upsert_assignment
from .delivery import deliver_batch
from .utils.antiban import human_sleep
from .storage.db import SessionLocal
from sqlalchemy import text

scheduler = BackgroundScheduler()

def _write_job(source: str, started_at, finished_at, status, inserted, updated, errors=None):
    with SessionLocal() as s:
        s.execute(text("""
            insert into jobs (source, started_at, finished_at, status, inserted, updated, errors)
            values (:source, :started, :finished, :status, :ins, :upd, :err)
        """), {
            "source": source, "started": started_at, "finished": finished_at,
            "status": status, "ins": inserted, "upd": updated, "err": errors
        })
        s.commit()

def run_source(adapter: BaseAdapter, since: datetime.datetime):
    started = datetime.datetime.utcnow()
    inserted = updated = 0
    errs = None
    try:
        for item in adapter.collect_since(since):
            aid = upsert_assignment(item)
            # Simple heuristic: if item has a new id string, count inserted
            inserted += 1
            human_sleep(0.3, 0.9)
        finished = datetime.datetime.utcnow()
        _write_job(adapter.name, started, finished, "ok", inserted, updated, None)
    except Exception as e:
        finished = datetime.datetime.utcnow()
        _write_job(adapter.name, started, finished, "error", inserted, updated, {"error": str(e)})

def trigger_all_sources():
    since = datetime.datetime.utcnow() - datetime.timedelta(days=2)
    adapters = [
        FreelanceNLAdapter(), HinttechAdapter(), StriiveAdapter(), Circle8Adapter(), TenderNedAdapter()
    ]
    for ad in adapters:
        run_source(ad, since)
    # After scraping, you could deliver in batches if desired.

def _cron_job():
    trigger_all_sources()

def start():
    cron = os.getenv("CRON_DAILY","0 4 * * *")
    scheduler.add_job(_cron_job, "cron", **_parse_cron(cron))
    scheduler.start()

def submit(fn):
    scheduler.add_job(fn, "date", run_date=datetime.datetime.utcnow())

def _parse_cron(expr: str):
    # Very small parser: "m h dom mon dow"
    parts = expr.split()
    if len(parts) != 5:
        # default 04:00 UTC
        return {"hour": 4, "minute": 0}
    minute, hour, dom, mon, dow = parts
    return {"minute": minute, "hour": hour, "day": dom if dom != "*" else None,
            "month": mon if mon != "*" else None, "day_of_week": dow if dow != "*" else None}
