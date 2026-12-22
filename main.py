"""Startpunt van de applicatie: python main.py"""
from app.cli import start_menu
from app.config import lees_config
from app.database import maak_tabellen, maak_verbinding
from app.repository import FilmRepository


def main():
    config = lees_config()                                  # 1. instellingen lezen
    verbinding = maak_verbinding(config["database_pad"])    # 2. database openen
    maak_tabellen(verbinding)                               # 3. tabellen klaarzetten
    repository = FilmRepository(verbinding)                 # 4. toegang tot data
    try:
        start_menu(repository, config)                      # 5. menu starten
    finally:
        verbinding.close()                                  # altijd netjes afsluiten


if __name__ == "__main__":
    main()