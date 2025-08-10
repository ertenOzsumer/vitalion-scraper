from typing import List, Dict, Optional
from sqlalchemy import text
from .db import SessionLocal

def recent_jobs(limit: int = 10) -> List[Dict]:
    with SessionLocal() as s:
        q = s.execute(text("""
            select id, source, started_at, finished_at, status, inserted, updated
            from jobs order by id desc limit :lim
        """), {"lim": limit})
        return [dict(r._mapping) for r in q]

def list_assignments(limit: int = 50, offset: int = 0) -> List[Dict]:
    with SessionLocal() as s:
        q = s.execute(text("""
            select id, source, source_id, url, title, company, location, posted_at, created_at
            from assignments order by created_at desc limit :lim offset :off
        """), {"lim": limit, "off": offset})
        return [dict(r._mapping) for r in q]

def get_assignment(aid: str) -> Optional[Dict]:
    with SessionLocal() as s:
        q = s.execute(text("""
            select * from assignments where id::text = :aid
        """), {"aid": aid})
        r = q.first()
        return dict(r._mapping) if r else None

def upsert_assignment(item: Dict) -> str:
    # Uses ON CONFLICT for (source, source_id)
    with SessionLocal() as s:
        sql = text("""
            insert into assignments
            (source, source_id, url, title, company, location, remote, contract_type, 
             rate_min, rate_max, currency, lang, skills, description_html, posted_at, deadline_at, content_hash)
            values
            (:source, :source_id, :url, :title, :company, :location, :remote, :contract_type,
             :rate_min, :rate_max, :currency, :lang, :skills, :description_html, :posted_at, :deadline_at, :content_hash)
            on conflict (source, source_id) do update set
              title=excluded.title, company=excluded.company, location=excluded.location,
              remote=excluded.remote, contract_type=excluded.contract_type,
              rate_min=excluded.rate_min, rate_max=excluded.rate_max, currency=excluded.currency,
              lang=excluded.lang, skills=excluded.skills, description_html=excluded.description_html,
              posted_at=excluded.posted_at, deadline_at=excluded.deadline_at, content_hash=excluded.content_hash,
              updated_at=now()
            returning id
        """ )
        r = s.execute(sql, item)
        s.commit()
        return str(r.scalar())
