"""Alle SQL-opdrachten op één plek.

De rest van de applicatie praat met deze klasse en hoeft geen SQL te kennen.
"""
from filmlibrary.models import Regisseur


class FilmRepository:
    """Lezen en schrijven van regisseurs en films in de database."""

    def __init__(self, verbinding):
        self.verbinding = verbinding

    # ---------- Regisseurs ----------

    def voeg_regisseur_toe(self, regisseur):
        """Voeg een regisseur toe en zet het nieuwe id op het object."""
        cursor = self.verbinding.execute(
            "INSERT INTO regisseurs (naam, geboortejaar) VALUES (?, ?)",
            (regisseur.naam, regisseur.geboortejaar),
        )
        self.verbinding.commit()
        regisseur.id = cursor.lastrowid
        return regisseur

    def haal_regisseurs_op(self):
        """Geef alle regisseurs terug als lijst van Regisseur-objecten."""
        rijen = self.verbinding.execute(
            "SELECT id, naam, geboortejaar FROM regisseurs ORDER BY naam"
        ).fetchall()
        return [Regisseur(r["naam"], r["geboortejaar"], r["id"]) for r in rijen]