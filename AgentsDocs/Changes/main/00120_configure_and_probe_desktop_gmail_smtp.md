# Konfiguracija i proba desktop Gmail SMTP-a

- Datum i vrijeme izvršenja: 2026-11-27 18:17:03 +01:00 (Europe/Sarajevo)
- Git grana: `main`

## Originalni prompt

> kada sam pokrenuo kod, javio je da nije pronašao .env Ja sam u -env pomoću VSC podesio parametre. Možeš li sada isprobati?

## Zadatak

Provjeriti ručno unesene desktop SMTP postavke bez prikazivanja tajni, ispraviti preostala neslaganja i poslati jednu kontrolnu poruku kroz Django.

## Promjene i rezultat

- Potvrđeno je da `C:\wiki-groblje\.env` postoji.
- Provjereno je prisustvo potrebnih SMTP vrijednosti bez njihovog prikazivanja.
- Prva logička provjera zaustavila je slanje jer `DEFAULT_FROM_EMAIL` i `SERVER_EMAIL` nisu odgovarali novom `EMAIL_HOST_USER`.
- Lokalnim Git-ignorisanim pomoćnikom `.env.smtp-align.ps1` te dvije vrijednosti su usklađene s već unesenim SMTP korisnikom, a eksplicitno je postavljen Django SMTP backend.
- Naknadna provjera potvrdila je Gmail host, port 587, TLS uključen, SSL isključen, administratorskog primaoca, SMTP korisnika, App Password i usklađene adrese pošiljaoca.
- Poslana je jedna poruka s predmetom `Kontrolna SMTP poruka` pozivom `mail_admins(..., fail_silently=False)`.
- SMTP poziv završio je bez izuzetka. Instalirana Django 6 implementacija `mail_admins()` ne vraća broj poruka, pa je povratna vrijednost `None` očekivana i nije greška.
- Korisnik je u 18:17:57 +01:00 potvrdio stvarni prijem kontrolne poruke. Desktop Django SMTP tok je time potvrđen od konfiguracije do prijemnog sandučeta.
- Vrijednosti adresa i App Password nisu prikazane u izlazu ili izvještaju.
- Produkcija, aplikacijski kod i baza nisu mijenjani.

## Razlozi za odluke

- Poruka nije poslana dok sva sigurnosno relevantna SMTP pravila nisu prošla lokalnu provjeru.
- Administratorska adresa primaoca nije automatski mijenjana jer može namjerno biti drugačija od tehničkog Gmail računa pošiljaoca.
- `fail_silently=False` osigurava da autentifikacijska, TLS ili mrežna greška zaustavi probu i bude vidljiva bez skrivanja problema.

## Povezani izvještaji

- [00119 — priprema sigurnog ažuriranja desktop SMTP postavki](00119_prepare_secure_desktop_smtp_update.md)
- [00116 — zaštićeni Centar za uputstva i Google SMTP](00116_protected_guide_center_google_smtp.md)
- [00121 — potvrda prijema desktop SMTP poruke](00121_confirm_desktop_smtp_delivery.md)
