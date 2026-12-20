# Ispravka Joomla database backup alata i opsega

- Vrijeme izvršenja: 2026-12-20 10:46:11 +01:00 (Europe/Sarajevo)
- Grana: `main`

## Originalni prompt

> Ako je problem ovo mogu ja pripremiti backup baza korišternjem akeeba. Opet se desila greška:  Kreiram Django izvoz aplikacijskih podataka...\
> Using CPU. Note: This module is much faster with a GPU.\
> [...........................................................................]\
> Django izvoz: 479 objekata u 19 modela.\
> Kreiram Joomla dump: sciska...\
> mysqldump.exe: Got error: 1049: "Unknown database 'sciska'" when selecting the database\
> Joomla dump nije uspio: sciska (kod 2).\
> At C:\wiki-groblje\backups\Backup-Desktop-Databases-And-Secrets-To-G.ps1:232 char:17\
> \+ ...             throw "Joomla dump nije uspio: $($taskConfig.Name) (kod $ ...\
> \+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\
> &nbsp;   \+ CategoryInfo          : OperationStopped: (Joomla dump nije uspio: sciska (kod 2).:String) [], RuntimeException\
> &nbsp;   \+ FullyQualifiedErrorId : Joomla dump nije uspio: sciska (kod 2).

## Zadatak

Utvrditi zašto lokalna Joomla baza `sciska` nije pronađena i odlučiti da li je
potreban Akeeba backup ili ispravka lokalne sigurnosne skripte.

## Izvršene promjene

- Potvrđeno je da WAMP ima MySQL 8.4 na portu 3306 i MariaDB 11.4 na portu
  3307.
- Potvrđeno je da baza `sciska` postoji u MySQL data direktoriju, dok MariaDB
  data direktorij sadrži samo sistemske baze.
- Skripta je ranije koristila MariaDB `mysqldump`, koji je iz svog `my.ini`
  preuzeo port 3307. Zamijenjen je MySQL 8.4 alatom i eksplicitnim portom 3306.
- Samo dokazana lokalna baza `sciska` označena je za SQL dump.
- Konfiguracije `sciska\Joomla` i `champion2` koriste imena baza koja nisu
  potvrđena lokalno. Skripta ih sprema u šifriranu arhivu, ali ne pokušava
  pristupati njihovim bazama niti produkciji.
- Otkriveno je da se `champion2\configuration.php` nalazi u običnoj kopiji na
  vanjskom disku. Skripta prve faze je ispravljena da ga ubuduće izostavlja i
  provjerava njegovo odsustvo.
- Postojeća obična kopija nije mijenjana niti je osjetljiva datoteka iz nje
  brisana u ovoj sesiji.

## Razlozi odluka

- Greška nije posljedica oštećene ili nestale baze, nego pogrešnog klijentskog
  alata i automatski odabranog porta.
- Nije dozvoljeno nagađati mapiranje produkcijskih imena baza na lokalne baze
  niti pristupati produkciji u okviru lokalnog sigurnosnog kopiranja.
- Akeeba ostaje koristan dodatni aplikacijski backup, ali nije potrebna kao
  zamjena za dokazani lokalni SQL dump i šifriranu kopiju konfiguracija.
- Nešifriranu kopiju `champion2` konfiguracije treba ukloniti sa `G:` tek nakon
  uspješnog stvaranja i provjere zamjenske šifrirane arhive.

## Povezani izvještaji

- [Ispravka Windows PowerShell fixture niza](00132_fix_windows_powershell_fixture_array.md)
- [Priprema sigurnosne kopije](00129_prepare_emergency_external_backup.md)
