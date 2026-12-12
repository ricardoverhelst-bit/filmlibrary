"""Inlezen van het instellingenbestand (config.ini).

De locatie van de database en andere instellingen staan NIET in de code,
maar in een apart bestand dat niet in Git zit.
"""
import configparser
import sys
from pathlib import Path

# config.ini staat in de hoofdmap van het project (één map boven dit bestand)
CONFIG_PAD = Path(__file__).resolve().parent.parent / "config.ini"


def lees_config():
    """Lees config.ini en geef een dictionary met de instellingen terug.

    Als het bestand ontbreekt, tonen we een duidelijke uitleg en stoppen we.
    """
    if not CONFIG_PAD.exists():
        print("FOUT: config.ini niet gevonden.")
        print("Kopieer config.ini.example naar config.ini en pas het aan.")
        sys.exit(1)

    parser = configparser.ConfigParser()
    parser.read(CONFIG_PAD, encoding="utf-8")

    # Relatieve paden rekenen we om t.o.v. de projectmap
    projectmap = CONFIG_PAD.parent
    return {
        "database_pad": projectmap / parser["database"]["pad"],
        "export_map": projectmap / parser["export"]["map"],
    }