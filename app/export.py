"""Rapportering: de filmlijst exporteren naar een csv-bestand."""
import csv
from datetime import datetime
from pathlib import Path

from app.models import Film


def exporteer_naar_csv(films, export_map):
    """Schrijf de films naar een csv-bestand en geef het pad terug.

    - delimiter ';' en encoding 'utf-8-sig' zorgen dat Excel (NL/BE)
      het bestand meteen correct opent, ook met accenten.
    """
    Path(export_map).mkdir(parents=True, exist_ok=True)
    tijdstip = datetime.now().strftime("%Y%m%d_%H%M%S")
    pad = Path(export_map) / f"films_{tijdstip}.csv"

    with open(pad, "w", newline="", encoding="utf-8-sig") as bestand:
        schrijver = csv.writer(bestand, delimiter=";")
        schrijver.writerow(Film.KOPPEN)          # eerst de kolomkoppen
        for film in films:
            schrijver.writerow(film.als_rij())   # dan elke film
    return pad