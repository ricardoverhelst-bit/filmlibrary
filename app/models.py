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