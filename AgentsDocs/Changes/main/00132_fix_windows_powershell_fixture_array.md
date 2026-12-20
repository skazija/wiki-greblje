# Ispravka provjere fixturea u Windows PowerShellu 5.1

- Vrijeme izvršenja: 2026-12-20 10:37:48 +01:00 (Europe/Sarajevo)
- Grana: `main`

## Originalni prompt

> Kreiram Django izvoz aplikacijskih podataka...\
> Using CPU. Note: This module is much faster with a GPU.\
> [...........................................................................]\
> Django izvoz sadrzi neocekivane modele.\
> At C:\wiki-groblje\backups\Backup-Desktop-Databases-And-Secrets-To-G.ps1:187 char:13\
> \+             throw 'Django izvoz sadrzi neocekivane modele.'\
> \+             ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\
> &nbsp;   \+ CategoryInfo          : OperationStopped: (Django izvoz sadrzi neocekivane modele.:String) [], RuntimeException\
> &nbsp;   \+ FullyQualifiedErrorId : Django izvoz sadrzi neocekivane modele.

## Zadatak

Utvrditi koji je model zaustavio provjeru Django fixturea, bez prikazivanja
ličnih ili drugih korisničkih podataka, te ispraviti lažno upozorenje.

## Izvršene promjene

- Očitani su isključivo nazivi modela i njihovi zbirni brojevi iz posljednjeg
  staging fixturea.
- Potvrđeno je 479 objekata u 19 dozvoljenih modela i nijedan neočekivani
  model.
- Utvrđeno je da Windows PowerShell 5.1 tretira rezultat `ConvertFrom-Json`
  za korijenski JSON niz kao jedan pipeline objekt, zbog čega je prethodna
  provjera pogrešno spojila sve nazive modela.
- Skripta sada nakon parsiranja ponovo emituje niz kroz pipeline i tako dobiva
  pojedinačne fixture objekte u Windows PowerShellu 5.1 i novijem PowerShellu.
- Ispravljena provjera je nad postojećim fixtureom u Windows PowerShellu
  5.1 potvrdila 479 objekata, 19 modela i nula neočekivanih modela.
- Nije otvoren sadržaj pojedinačnih zapisa, nije kreirana arhiva i ništa nije
  izbrisano.

## Razlozi odluka

- Fixture je sadržajno ispravan; potrebno je popraviti samo kompatibilnost
  provjere sa PowerShell verzijom kojom korisnik pokreće skriptu.
- Broj korisnika je porastao sa četiri na pet, pa je ukupno 479 umjesto ranijih
  478 objekata. To je očekivana promjena stvarnih podataka, a ne greška.
- Neuspjeli staging ostaje sačuvan dok nova šifrirana arhiva ne bude uspješno
  napravljena i provjerena.

## Povezani izvještaji

- [Ispravka izvoza nakon zabrane pristupa PointCloud tabeli](00131_fix_database_backup_extension_permissions.md)
- [Provjera obične kopije i priprema šifriranog backupa](00130_verify_external_copy_prepare_encrypted_backup.md)
