import json
import numpy as np
from pathlib import Path
from typing import Self

from minietl.note import Note


class Stats:
    list_notes: list[Note]

    def __init__(self) -> None:
        self.list_notes = []

    @classmethod
    def from_json(cls, path: Path) -> Self:
        with open(path, mode="r") as f:
            list_notes: list[float] = json.load(f)
            stats = cls()
            stats.add_notes([Note(note) for note in list_notes])
            return stats

    def add_note(self, note: Note) -> None:
        self.list_notes.append(note)

    def add_notes(self, list_notes: list[Note]) -> None:
        for note in list_notes:
            self.add_note(note)

    def get_unique_notes(self) -> list[Note]:
        return list(set(self.list_notes))

    def get_number_of_notes(self) -> int:
        return len(self.list_notes)

    def get_max_note(self) -> float:
        if self.get_number_of_notes() == 0:
            return 0
        return float(np.max(self.list_notes))

    def get_min_note(self) -> float:
        if self.get_number_of_notes() == 0:
            return 0
        return float(np.min(self.list_notes))

    def get_mean_note(self) -> float:
        if self.get_number_of_notes() == 0:
            return 0
        return float(np.mean(self.list_notes))

    def save_to_json(self, path: Path) -> None:
        path.parent.mkdir(exist_ok=True)
        with open(path, "w") as f:
            json.dump(self.list_notes, f)

    def export_report_to_json(self, path: Path) -> None:
        path.parent.mkdir(exist_ok=True)
        with open(path, "w") as f:
            json.dump(
                {
                    "list_notes": self.list_notes,
                    "unique_notes": self.get_unique_notes(),
                    "number_of_notes": self.get_number_of_notes(),
                    "max_note": self.get_max_note(),
                    "min_note": self.get_min_note(),
                    "mean_note": self.get_mean_note(),
                },
                f,
            )

    def __str__(self) -> str:
        lines = []
        lines.append(f"la moyenne des notes etait : {self.get_mean_note()}")
        lines.append(f"la note max est : {self.get_max_note()}")
        lines.append(f"la note minimal est :{self.get_min_note()}")
        lines.append(f"il y a {self.get_number_of_notes()} notes")
        lines.append(f"la liste des notes est {self.list_notes}")
        lines.append(f"les notes uniques sont :  {self.get_unique_notes()}")
        return "\n".join(lines)
