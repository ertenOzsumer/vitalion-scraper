import datetime
from typing import Dict, Iterable
from .base import BaseAdapter

class TenderNedAdapter(BaseAdapter):
    name = "tenderned"
    def login(self):
        # TODO: Playwright login using TENDERNED_USER/TENDERNED_PASS
        pass
    def collect_since(self, since: datetime.datetime) -> Iterable[Dict]:
        # TODO: scrape after login
        if False:
            yield {}
        return []
