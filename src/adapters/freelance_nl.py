import datetime, hashlib
from typing import Dict, Iterable
from .base import BaseAdapter

class FreelanceNLAdapter(BaseAdapter):
    name = "freelance_nl"
    def collect_since(self, since: datetime.datetime) -> Iterable[Dict]:
        # Placeholder: implement real scraping (Playwright/httpx) and yield dicts
        # Here we yield a mock item to prove end-to-end flow
        sample = {
            "source": self.name,
            "source_id": "demo-123",
            "url": "https://www.freelance.nl/opdracht/demo-123",
            "title": "Senior Python Developer (Demo)",
            "company": "Demo BV",
            "location": "Amsterdam",
            "remote": True,
            "contract_type": "contract",
            "rate_min": 75,
            "rate_max": 95,
            "currency": "EUR",
            "lang": "nl",
            "skills": ["python","fastapi","postgresql"],
            "description_html": "<p>Demo assignment</p>",
            "posted_at": datetime.datetime.utcnow().isoformat(),
            "deadline_at": None,
            "content_hash": hashlib.sha256(b"demo").hexdigest(),
        }
        yield sample
