"""Verbinding met SQLite en het aanmaken van de tabellen."""
import sqlite3
from pathlib import Path


def maak_verbinding(database_pad):
    """Open (en maak eventueel aan) het SQLite-bestand."""
    Path(database_pad).parent.mkdir(parents=True, exist_ok=True)
    verbinding = sqlite3.connect(database_pad)
    # Hiermee kunnen we kolommen op naam ophalen: rij["titel"]
    verbinding.row_factory = sqlite3.Row
    # SQLite controleert vreemde sleutels standaard niet; hier zetten we dat aan
    verbinding.execute("PRAGMA foreign_keys = ON")
    return verbinding