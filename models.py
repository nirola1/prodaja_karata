from flask_sqlalchemy import SQLAlchemy

db=SQLAlchemy()

class KategorijaDogadjaja(db.Model):
    __tablename__= "kategorija_dogadjaja"

    sifra_kategorije=db.Column(db.Integer, primary_key=True)
    naziv_kategorije=db.Column(db.String(50), nullable=False)

class MestoOdrzavanja(db.Model):
    __tablename__="mesto_odrzavanja"

    sifra_mesta=db.Column(db.Integer, primary_key=True)
    naziv_mesta=db.Column(db.String(100), nullable=False)
    adresa=db.Column(db.String(150), nullable=False)
    grad=db.Column(db.String(50), nullable=False)
    kapacitet=db.Column(db.Integer, nullable=False)

class Organizator(db.Model):
    __tablename__="organizator"

    sifra_organizatora=db.Column(db.Integer, primary_key=True)
    naziv_organizatora=db.Column(db.String(100), nullable=False)
    email_organizatora=db.Column(db.String(130))
    telefon_organizatora=db.Column(db.String(30))
    poreski_broj=db.Column(db.String(9))
    maticni_broj=db.Column(db.String(8))
    bankovni_racun=db.Column(db.String(30))

class StatusDogadjaja(db.Model):
    __tablename__="status_dogadjaja"

    sifra_statusa_dogadjaja=db.Column(db.Integer, primary_key=True)
    naziv_statusa_dogadjaja=db.Column(db.String(50), nullable=False)

class Dogadjaj(db.Model):
    __tablename__="dogadjaj"

    sifra_dogadjaja=db.Column(db.Integer, primary_key=True)
    sifra_organizatora=db.Column(db.Integer, db.ForeignKey("organizator.sifra_organizatora"), nullable=False)
    sifra_mesta=db.Column(db.Integer, db.ForeignKey("mesto_odrzavanja.sifra_mesta"), nullable=False)
    sifra_kategorije=db.Column(db.Integer, db.ForeignKey("kategorija_dogadjaja.sifra_kategorije"), nullable=False)
    sifra_statusa_dogadjaja=db.Column(db.Integer, db.ForeignKey("status_dogadjaja.sifra_statusa_dogadjaja"), nullable=False)
    naziv_dogadjaja=db.Column(db.String(100), nullable=False)
    opis=db.Column(db.Text)
    vreme_pocetka=db.Column(db.DateTime, nullable=False)
    vreme_zavrsetka=db.Column(db.DateTime, nullable=False)

class Sediste(db.Model):
    __tablename__="sediste"

    sifra_sedista=db.Column(db.Integer, primary_key=True)
    sifra_mesta=db.Column(db.Integer, db.ForeignKey("mesto_odrzavanja.sifra_mesta"), nullable=False)
    sektor=db.Column(db.String(50), nullable=False)
    red=db.Column(db.Integer, nullable=False)
    broj=db.Column(db.Integer, nullable=False)

class TipKarte(db.Model):
    __tablename__="tip_karte"

    sifra_tipa_karte=db.Column(db.Integer, primary_key=True)
    naziv_tipa_karte=db.Column(db.String(50), nullable=False)

class StatusKarte(db.Model):
    __tablename__="status_karte"

    sifra_statusa_karte=db.Column(db.Integer, primary_key=True)
    naziv_statusa_karte=db.Column(db.String(50), nullable=False)

class Karta(db.Model):
    __tablename__="karta"

    sifra_karte=db.Column(db.Integer, primary_key=True)
    sifra_dogadjaja=db.Column(db.Integer, db.ForeignKey("dogadjaj.sifra_dogadjaja"), nullable=False)
    sifra_sedista=db.Column(db.Integer, db.ForeignKey("sediste.sifra_sedista"), nullable=False)
    sifra_tipa_karte=db.Column(db.Integer, db.ForeignKey("tip_karte.sifra_tipa_karte"), nullable=False)
    sifra_statusa_karte=db.Column(db.Integer, db.ForeignKey("status_karte.sifra_statusa_karte"), nullable=False)
    cena_karte=db.Column(db.Integer, nullable=False)

class Kupac(db.Model):
    __tablename__="kupac"

    sifra_kupca=db.Column(db.Integer, primary_key=True)
    ime=db.Column(db.String(50), nullable=False)
    prezime=db.Column(db.String(50), nullable=False)
    email_kupca=db.Column(db.String(120), nullable=False)
    telefon_kupca=db.Column(db.String(30))
    datum_rodjenja=db.Column(db.Date)
    datum_registracije_kupca=db.Column(db.Date, nullable=False)

class NacinPlacanja(db.Model):
    __tablename__="nacin_placanja"

    sifra_nacina_placanja=db.Column(db.Integer, primary_key=True)
    naziv_nacina_placanja=db.Column(db.String(50), nullable=False)

class Kupovina(db.Model):
    __tablename__="kupovina"

    sifra_kupovine=db.Column(db.Integer, primary_key=True)
    sifra_karte=db.Column(db.Integer, db.ForeignKey("karta.sifra_karte"), nullable=False)
    sifra_kupca=db.Column(db.Integer, db.ForeignKey("kupac.sifra_kupca"), nullable=False)
    sifra_nacina_placanja=db.Column(db.Integer, db.ForeignKey("nacin_placanja.sifra_nacina_placanja"), nullable=False)
    datum_kupovine=db.Column(db.DateTime, nullable=False)