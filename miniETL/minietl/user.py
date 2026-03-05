from pathlib import Path
import json
from minietl.stats import Stats


class User:
    name: str
    stats_json_path: Path
    stats: Stats

    def __init__(self, name: str):
        self.name = name
        self.stats_json_path = Path("users") / f"{self.name}.stats.json"
        if self.stats_json_path.exists():
            self.stats = Stats.from_json(self.stats_json_path)
        else:
            self.stats = Stats()

    def save_to_json(self) -> None:
        self.stats.save_to_json(self.stats_json_path)
