# Prodaja karata

## Opis projekta

Veb aplikacija za prodaju karata omogućava pregled događaja, pretragu i filtriranje događaja prema kategorijama, upravljanje događajima, dodavanje karata i evidentiranje kupovina.


## Korišćene tehnologije

- Python
- Flask
- Jinja2
- SQLAlchemy
- MariaDB
- PyMySQL
- Flask-WTF
- HTML
- CSS
- Git i GitHub

## Instalacija i pokretanje

Potrebno je instalirati Python i XAMPP.

Kloniranje repozitorijuma:

```bash
git clone https://github.com/nirola1/prodaja_karata.git
cd prodaja_karata
```

Instaliranje potrebnih biblioteka:

```bash
python -m pip install -r requirements.txt
```

Pokrenuti Apache i MySQL u XAMPP-u.

U phpMyAdmin-u izvršiti sledeće SQL naredbe:

```sql
CREATE DATABASE prodaja_karata
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

CREATE USER 'karte_app'@'127.0.0.1'
IDENTIFIED BY 'VASA_LOZINKA';

GRANT SELECT, INSERT, UPDATE, DELETE, CREATE
ON prodaja_karata.*
TO 'karte_app'@'127.0.0.1';
```

Generisati tajni ključ:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

U glavnom direktorijumu projekta napraviti fajl `config.py`:

```python
password="VASA_LOZINKA"
secret_key="GENERISANI_TAJNI_KLJUC"
```

Fajl config.py nije deo javnog repozitorijuma zbog zaštite poverljivih podataka.

Kreiranje tabela:

```bash
python -m flask --app app init-db
```

Unos početnih podataka:

```bash
python -m flask --app app primer-podaci
```

Pokretanje aplikacije:

```bash
python -m flask --app app run --debug
```

Aplikacija je dostupna na adresi http://127.0.0.1:5000/.

## Funkcionalnosti aplikacije

- Pregled događaja i njihovih detalja
- Pretraga događaja prema nazivu
- Filtriranje događaja prema kategoriji
- Dodavanje, izmena i brisanje događaja
- Pregled dostupnih karata
- Dodavanje karata za događaje
- Evidentiranje kupaca
- Kupovina karata
- Pregled realizovanih kupovina
- Validacija podataka
- CSRF zaštita
- Obrada grešaka prilikom rada sa bazom podataka
- Zaštita od dvostruke prodaje iste karte

## Model baze podataka

Od ukupno 16 entiteta originalnog ER modela implementirano je 12:

1. Kategorija događaja
2. Mesto održavanja
3. Organizator
4. Status događaja
5. Događaj
6. Sedište
7. Tip karte
8. Status karte
9. Karta
10. Kupac
11. Način plaćanja
12. Kupovina

Entiteti koji nisu implementirani:

- Refundacija
- Razlog refundacije
- Isplata organizatoru
- Status isplate

Ovi entiteti nisu implementirani jer je projekat usmeren na osnovni poslovni proces prodaje karata, bez refundacija i finansijskih obračuna sa organizatorima.

## Poslovna pravila

- Vreme završetka događaja mora biti nakon vremena početka.
- Događaj koji ima evidentirane karte ne može se obrisati.
- Sedište mora pripadati mestu održavanja događaja.
- Za isto sedište na istom događaju ne mogu se dodati dve karte kroz aplikaciju.
- Cena karte mora biti pozitivna.
- Prodata karta ne može se ponovo kupiti.
- Kupovina je moguća samo za aktivne događaje koji još nisu počeli.

## Ograničenja aplikacije

Aplikacija ne obuhvata stvarnu naplatu platnim karticama, autentifikaciju korisnika, refundacije i isplate organizatorima. Cene karata izražene su u celim dinarima.

Aplikacija je namenjena lokalnom pokretanju i demonstraciji osnovnih poslovnih funkcionalnosti.

## Testiranje

## Testiranje

| Test | Očekivani rezultat | Stvarni rezultat |
|---|---|---|
| Dodavanje događaja | Događaj je dodat | Događaj je uspešno dodat |
| Neispravan datum završetka | Dodavanje je odbijeno | Dodavanje je odbijeno |
| Izmena događaja | Podaci su izmenjeni | Podaci su uspešno izmenjeni |
| Brisanje događaja bez karata | Događaj je obrisan | Događaj je uspešno obrisan |
| Brisanje događaja sa kartama | Brisanje je odbijeno | Brisanje je odbijeno |
| Pretraga događaja | Prikaz odgovarajućih događaja | Prikazani su odgovarajući događaji |
| Filtriranje po kategoriji | Prikaz izabrane kategorije | Prikazani su događaji iz izabrane kategorije |
| Kupovina dostupne karte | Kupovina je evidentirana | Kupovina je uspešno evidentirana |
| Ponovna kupovina iste karte | Kupovina je odbijena | Ponovna kupovina je odbijena |
| Dodavanje karte za zauzeto sedište | Dodavanje je odbijeno | Dodavanje karte je odbijeno |
| Slanje forme bez CSRF tokena | Greška 400 | Prikazana je greška 400 |

## Dijagrami

Projektni dijagrami nalaze se u folderu docs.

- DFD prvog nivoa
- DFD drugog nivoa
- ER model

## Članovi tima i doprinosi


### Nikola Knežević

- Razvoj i implementacija baze podataka
- Razvoj Flask ruta i poslovne logike
- Izrada projektne dokumentacije

### Luka Knežević

- Razvoj Flask ruta i poslovne logike
- Izrada HTML šablona i korisničkog interfejsa
- Testiranje funkcionalnosti aplikacije
- Izrada projektne dokumentacije

