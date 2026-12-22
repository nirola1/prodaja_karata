from flask import Flask, render_template
from sqlalchemy import URL
from config import password
from models import db, KategorijaDogadjaja, MestoOdrzavanja, Organizator, StatusDogadjaja, Dogadjaj, Sediste, TipKarte, StatusKarte, Karta, Kupac, NacinPlacanja, Kupovina
from datetime import datetime, date

app=Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"]=URL.create(
    "mysql+pymysql",
    username="karte_app",
    password=password,
    host="127.0.0.1", port=3306,
    database="prodaja_karata",
    query={"charset": "utf8mb4"}
)
db.init_app(app)

@app.route("/")
def pocetna():
    return render_template("index.html")

@app.cli.command("init-db")
def init_db():
    db.create_all()

@app.cli.command("primer-podaci")
def primer_podaci():

    kategorije=db.session.scalars(db.select(KategorijaDogadjaja)).all()

    if not kategorije:
        db.session.add(KategorijaDogadjaja(naziv_kategorije="Koncert"))
        db.session.add(KategorijaDogadjaja(naziv_kategorije="Sport"))
        db.session.add(KategorijaDogadjaja(naziv_kategorije="Pozorište"))
        db.session.add(KategorijaDogadjaja(naziv_kategorije="Festival"))

    statusi_dogadjaja=db.session.scalars(db.select(StatusDogadjaja)).all()

    if not statusi_dogadjaja:
        db.session.add(StatusDogadjaja(naziv_statusa_dogadjaja="Aktivan"))
        db.session.add(StatusDogadjaja(naziv_statusa_dogadjaja="Završen"))
        db.session.add(StatusDogadjaja(naziv_statusa_dogadjaja="Otkazan"))

    tipovi_karata=db.session.scalars(db.select(TipKarte)).all()

    if not tipovi_karata:
        db.session.add(TipKarte(naziv_tipa_karte="Standard"))
        db.session.add(TipKarte(naziv_tipa_karte="VIP"))

    statusi_karata=db.session.scalars(db.select(StatusKarte)).all()

    if not statusi_karata:
        db.session.add(StatusKarte(naziv_statusa_karte="Dostupna"))
        db.session.add(StatusKarte(naziv_statusa_karte="Prodata"))

    nacini_placanja=db.session.scalars(db.select(NacinPlacanja)).all()

    if not nacini_placanja:
        db.session.add(NacinPlacanja(naziv_nacina_placanja="Gotovina"))
        db.session.add(NacinPlacanja(naziv_nacina_placanja="Kartica"))

    organizatori = db.session.scalars(db.select(Organizator)).all()

    if not organizatori:
        db.session.add(Organizator(
            naziv_organizatora="Music Events",
            email_organizatora="music@example.com"
    ))

        db.session.add(Organizator(
            naziv_organizatora="Sport Events",
            email_organizatora="sport@example.com"
    ))

        db.session.add(Organizator(
            naziv_organizatora="Art Events",
            email_organizatora="art@example.com"
    ))

    mesta=db.session.scalars(db.select(MestoOdrzavanja)).all()

    if not mesta:
        db.session.add(MestoOdrzavanja(
            naziv_mesta="Beogradska arena",
            adresa="Bulevar Arsenija Čarnojevića 58",
            grad="Beograd",
            kapacitet=20000
    ))

        db.session.add(MestoOdrzavanja(
            naziv_mesta="Sava centar",
            adresa="Milentija Popovića 9",
            grad="Beograd",
            kapacitet=4000
    ))

        db.session.add(MestoOdrzavanja(
            naziv_mesta="SPENS",
            adresa="Sutjeska 2",
            grad="Novi Sad",
            kapacitet=7000
    ))

    dogadjaji = db.session.scalars(db.select(Dogadjaj)).all()

    if not dogadjaji:
        db.session.add(Dogadjaj(
            sifra_organizatora=1,
            sifra_mesta=1,
            sifra_kategorije=1,
            sifra_statusa_dogadjaja=1,
            naziv_dogadjaja="Novogodišnji koncert",
            opis="Muzički koncert u Beogradu",
            vreme_pocetka=datetime(2026, 12, 30, 20, 0),
            vreme_zavrsetka=datetime(2026, 12, 30, 23, 0)
    ))

        db.session.add(Dogadjaj(
            sifra_organizatora=2,
            sifra_mesta=1,
            sifra_kategorije=2,
            sifra_statusa_dogadjaja=1,
            naziv_dogadjaja="Košarkaška utakmica",
            opis="Košarkaška utakmica u Areni",
            vreme_pocetka=datetime(2027, 1, 15, 19, 0),
            vreme_zavrsetka=datetime(2027, 1, 15, 21, 0)
    ))

        db.session.add(Dogadjaj(
            sifra_organizatora=3,
            sifra_mesta=2,
            sifra_kategorije=3,
            sifra_statusa_dogadjaja=1,
            naziv_dogadjaja="Hamlet",
            opis="Pozorišna predstava",
            vreme_pocetka=datetime(2027, 1, 20, 20, 0),
            vreme_zavrsetka=datetime(2027, 1, 20, 22, 0)
    ))
        
    sedista = db.session.scalars(db.select(Sediste)).all()

    if not sedista:
        for i in range(1, 11):
            db.session.add(Sediste(
                sifra_mesta=1,
                sektor="A",
                red=1,
                broj=i
        ))

        for i in range(1, 11):
            db.session.add(Sediste(
                sifra_mesta=2,
                sektor="A",
                red=1,
                broj=i
        ))
            
    karte = db.session.scalars(db.select(Karta)).all()

    if not karte:
        for i in range(1, 11):
            db.session.add(Karta(
                sifra_dogadjaja=1,
                sifra_sedista=i,
                sifra_tipa_karte=1,
                sifra_statusa_karte=1,
                cena_karte=2500
        ))

        for i in range(1, 11):
            db.session.add(Karta(
                sifra_dogadjaja=2,
                sifra_sedista=i,
                sifra_tipa_karte=1,
                sifra_statusa_karte=1,
                cena_karte=1800
        ))

        for i in range(11, 21):
            db.session.add(Karta(
                sifra_dogadjaja=3,
                sifra_sedista=i,
                sifra_tipa_karte=1,
                sifra_statusa_karte=1,
                cena_karte=1500
        ))
    kupci = db.session.scalars(db.select(Kupac)).all()

    if not kupci:
        db.session.add(Kupac(
            ime="Marko",
            prezime="Marković",
            email_kupca="marko@example.com",
            datum_rodjenja=date(2000, 5, 15),
            datum_registracije_kupca=date.today()
    ))

        db.session.add(Kupac(
            ime="Petar",
            prezime="Petrović",
            email_kupca="petar@example.com",
            datum_rodjenja=date(2002, 8, 20),
            datum_registracije_kupca=date.today()
    ))

    db.session.add(Kupac(
        ime="Ana",
        prezime="Jovanović",
        email_kupca="ana@example.com",
        datum_rodjenja=date(2001, 3, 10),
        datum_registracije_kupca=date.today()
    ))


    db.session.commit()