"""De interactie met de gebruiker via de terminal (menu)."""
from tabulate import tabulate

from app.models import Film, Regisseur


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


def kies_regisseur(repository):
    """Toon de regisseurs en laat de gebruiker er één kiezen (geeft id)."""
    regisseurs = repository.haal_regisseurs_op()
    if not regisseurs:
        print("Er zijn nog geen regisseurs. Voeg er eerst één toe (optie 3).")
        return None
    print(tabulate([[r.id, r.naam, r.geboortejaar or "-"] for r in regisseurs],
                   headers=["ID", "Naam", "Geboortejaar"]))
    geldige_ids = [r.id for r in regisseurs]
    while True:
        gekozen = vraag_getal("ID van de regisseur: ")
        if gekozen in geldige_ids:
            return gekozen
        print("Dat ID bestaat niet.")


# ---------- Acties (één functie per menukeuze) ----------

def actie_zoek(repository):
    zoekterm = input("Zoek op titel: ").strip()
    toon_films(repository.haal_films_op(zoekterm))


def actie_regisseur_toevoegen(repository):
    naam = input("Naam regisseur: ").strip()
    if not naam:
        print("Een naam is verplicht.")
        return
    jaar = vraag_getal("Geboortejaar: ", 1800, 2100)
    repository.voeg_regisseur_toe(Regisseur(naam, jaar))
    print(f"Regisseur '{naam}' toegevoegd.")


def actie_film_toevoegen(repository):
    regisseur_id = kies_regisseur(repository)
    if regisseur_id is None:
        return
    titel = input("Titel: ").strip()
    jaar = vraag_getal("Jaar: ", 1888, 2100)
    genre = input("Genre: ").strip()
    repository.voeg_film_toe(Film(titel, jaar, genre, regisseur_id))
    print(f"Film '{titel}' toegevoegd.")


def actie_markeer_gezien(repository):
    toon_films(repository.haal_films_op())
    film_id = vraag_getal("ID van de film: ")
    score = vraag_getal("Score (1-10): ", 1, 10)
    if repository.markeer_als_gezien(film_id, score):
        print("Film bijgewerkt.")
    else:
        print("Geen film met dat ID.")


def actie_verwijder(repository):
    toon_films(repository.haal_films_op())
    film_id = vraag_getal("ID van de film om te verwijderen: ")
    if input("Zeker? (j/n): ").lower() == "j":
        if repository.verwijder_film(film_id):
            print("Film verwijderd.")
        else:
            print("Geen film met dat ID.")