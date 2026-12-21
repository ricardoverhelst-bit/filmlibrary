"""Alle SQL-opdrachten op één plek.

De rest van de applicatie praat met deze klasse en hoeft geen SQL te kennen.
"""
from app.models import Film, Regisseur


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

    # ---------- Films ----------

    def voeg_film_toe(self, film):
        """Voeg een film toe (nieuwe rij in de database)."""
        cursor = self.verbinding.execute(
            """INSERT INTO films (titel, jaar, genre, regisseur_id, beoordeling, gezien)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (film.titel, film.jaar, film.genre, film.regisseur_id,
             film.beoordeling, int(film.gezien)),
        )
        self.verbinding.commit()
        film.id = cursor.lastrowid
        return film

    def haal_films_op(self, zoekterm=None):
        """Geef films terug, eventueel gefilterd op een stuk van de titel.

        We gebruiken een JOIN om meteen de naam van de regisseur mee te nemen.
        """
        sql = """
            SELECT f.id, f.titel, f.jaar, f.genre, f.regisseur_id,
                   f.beoordeling, f.gezien, r.naam AS regisseur_naam
            FROM films f
            JOIN regisseurs r ON r.id = f.regisseur_id
        """
        parameters = ()
        if zoekterm:
            sql += " WHERE f.titel LIKE ?"
            parameters = (f"%{zoekterm}%",)
        sql += " ORDER BY f.titel"

        rijen = self.verbinding.execute(sql, parameters).fetchall()
        return [
            Film(r["titel"], r["jaar"], r["genre"], r["regisseur_id"],
                 r["beoordeling"], bool(r["gezien"]), r["id"], r["regisseur_naam"])
            for r in rijen
        ]
    
    def markeer_als_gezien(self, film_id, beoordeling):
       """Wijzig een bestaande rij: film is gezien en krijgt een score."""
       cursor = self.verbinding.execute(
           "UPDATE films SET gezien = 1, beoordeling = ? WHERE id = ?",
           (beoordeling, film_id),
       )
       self.verbinding.commit()
       return cursor.rowcount  # aantal gewijzigde rijen (0 = id bestaat niet)
   
    def verwijder_film(self, film_id):
        """Verwijder een film. Geeft het aantal verwijderde rijen terug."""
        cursor = self.verbinding.execute(
            "DELETE FROM films WHERE id = ?", (film_id,)
        )
        self.verbinding.commit()
        return cursor.rowcount

    def aantal_films(self):
        """Hoeveel films zitten er in de database?"""
        return self.verbinding.execute("SELECT COUNT(*) FROM films").fetchone()[0]