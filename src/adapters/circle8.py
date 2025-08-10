import datetime
from typing import Dict, Iterable
from .base import BaseAdapter

class Circle8Adapter(BaseAdapter):
    name = "circle8"
    def collect_since(self, since: datetime.datetime) -> Iterable[Dict]:
        # TODO: handle protected pages via Playwright
        if False:
            yield {}
        return []
