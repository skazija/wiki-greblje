# Vizuelni pregled Centra za uputstva za urednika

- Datum i vrijeme izvršenja: 2026-11-27 18:35:59 +01:00 (Europe/Sarajevo)
- Git grana: `main`

## Originalni prompt

> Ovo je slučaj sa uredničkom prijavom

Korisnik je priložio snimak Centra za uputstva korisnika koji pripada uredničkoj ulozi.

## Zadatak

Vizuelno provjeriti prikaz Centra za uputstva i kontrolu dostupnih kartica za korisnika iz grupe `Urednici`.

## Nalaz

- Prikazana su oba opća uputstva i kartica `Urednička provjera zapisa`.
- Kartica stručne klasifikacije nije prikazana, što potvrđuje odvajanje grupa `Urednici` i `Stručnjaci`.
- Urednički odjeljak je jasno odvojen, vizuelno dosljedan osnovnim karticama i uredno se završava prije podnožja.
- Jedna urednička kartica ostaje u lijevoj polovini dvokolonske mreže. Poravnanje s prvom osnovnom karticom je dosljedno i nije funkcionalni problem, iako ostavlja veću praznu površinu desno.
- Naslov `Stručna i urednička uputstva` spominje stručna uputstva i kada ih trenutni korisnik ne vidi. Neutralniji naslov `Uputstva prema ulozi` bio bi jasniji u svim kombinacijama prava.
- Oznaka `Uloga Urednici` može se jezički pojednostaviti u `Za urednike` ili precizirati u `Grupa Urednici`.
- Ranije uočena zgusnutost gornje navigacije ostaje vidljiva i treba je provjeriti na manjim širinama.

## Promjene

- Izvršen je samo vizuelni pregled priloženog snimka.
- Kreiran je ovaj izvještaj.
- Kod, CSS, predlošci, uloge, baza i produkcija nisu mijenjani.

## Razlozi za odluke

- Kontrola pristupa je vizuelno potvrđena i ne zahtijeva funkcionalnu izmjenu.
- Tekstualne dorade treba objediniti s ostalim sitnim poboljšanjima nakon mobilnog i stručnog prikaza.

## Povezani izvještaji

- [00122 — vizuelni pregled Centra za uputstva na desktopu](00122_visual_review_guide_center_desktop.md)
- [00116 — zaštićeni Centar za uputstva i Google SMTP](00116_protected_guide_center_google_smtp.md)
