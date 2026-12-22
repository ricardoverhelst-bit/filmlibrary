# Filmlibrary

Dit is een kleine command line applicatie (Python + SQLite) die ik gemaakt heb om mijn eigen filmcollectie bij te houden.
Ik kan er regisseurs en films in toevoegen, films opzoeken op titel, een score geven aan films die ik gezien heb en alles exporteren naar een csv-bestand dat ik in Excel kan openen.

Ik maakte dit project voor het vak Python. In deze README leg ik uit wat de applicatie doet, hoe je het opstart en test, en hoe ik het project stap voor stap heb opgebouwd.

## Functionaliteiten

Dit kan mijn applicatie:

- Alle films tonen in een nette tabel
- Zoeken op titel (een stukje van de titel is genoeg)
- Regisseurs en films toevoegen (nieuwe rijen in de database)
- Een film markeren als gezien en er een score van 1 tot 10 aan geven (een rij wijzigen)
- Een film verwijderen
- Alle films exporteren naar csv (gescheiden met `;`, zodat Excel het meteen goed opent)
- Voorbeeldfilms laden in een lege database

## Projectstructuur

```
main.py                  startpunt van het programma
config.ini.example       voorbeeld van het instellingenbestand
requirements.txt         de packages die je moet installeren
app/
    config.py            leest het instellingenbestand in
    database.py          maakt de verbinding en de tabellen (SQLite)
    models.py            de klassen Regisseur en Film
    repository.py        alle SQL-code op één plaats
    export.py            maakt het csv-rapport
    voorbeelddata.py     voorbeeldregisseurs en -films
    cli.py               het menu en de vragen in de terminal
voorbeeld/
    films_voorbeeld.db   voorbeelddatabase met voorbeeldgegevens
```

Ik heb mijn code verdeeld in kleine bestanden, zodat elk bestand maar één taak heeft. Het menu (`cli.py`) praat met de repository, en alleen de repository praat met de database.

## Database

Mijn applicatie gebruikt een SQLite-bestand met twee tabellen:

**regisseurs**

| kolom | uitleg |
|---|---|
| id | uniek nummer, wordt automatisch gemaakt |
| naam | naam van de regisseur (moet uniek zijn) |
| geboortejaar | geboortejaar van de regisseur |

**films**

| kolom | uitleg |
|---|---|
| id | uniek nummer, wordt automatisch gemaakt |
| titel | titel van de film |
| jaar | jaar waarin de film uitkwam |
| genre | bijvoorbeeld Sci-fi of Drama |
| regisseur_id | verwijst naar het id van een regisseur |
| beoordeling | score van 1 tot 10 (leeg zolang ik de film niet gezien heb) |
| gezien | 0 = nog niet gezien, 1 = gezien |

Elke film hoort bij één regisseur. Daarom moet ik eerst een regisseur toevoegen voor ik een film van die regisseur kan toevoegen.