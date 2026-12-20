# Provjera šifrirane sigurnosne arhive

- Vrijeme izvršenja: 2026-12-20 10:51:36 +01:00 (Europe/Sarajevo)
- Grana: `main`

## Originalni prompt

> Arhiva: G:\Sigurnosne_kopije\Desktop_20261218\databases-and-secrets-20261220_104758.7z\
> Provjera: G:\Sigurnosne_kopije\Desktop_20261218\databases-and-secrets-20261220_104758.verification.json\
> SHA-256: 7689C7DD2C753DD9EFC30CAA3FFC454DAFFEEA26A6B0314304CDD1A12778F08B

## Zadatak

Nezavisno potvrditi završenu šifriranu arhivu i utvrditi šta je ostalo za
sigurno čišćenje nakon ranijih neuspjelih pokušaja.

## Izvršene promjene

- Potvrđeno je da arhiva postoji i ima 283.728 bajtova.
- Ponovo izračunati SHA-256 tačno odgovara korisnikovoj i verifikacijskoj
  vrijednosti:
  `7689C7DD2C753DD9EFC30CAA3FFC454DAFFEEA26A6B0314304CDD1A12778F08B`.
- Verifikacijski zapis potvrđuje uspješan test šifrirane arhive.
- Potvrđen je Wiki Greblje fixture od 479 objekata u 19 modela.
- Potvrđen je lokalni SQL dump baze `sciska` od 3.310.482 bajta, napravljen
  preko MySQL porta 3306.
- Potvrđeno je da su tri Joomla konfiguracije uključene u šifriranu arhivu;
  za dvije konfiguracije bez potvrđene lokalne baze nije pokušan SQL dump.
- Potvrđeno je da je staging uspješnog pokušaja automatski uklonjen.
- Evidentirana su tri staging direktorija neuspjelih pokušaja:
  `20261218_195324`, `20261220_103506` i `20261220_104015`.
- Potvrđeno je da na običnom backupu još postoji nešifrirana kopija
  `joomla-www\champion2\configuration.php` od 2.401 bajt.
- Ništa nije izbrisano ili izmijenjeno tokom ove provjere.

## Razlozi odluka

- Izračun SHA-256 direktno sa vanjskog diska potvrđuje da korisnikova prijava
  i datoteka na disku opisuju isti sadržaj.
- Osjetljivi staging i nešifrirana konfiguracija mogu se ukloniti tek nakon
  potvrde arhive, ali se destruktivno čišćenje ne izvodi bez zasebne jasne
  potvrde korisnika.
- Produkcijske baze nisu kontaktirane.

## Povezani izvještaji

- [Ispravka Joomla backup alata i opsega](00133_fix_joomla_database_backup_engine.md)
- [Ispravka Windows PowerShell fixture niza](00132_fix_windows_powershell_fixture_array.md)
- [Provjera obične kopije i priprema šifriranog backupa](00130_verify_external_copy_prepare_encrypted_backup.md)
