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


def maak_tabellen(verbinding):
    """Maak de twee tabellen aan als ze nog niet bestaan."""
    verbinding.execute("""
        CREATE TABLE IF NOT EXISTS regisseurs (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            naam          TEXT NOT NULL UNIQUE,
            geboortejaar  INTEGER
        )
    """)
    verbinding.execute("""
        CREATE TABLE IF NOT EXISTS films (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            titel         TEXT NOT NULL,
            jaar          INTEGER,
            genre         TEXT,
            regisseur_id  INTEGER NOT NULL,
            beoordeling   INTEGER CHECK (beoordeling BETWEEN 1 AND 10),
            gezien        INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (regisseur_id) REFERENCES regisseurs (id)
        )
    """)
    verbinding.commit()