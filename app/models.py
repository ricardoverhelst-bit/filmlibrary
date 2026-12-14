"""Domeinklassen: de 'dingen' waar onze applicatie over gaat.

Elke klasse hoort bij één tabel in de database.
"""


class Regisseur:
    """Een regisseur (tabel 'regisseurs')."""

    def __init__(self, naam, geboortejaar=None, id=None):
        self.id = id                      # wordt door de database ingevuld
        self.naam = naam
        self.geboortejaar = geboortejaar  # optioneel

    def __str__(self):
        return self.naam


class Film:
    """Een film (tabel 'films'). Hoort bij één regisseur."""

    def __init__(self, titel, jaar, genre, regisseur_id,
                 beoordeling=None, gezien=False, id=None, regisseur_naam=None):
        self.id = id
        self.titel = titel
        self.jaar = jaar
        self.genre = genre
        self.regisseur_id = regisseur_id    # verwijst naar Regisseur.id
        self.beoordeling = beoordeling      # cijfer 1-10, of None
        self.gezien = gezien                # True / False
        self.regisseur_naam = regisseur_naam  # handig om te tonen (uit JOIN)

    def als_rij(self):
        """Geef de film terug als lijst, bruikbaar voor tabel en csv."""
        return [
            self.id,
            self.titel,
            self.jaar,
            self.genre,
            self.regisseur_naam,
            "ja" if self.gezien else "nee",
            self.beoordeling if self.beoordeling is not None else "-",
        ]

    # Kolomkoppen horen bij als_rij(); zo blijft alles op één plaats
    KOPPEN = ["ID", "Titel", "Jaar", "Genre", "Regisseur", "Gezien", "Score"]