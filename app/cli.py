"""De interactie met de gebruiker via de terminal (menu)."""
from tabulate import tabulate

from app.models import Film


def vraag_getal(vraag, minimum=None, maximum=None):
    """Blijf vragen tot de gebruiker een geldig geheel getal ingeeft."""
    while True:
        try:
            waarde = int(input(vraag))
        except ValueError:
            print("Geef een geheel getal in.")
            continue
        if (minimum is not None and waarde < minimum) or \
           (maximum is not None and waarde > maximum):
            print(f"Het getal moet tussen {minimum} en {maximum} liggen.")
            continue
        return waarde


def toon_films(films):
    """Print films als nette tabel."""
    if not films:
        print("Geen films gevonden.")
        return
    print(tabulate([f.als_rij() for f in films], headers=Film.KOPPEN))