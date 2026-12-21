"""Voorbeeldgegevens om de applicatie snel te kunnen testen."""
from app.models import Film, Regisseur

# (naam, geboortejaar)
REGISSEURS = [
    ("Christopher Nolan", 1970),
    ("Greta Gerwig", 1983),
    ("Denis Villeneuve", 1967),
    ("Hayao Miyazaki", 1941),
]

# (titel, jaar, genre, regisseur, beoordeling, gezien)
FILMS = [
    ("Inception", 2010, "Sci-fi", "Christopher Nolan", 9, True),
    ("Interstellar", 2014, "Sci-fi", "Christopher Nolan", 9, True),
    ("Oppenheimer", 2023, "Drama", "Christopher Nolan", None, False),
    ("Lady Bird", 2017, "Drama", "Greta Gerwig", 8, True),
    ("Barbie", 2023, "Komedie", "Greta Gerwig", None, False),
    ("Dune", 2021, "Sci-fi", "Denis Villeneuve", 8, True),
    ("Arrival", 2016, "Sci-fi", "Denis Villeneuve", None, False),
    ("Spirited Away", 2001, "Animatie", "Hayao Miyazaki", 10, True),
]


def laad_voorbeelddata(repository):
    """Vul een lege database met voorbeeldregisseurs en -films."""
    ids = {}
    for naam, jaar in REGISSEURS:
        regisseur = repository.voeg_regisseur_toe(Regisseur(naam, jaar))
        ids[naam] = regisseur.id

    for titel, jaar, genre, regisseur, score, gezien in FILMS:
        repository.voeg_film_toe(
            Film(titel, jaar, genre, ids[regisseur], score, gezien)
        )