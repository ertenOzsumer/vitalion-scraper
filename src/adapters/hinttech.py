import datetime
from typing import Dict, Iterable
from .base import BaseAdapter

class HinttechAdapter(BaseAdapter):
    name = "hinttech"
    def login(self):
        # TODO: Playwright login using HINTTECH_USER/HINTTECH_PASS
        pass
    def collect_since(self, since: datetime.datetime) -> Iterable[Dict]:
        # TODO: scrape after login
        if False:
            yield {}
        return []
