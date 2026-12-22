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

## In productie nemen

Zo start je mijn applicatie op. Voer de stappen uit in een cmd-venster (Windows), in de hoofdmap van het project (de map met `main.py` erin).

**1. Download het project**
```
git clone https://github.com/ricardoverhelst-bit/filmlibrary.git
cd filmlibrary
```

**2. Maak een virtuele omgeving en zet hem aan**
```
python -m venv venv
venv\Scripts\activate
```
Je ziet nu `(venv)` voor je prompt staan.

**3. Installeer de packages**
```
pip install -r requirements.txt
```

**4. Maak je instellingenbestand**
Kopieer het voorbeeld naar een echt instellingenbestand:
```
copy config.ini.example config.ini
```
In `config.ini` staat:
```ini
[database]
pad = data/films.db

[export]
map = exports
```
- `pad` is de plaats van het databasebestand. Bestaat het nog niet, dan maakt het programma het zelf aan.
- `map` is de map waarin de csv-rapporten komen.
- Beide paden gelden vanaf de hoofdmap van het project.

Ik heb `config.ini` niet in Git gezet (zie `.gitignore`), want elke gebruiker heeft eigen instellingen. Daarom staat er alleen een voorbeeld in de repo.

**5. Start de applicatie**
```
python main.py
```
Je ziet dit menu:
```
===== FILMLIBRARY =====
1. Toon alle films
2. Zoek film op titel
3. Regisseur toevoegen
4. Film toevoegen
5. Film markeren als gezien (+ score)
6. Film verwijderen
7. Exporteer naar csv
8. Voorbeelddata laden
0. Stoppen
```
Typ het cijfer van je keuze en druk op Enter.

**Wil je meteen met voorbeeldfilms werken?**
Kies in het menu optie `8`. Dat vult de database met 4 regisseurs en 8 films, maar alleen als de database nog leeg is.
Je kunt ook de meegeleverde voorbeelddatabase gebruiken. Kopieer dan eerst `voorbeeld/films_voorbeeld.db` naar `data/films.db`, zodat het origineel niet verandert.

## Testen in cmd

Terwijl ik bouwde, testte ik elk onderdeel apart met een korte opdracht in cmd. Dat kan jij ook doen. Voer ze uit in de hoofdmap van het project. Elke opdracht staat op één regel.

**De database en de tabellen** (na `database.py`)
```
python -c "from app.database import maak_verbinding, maak_tabellen; v = maak_verbinding('data/test.db'); maak_tabellen(v); print('ok')"
```
Je ziet `ok`. In de map `data` staat nu `test.db`.

**De voorbeelddata** (na `voorbeelddata.py`)
```
python -c "from app.database import *; from app.repository import FilmRepository; from app.voorbeelddata import laad_voorbeelddata; v = maak_verbinding('data/test2.db'); maak_tabellen(v); r = FilmRepository(v); laad_voorbeelddata(r); print(r.aantal_films(), 'films')"
```
Je ziet `8 films`.

**De csv-export** (na `export.py`)
```
python -c "from app.database import *; from app.repository import FilmRepository; from app.export import exporteer_naar_csv; v = maak_verbinding('voorbeeld/films_voorbeeld.db'); r = FilmRepository(v); print(exporteer_naar_csv(r.haal_films_op(), 'exports'))"
```
Je ziet het pad van het nieuwe csv-bestand. Open het in Excel om te kijken of de kolommen kloppen.

**De tabel met films** (na `cli.py`)
```
python -c "from app.database import *; from app.repository import FilmRepository; from app.cli import toon_films; v = maak_verbinding('voorbeeld/films_voorbeeld.db'); toon_films(FilmRepository(v).haal_films_op())"
```
Je ziet een tabel met de 8 voorbeeldfilms.

**Het hele programma** (na `main.py`)
Start `python main.py` en probeer een rondje: voorbeelddata laden (`8`), films tonen (`1`), zoeken op `dune` (`2`), een film toevoegen (`4`), een score geven (`5`), exporteren (`7`) en stoppen (`0`).

De mappen `data/` en `exports/` staan in `.gitignore`. De testbestanden komen dus niet in Git. Voer ik dezelfde test twee keer uit, dan verwijder ik eerst het testbestand in `data`, anders krijg ik een fout omdat de regisseurs er al in staan.

## Zo heb ik het stap voor stap gebouwd

Ik bouwde de applicatie in kleine stappen en maakte na elke stap een commit. Zo zie je in de Git-geschiedenis precies hoe het project gegroeid is.

1. **Voorbereiding:** `.gitignore`, een eerste README en het voorbeeld van het instellingenbestand. Ik begon hiermee zodat gevoelige of onnodige bestanden (zoals `config.ini` en de virtuele omgeving) nooit in Git terechtkomen.
2. **Instellingen lezen:** `config.py` leest `config.ini` en geeft een duidelijke melding als dat bestand ontbreekt.
3. **Database:** eerst de verbinding met SQLite, daarna de twee tabellen.
4. **Klassen:** eerst `Regisseur`, daarna `Film`. Elke klasse hoort bij één tabel.
5. **Repository:** hier staat alle SQL. Ik voegde de functies één voor één toe: regisseurs toevoegen en ophalen, films toevoegen, films ophalen (met een JOIN), zoeken op titel, een film wijzigen en een film verwijderen.
6. **Voorbeelddata en voorbeelddatabase:** zodat ik en mijn docent snel kunnen testen.
7. **Export:** het csv-rapport.
8. **Menu:** eerst de hulpfuncties (een getal vragen, de tabel tonen), daarna de acties en het hoofdmenu.
9. **Startpunt:** `main.py` verbindt alles en laat het programma draaien.
10. **Afwerking:** `requirements.txt` en deze README.

Na elke stap testte ik het stukje dat ik net gemaakt had (zie "Testen in cmd") voor ik committe.

## Tips

- Ik start `python main.py` en de testopdrachten altijd vanuit de hoofdmap. Sta ik in de map `app`, dan krijg ik `No module named 'app'`.
- Zie ik `config.ini niet gevonden`, dan ben ik vergeten `config.ini.example` te kopiëren naar `config.ini`.
- Zie ik `No module named 'tabulate'`, dan heb ik de packages niet geïnstalleerd of staat mijn virtuele omgeving niet aan. Dan voer ik `pip install -r requirements.txt` uit.
- Ik voeg altijd eerst een regisseur toe en daarna pas een film.
- Dezelfde regisseur twee keer toevoegen geeft een fout, want de naam is uniek.
- Ik controleer vóór elke commit met `git status` welke bestanden erin komen. `config.ini`, `data/`, `exports/` en `venv/` horen er niet bij.
- Ik commit klein: één onderdeel per commit, met een bericht dat zegt wat ik gedaan heb.
- Een wijziging in een databasebestand kan ik niet ongedaan maken. Ik werk dus met een kopie als ik iets wil uitproberen.

## Ideeën voor later

- Een film aanpassen (titel, jaar, genre) in plaats van alleen de score
- Statistieken tonen, zoals het gemiddelde cijfer of het aantal films per genre
- Films filteren op gezien of nog niet gezien
- Fouten netjes opvangen, bijvoorbeeld als een regisseur al bestaat
- Een paar automatische tests schrijven
