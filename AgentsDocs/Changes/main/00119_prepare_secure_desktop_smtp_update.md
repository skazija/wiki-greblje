# Priprema sigurnog ažuriranja desktop SMTP postavki

- Datum i vrijeme izvršenja: 2026-11-27 18:09:37 +01:00 (Europe/Sarajevo)
- Git grana: `main`

## Originalni prompt

> smtp prijatelju nije radio zbog toga što gmail račun sa kojeg sam slao nije imao dvostruku autentifikaciju. Sad sam kreirao novi račun samo za slanje i na njemu uključio dvostruku autentifikaciju i testna poruka na SMTP Tesl tool sajtu je prošla. sada bi trebao podesiti postavke u .env za desktop

## Zadatak

Pripremiti siguran način da se desktop `.env` prebaci na novi Gmail SMTP račun bez unošenja App Passworda u razgovor, Git ili izvještaj.

## Promjene

- Provjereno je samo prisustvo potrebnih SMTP ključeva u `.env`, bez prikazivanja vrijednosti.
- Potvrđeno je da Git ignoriše `.env` i `.env.*` datoteke.
- Kreiran je lokalni, Git-ignorisani pomoćnik `.env.smtp-setup.ps1`.
- Pomoćnik traži Gmail adresu i App Password kroz zaštićeni Windows credential prompt, validira unos, ažurira isključivo SMTP ključeve i ne ispisuje tajnu.
- `.env` još nije promijenjen jer korisnik treba lično unijeti novu tajnu u lokalni prompt.
- Nije poslana probna poruka i nije pristupano produkciji.

## Razlozi za odluke

- App Password se ne smije slati kroz razgovor niti zapisivati u praćene datoteke.
- Privremena datoteka se provjerava prije prepisivanja `.env` i uklanja se u `finally` bloku.
- Eksplicitno su postavljeni Gmail SMTP host, port, TLS/SSL i Django SMTP backend kako konfiguracija ne bi zavisila od razvojnih zadanih vrijednosti.

## Povezani izvještaji

- [00116 — zaštićeni Centar za uputstva i Google SMTP](00116_protected_guide_center_google_smtp.md)
- [00118 — provjera postojeće desktop testne baze](00118_verify_existing_desktop_test_database.md)
