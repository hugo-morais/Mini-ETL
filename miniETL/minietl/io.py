import csv
import json
from pathlib import Path

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

NOTES_JSON = DATA_DIR / "notes.json"
NOTES_CSV = DATA_DIR / "notes.csv"


def extract_notes_from_json(chemin_fichier=NOTES_JSON) -> list[float]:

    if not chemin_fichier.exists():
        return []
    with open(chemin_fichier, "r") as f:
        data = json.load(f)  # transforme le JSON en objet Python

    return data.get("list_notes", [])


def save_notes_to_csv(notes: list[float], chemin_fichier: Path = NOTES_CSV) -> None:
    with open(chemin_fichier, "w") as f:
        writer = csv.writer(f)
        writer.writerow(notes)
