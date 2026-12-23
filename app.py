from flask import Flask, render_template, request, redirect, url_for
from sqlalchemy import URL
from config import password, secret_key
from models import db, KategorijaDogadjaja, MestoOdrzavanja, Organizator, StatusDogadjaja, Dogadjaj, Sediste, TipKarte, StatusKarte, Karta, Kupac, NacinPlacanja, Kupovina
from datetime import datetime, date
from flask_wtf.csrf import CSRFProtect
from sqlalchemy.exc import SQLAlchemyError
app=Flask(__name__)

app.config["SECRET_KEY"]=secret_key
csrf=CSRFProtect(app)
app.config["SQLALCHEMY_DATABASE_URI"]=URL.create(
    "mysql+pymysql",
    username="karte_app",
    password=password,
    host="127.0.0.1", port=3306,
    database="prodaja_karata",
    query={"charset": "utf8mb4"}
)
db.init_app(app)

def sacuvaj_promene():
    try:
        db.session.commit()
        return True
    except SQLAlchemyError:
        db.session.rollback()
        return False

@app.route("/")
def pocetna():
    pretraga=request.args.get("pretraga", "")
    kategorija=request.args.get("kategorija", type=int)
    upit=db.select(Dogadjaj)

    if pretraga:
        upit=upit.where(
            Dogadjaj.naziv_dogadjaja.contains(pretraga)
        )

    if kategorija is not None:
        upit=upit.where(
            Dogadjaj.sifra_kategorije == kategorija
        )

    dogadjaji=db.session.scalars(upit).all()

    kategorije=db.session.scalars(
        db.select(KategorijaDogadjaja)).all()

    return render_template("index.html",
        dogadjaji=dogadjaji,
        kategorije=kategorije,
        pretraga=pretraga,
        kategorija=kategorija
    )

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
            
    karte=db.session.scalars(db.select(Karta)).all()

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
    kupci=db.session.scalars(db.select(Kupac)).all()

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

@app.route("/dogadjaj/<int:sifra>")
def detalji_dogadjaja(sifra):
    dogadjaj=db.get_or_404(Dogadjaj, sifra)

    organizator=db.get_or_404(
        Organizator, dogadjaj.sifra_organizatora)

    mesto=db.get_or_404(
        MestoOdrzavanja, dogadjaj.sifra_mesta)

    kategorija=db.get_or_404(
        KategorijaDogadjaja, dogadjaj.sifra_kategorije)

    status=db.get_or_404(
        StatusDogadjaja, dogadjaj.sifra_statusa_dogadjaja)

    upit=db.select(Karta, Sediste, TipKarte).join(
        Sediste, Karta.sifra_sedista==Sediste.sifra_sedista
    ).join(
        TipKarte, Karta.sifra_tipa_karte==TipKarte.sifra_tipa_karte
    ).join(
        StatusKarte, Karta.sifra_statusa_karte==StatusKarte.sifra_statusa_karte
    ).where(
        Karta.sifra_dogadjaja==sifra,
        StatusKarte.naziv_statusa_karte=="Dostupna"
    )

    karte=db.session.execute(upit).all()

    return render_template(
        "dogadjaj.html",
        dogadjaj=dogadjaj,
        organizator=organizator,
        mesto=mesto,
        kategorija=kategorija,
        status=status,
        karte=karte
    )

@app.route("/dogadjaj/dodaj", methods=["GET", "POST"])
def dodaj_dogadjaj():

    organizatori=db.session.scalars(db.select(Organizator)).all()
    mesta=db.session.scalars(db.select(MestoOdrzavanja)).all()
    kategorije=db.session.scalars(db.select(KategorijaDogadjaja)).all()
    statusi=db.session.scalars(db.select(StatusDogadjaja)).all()

    greska=None

    if request.method=="POST":
        naziv=request.form.get("naziv", "").strip()
        opis=request.form.get("opis", "")

        organizator=request.form.get("organizator", type=int)
        mesto=request.form.get("mesto", type=int)
        kategorija=request.form.get("kategorija", type=int)
        status=request.form.get("status", type=int)

        try:
            pocetak=datetime.fromisoformat(request.form.get("pocetak", ""))
            zavrsetak=datetime.fromisoformat(request.form.get("zavrsetak", ""))
        except ValueError:
            pocetak=None
            zavrsetak=None

        if not naziv or len(naziv)>100:
            greska="Unesite ispravan naziv događaja."

        elif not pocetak or not zavrsetak:
            greska="Unesite ispravan datum i vreme."

        elif zavrsetak<=pocetak:
            greska="Završetak mora biti posle početka."

        elif (
            organizator not in [o.sifra_organizatora for o in organizatori]
            or mesto not in [m.sifra_mesta for m in mesta]
            or kategorija not in [k.sifra_kategorije for k in kategorije]
            or status not in [s.sifra_statusa_dogadjaja for s in statusi]
        ):
            greska="Izaberite ispravne podatke."

        else:
            dogadjaj=Dogadjaj(
                naziv_dogadjaja=naziv,
                opis=opis,
                sifra_organizatora=organizator,
                sifra_mesta=mesto,
                sifra_kategorije=kategorija,
                sifra_statusa_dogadjaja=status,
                vreme_pocetka=pocetak,
                vreme_zavrsetka=zavrsetak
            )

            db.session.add(dogadjaj)
            if not sacuvaj_promene():
                return render_template("greska.html", poruka="Došlo je do greške prilikom čuvanja podataka."), 500

            return redirect(url_for("pocetna"), code=303)

    return render_template(
        "dodaj_dogadjaj.html",
        organizatori=organizatori,
        mesta=mesta,
        kategorije=kategorije,
        statusi=statusi,
        greska=greska
    )

