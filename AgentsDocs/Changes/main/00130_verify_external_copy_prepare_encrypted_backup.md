# Provjera kopije i priprema šifriranog backupa

- Vrijeme izvršenja: 2026-12-18 19:32:35 +01:00 (Europe/Sarajevo)
- Grana: `main`

## Originalni prompt

> KOPIRANJE DATOTEKA JE ZAVRSENO.\
> Odrediste: G:\Sigurnosne_kopije\Desktop_20261218\
> Manifest: G:\Sigurnosne_kopije\Desktop_20261218\file-copy-manifest-20261218_184836.json\
> Baze i lokalne tajne jos NISU ukljucene.

## Zadatak

Provjeriti završenu kopiju i pripremiti sigurnu drugu fazu za baze i lokalne
tajne.

## Izvršene promjene

- Potvrđeno je da sva četiri odredišta imaju isti broj datoteka i bajtova kao
  rezultat zabilježen u manifestu.
- Potvrđena su četiri robocopy loga, svaki sa završnim redom i bez ERROR
  linija.
- Potvrđeno je da `.env` i dvije Joomla root konfiguracije nisu prisutne u
  običnoj kopiji.
- Utvrđeno je da je ostalo 232,15 GiB slobodnog prostora na `G:`.
- Ispravljena je lokalna skripta prve faze tako da robocopy tekst ne ulazi u
  polje izlaznog koda budućih manifesta.
- Kreirana je lokalna, Git-ignorirana skripta
  `backups/Backup-Desktop-Databases-And-Secrets-To-G.ps1` za svježi Django
  izvoz aplikacijskih podataka, Joomla dumpove, šifriranu 7-Zip arhivu, test
  arhive i SHA-256 potvrdu.

## Razlozi odluka

- Prva kopija je potpuna za neosjetljive datoteke, ali backup nije završen bez
  baza i lokalnih konfiguracija.
- Izvozi baza i konfiguracije sadrže lične podatke i vjerodajnice, pa se
  čuvaju u arhivi sa šifriranim imenima datoteka (`-mhe=on`).
- Staging se briše tek nakon uspješnog testa arhive i uz provjeru da je putanja
  unutar tačno određenog staging direktorija.

## Povezani izvještaji

- [Priprema sigurnosne kopije](00129_prepare_emergency_external_backup.md)
