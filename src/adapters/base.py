from typing import Dict, Iterable
import datetime

class BaseAdapter:
    name = "base"
    def login(self) -> None:
        """Optional: perform login and persist session during run."""
        return
    def collect_since(self, since: datetime.datetime) -> Iterable[Dict]:
        raise NotImplementedError