@app.route("/dogadjaj/<int:sifra>/izmena", methods=["GET", "POST"])
def izmeni_dogadjaj(sifra):

    dogadjaj=db.get_or_404(Dogadjaj, sifra)

    kategorije=db.session.scalars(
        db.select(KategorijaDogadjaja)
    ).all()

    statusi=db.session.scalars(
        db.select(StatusDogadjaja)
    ).all()

    greska=None

    if request.method=="POST":

        naziv=request.form.get("naziv", "").strip()
        opis=request.form.get("opis", "")
        kategorija=request.form.get("kategorija", type=int)
        status=request.form.get("status", type=int)

        if not naziv or len(naziv)>100:
            greska="Unesite ispravan naziv."

        elif kategorija not in [k.sifra_kategorije for k in kategorije]:
            greska="Izaberite ispravnu kategoriju."

        elif status not in [s.sifra_statusa_dogadjaja for s in statusi]:
            greska="Izaberite ispravan status."

        else:
            dogadjaj.naziv_dogadjaja=naziv
            dogadjaj.opis=opis
            dogadjaj.sifra_kategorije=kategorija
            dogadjaj.sifra_statusa_dogadjaja=status

            if not sacuvaj_promene():
                return render_template("greska.html", poruka="Došlo je do greške prilikom čuvanja podataka."), 500

            return redirect(
                url_for("detalji_dogadjaja", sifra=sifra),
                code=303
            )

    return render_template(
        "izmeni_dogadjaj.html",
        dogadjaj=dogadjaj,
        kategorije=kategorije,
        statusi=statusi,
        greska=greska
    )

@app.route("/dogadjaj/<int:sifra>/brisanje", methods=["POST"])
def obrisi_dogadjaj(sifra):

    dogadjaj=db.get_or_404(Dogadjaj, sifra)

    upit=db.select(Karta).where(
        Karta.sifra_dogadjaja==sifra
    )

    karte=db.session.scalars(upit).all()

    if karte:
        return render_template(
            "greska.html",
            poruka="Nije moguće obrisati događaj za koji postoje karte."
        ), 409

    db.session.delete(dogadjaj)
    if not sacuvaj_promene():
        return render_template("greska.html", poruka="Došlo je do greške prilikom čuvanja podataka."), 500

    return redirect(url_for("pocetna"), code=303)

