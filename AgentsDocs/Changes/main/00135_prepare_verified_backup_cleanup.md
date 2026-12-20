# Priprema provjerenog čišćenja osjetljivih ostataka

- Vrijeme izvršenja: 2026-12-20 10:53:34 +01:00 (Europe/Sarajevo)
- Grana: `main`

## Originalni prompt

> može

## Zadatak

Nakon korisnikove potvrde pripremiti sigurno uklanjanje tri staging
direktorija neuspjelih pokušaja i jedne nešifrirane Joomla konfiguracije iz
obične kopije na vanjskom disku.

## Izvršene promjene

- Kreirana je Git-ignorirana skripta
  `backups/Cleanup-Verified-Desktop-Backup.ps1`.
- Skripta prije bilo kakvog brisanja ponovo potvrđuje Maxtor marker, postojanje
  izvorne `champion2` konfiguracije, SHA-256 arhive, veličinu arhive,
  `archive_test_passed` i zapis o šifriranoj `champion2` konfiguraciji.
- Skripta je ograničena na nešifriranu kopiju
  `G:\Sigurnosne_kopije\Desktop_20261218\joomla-www\champion2\configuration.php`
  i tri tačno imenovana staging direktorija: `20261218_195324`,
  `20261220_103506` i `20261220_104015`.
- Putanje se prije brisanja normalizuju i provjeravaju da pripadaju tačno
  dozvoljenim roditeljskim direktorijima. Staging linkovi i reparse pointi se
  odbijaju.
- Skripta ne briše izvornu konfiguraciju na `D:`, potvrđenu arhivu niti
  verifikacijski zapis.
- Skripta nije izvršena u ograničenoj Codex sesiji, jer vanjski disk nije
  zapisiv iz te sesije.

## Razlozi odluka

- Korisnik je izričito odobrio čišćenje nakon nezavisno potvrđene šifrirane
  arhive.
- Ponovna provjera arhive unutar same cleanup skripte sprječava uklanjanje
  jedinih dostupnih kopija ako se disk ili datoteke promijene između provjere
  i izvršenja.
- Eksplicitne putanje i zabrana reparse pointa ograničavaju destruktivnu
  operaciju na prethodno pregledane ciljeve.

## Povezani izvještaji

- [Provjera šifrirane sigurnosne arhive](00134_verify_encrypted_external_backup.md)
- [Ispravka Joomla backup alata i opsega](00133_fix_joomla_database_backup_engine.md)
