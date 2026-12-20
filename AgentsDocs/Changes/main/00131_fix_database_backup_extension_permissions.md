# Ispravka izvoza baze nakon zabrane pristupa PointCloud tabeli

- Vrijeme izvršenja: 2026-12-18 19:59:33 +01:00 (Europe/Sarajevo)
- Grana: `main`

## Originalni prompt

> Kreiram PostgreSQL dump...\
> pg_dump: error: query failed: ERROR:  permission denied for table pointcloud_formats\
> pg_dump: detail: Query was: COPY public.pointcloud_formats (pcid, srid, schema) TO stdout;\
> PostgreSQL dump nije uspio (kod 1).\
> At C:\wiki-groblje\backups\Backup-Desktop-Databases-And-Secrets-To-G.ps1:137 char:13\
> \+             throw "PostgreSQL dump nije uspio (kod $LASTEXITCODE)."\
> \+             ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\
> &nbsp;   \+ CategoryInfo          : OperationStopped: (PostgreSQL dump nije uspio (kod 1).:String) [], RuntimeException\
> &nbsp;   \+ FullyQualifiedErrorId : PostgreSQL dump nije uspio (kod 1).

## Zadatak

Utvrditi zašto je druga faza sigurnosne kopije zaustavljena i pripremiti
najmanju sigurnu ispravku bez proširivanja ovlasti aplikacijskog korisnika nad
tehničkim tabelama PostgreSQL ekstenzija.

## Izvršene promjene

- Potvrđeno je da je `pg_dump` zaustavljen na tabeli
  `public.pointcloud_formats`, koja pripada dodatnoj prostornoj ekstenziji, a
  nije aplikacijski sadržaj Wiki Greblje.
- Lokalna, Git-ignorirana skripta
  `backups/Backup-Desktop-Databases-And-Secrets-To-G.ps1` više ne poziva
  `pg_dump` niti koristi `PGPASSWORD`.
- Skripta sada kroz projektni virtualni Python izvozi `auth.group`,
  `auth.user` i sve `graves` modele u UTF-8 Django fixture sa prirodnim
  ključevima.
- Prije nastavka skripta provjerava da je fixture validan i neprazan JSON, da
  ne sadrži modele izvan odobrenog skupa te da sadrži šest obaveznih modela.
- Verifikacijski JSON sada bilježi naziv i veličinu fixturea, ukupan broj
  objekata i broj objekata po modelu.
- Opis prethodno pripremljene druge faze u izvještaju `00130` usklađen je sa
  stvarnim postupkom.
- PowerShell parser i `git diff --check` završili su bez grešaka. Skripta nije
  izvršena u ovoj sesiji.

## Razlozi odluka

- Davanje dodatnih prava aplikacijskom korisniku nad PointCloud tabelama bilo
  bi nepotrebno proširenje ovlasti i u backup bi uključilo tehnički sadržaj
  ekstenzija koji se ponovo uspostavlja migracijama i instalacijom ekstenzija.
- Django fixture je već provjeren način prenosa stvarnih Wiki Greblje podataka
  između desktopa i laptopa, a ostavlja lokalnu konfiguraciju i tajne u
  zasebnom šifriranom dijelu iste arhive.
- Djelimični staging neuspjelog pokušaja nije uklonjen, jer se materijalne
  datoteke ne brišu prije uspješnog zamjenskog backupa i zasebne provjere.

## Povezani izvještaji

- [Raniji USB izvoz aplikacijskih podataka](00056_prepare_usb_transfer_package.md)
- [Provjera obične kopije i priprema šifriranog backupa](00130_verify_external_copy_prepare_encrypted_backup.md)