@app.route("/karta/<int:sifra>/kupovina", methods=["GET", "POST"])
def kupi_kartu(sifra):

    if request.method == "POST":
        karta=db.get_or_404(Karta, sifra, with_for_update=True)
    else:
        karta=db.get_or_404(Karta, sifra)

    dogadjaj=db.get_or_404(
        Dogadjaj, karta.sifra_dogadjaja
    )

    status=db.get_or_404(
        StatusKarte, karta.sifra_statusa_karte
    )

    status_dogadjaja=db.get_or_404(
        StatusDogadjaja, dogadjaj.sifra_statusa_dogadjaja
    )

    if status.naziv_statusa_karte !="Dostupna":
        return render_template(
            "greska.html",
            poruka="Karta nije dostupna."
        ), 409

    if status_dogadjaja.naziv_statusa_dogadjaja !="Aktivan" or dogadjaj.vreme_pocetka<=datetime.now():
        return render_template(
            "greska.html",
            poruka="Kupovina za ovaj događaj nije moguća."
        ), 409

    nacini_placanja=db.session.scalars(
        db.select(NacinPlacanja)
    ).all()

    greska=None

    if request.method=="POST":
        ime=request.form.get("ime", "").strip()
        prezime=request.form.get("prezime", "").strip()
        email=request.form.get("email", "").strip().lower()
        telefon=request.form.get("telefon", "").strip()
        placanje=request.form.get("placanje", type=int)
        
        if not ime or not prezime or len(ime)>50 or len(prezime)>50:
            greska="Unesite ispravno ime i prezime."
        elif not email or "@" not in email or len(email)>120:
            greska="Unesite ispravan email."
        elif len(telefon)>30:
            greska="Unesite ispravan telefon."
        elif placanje not in [n.sifra_nacina_placanja for n in nacini_placanja]:
            greska="Izaberite ispravan način plaćanja."
        else:
            try:
                kupac=db.session.scalars(db.select(Kupac).where(Kupac.email_kupca == email)).first()

                if kupac is None:
                    kupac=Kupac(
                        ime=ime,
                        prezime=prezime,
                        email_kupca=email,
                        telefon_kupca=telefon,
                        datum_registracije_kupca=date.today()
                    )
                    db.session.add(kupac)
                    db.session.flush()

                prodata=db.session.scalars(db.select(StatusKarte).where(StatusKarte.naziv_statusa_karte == "Prodata")).one()

                kupovina=Kupovina(
                    sifra_karte=sifra,
                    sifra_kupca=kupac.sifra_kupca,
                    sifra_nacina_placanja=placanje,
                    datum_kupovine=datetime.now()
                )

                db.session.add(kupovina)
                karta.sifra_statusa_karte=prodata.sifra_statusa_karte
                db.session.commit()

            except SQLAlchemyError:
                db.session.rollback()
                return render_template("greska.html", poruka="Došlo je do greške prilikom kupovine."), 500

            return redirect(url_for("detalji_dogadjaja", sifra=karta.sifra_dogadjaja), code=303)

    return render_template(
        "kupovina.html",
        karta=karta,
        dogadjaj=dogadjaj,
        nacini_placanja=nacini_placanja,
        greska=greska
    )

@app.route("/dogadjaj/<int:sifra>/dodaj-kartu", methods=["GET", "POST"])
def dodaj_kartu(sifra):

    dogadjaj=db.get_or_404(Dogadjaj, sifra)

    sedista=db.session.scalars(
        db.select(Sediste).where(
            Sediste.sifra_mesta==dogadjaj.sifra_mesta
        )
    ).all()

    tipovi=db.session.scalars(
        db.select(TipKarte)
    ).all()

    greska=None

    if request.method=="POST":

        sediste=request.form.get("sediste", type=int)
        tip=request.form.get("tip", type=int)
        cena=request.form.get("cena", type=int)

        postojeca=db.session.scalars(
            db.select(Karta).where(
                Karta.sifra_dogadjaja==sifra,
                Karta.sifra_sedista==sediste
            )
        ).first()

        if sediste not in [s.sifra_sedista for s in sedista]:
            greska="Izaberite ispravno sedište."

        elif tip not in [t.sifra_tipa_karte for t in tipovi]:
            greska="Izaberite ispravan tip karte."

        elif cena is None or cena <= 0:
            greska="Cena mora biti veća od nule."

        elif postojeca is not None:
            greska="Karta za ovo sedište već postoji."

        else:

            dostupna=db.session.scalars(
                db.select(StatusKarte).where(
                    StatusKarte.naziv_statusa_karte=="Dostupna"
                )
            ).one()

            karta=Karta(
                sifra_dogadjaja=sifra,
                sifra_sedista=sediste,
                sifra_tipa_karte=tip,
                sifra_statusa_karte=dostupna.sifra_statusa_karte,
                cena_karte=cena
            )

            db.session.add(karta)
            if not sacuvaj_promene():
                return render_template("greska.html", poruka="Došlo je do greške prilikom čuvanja podataka."), 500

            return redirect(
                url_for("detalji_dogadjaja", sifra=sifra),
                code=303
            )

    return render_template(
        "dodaj_kartu.html",
        dogadjaj=dogadjaj,
        sedista=sedista,
        tipovi=tipovi,
        greska=greska
    )

@app.route("/kupovine")
def pregled_kupovina():

    upit=db.select(
        Kupovina, Kupac, Karta, Dogadjaj, NacinPlacanja
    ).join(
        Kupac, Kupovina.sifra_kupca==Kupac.sifra_kupca
    ).join(
        Karta, Kupovina.sifra_karte==Karta.sifra_karte
    ).join(
        Dogadjaj, Karta.sifra_dogadjaja==Dogadjaj.sifra_dogadjaja
    ).join(
        NacinPlacanja,
        Kupovina.sifra_nacina_placanja==NacinPlacanja.sifra_nacina_placanja
    ).order_by(
        Kupovina.datum_kupovine.desc()
    )

    kupovine=db.session.execute(upit).all()

    return render_template(
        "kupovine.html",
        kupovine=kupovine
    )