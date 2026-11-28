# Vizuelni pregled Centra za uputstva na desktopu

- Datum i vrijeme izvršenja: 2026-11-27 18:33:22 +01:00 (Europe/Sarajevo)
- Git grana: `main`

## Originalni prompt

> Korisnik je, u nastavku zahtjeva za vizuelni pregled, priložio dva snimka ekrana: Centar za uputstva i gornji dio uputstva za unos groba.

## Zadatak

Vizuelno pregledati desktop prikaz Centra za uputstva i uputstva za unos groba te povezati nalaz s postojećim predlošcima i CSS pravilima.

## Nalaz

- Centar vizuelno pripada postojećem Wiki Greblje sistemu: boje, tipografija, kartice, ikone i dugmad su dosljedni.
- Naslov, uvod i dvije osnovne kartice imaju jasnu hijerarhiju; kartice su jednake visine i njihove akcije su poravnate.
- Uputstvo za unos groba ima dobru desktop strukturu: diskretna putanja, jasan naslov, uvod, ljepljivi sadržaj lijevo i linearne cjeline desno.
- Snimak prikazuje administratorsku navigaciju, ali samo opća uputstva. To odgovara prihvaćenoj odluci da stručna i urednička uputstva zavise od grupa `Stručnjaci` i `Urednici`, a ne samo od `is_staff` ili `is_superuser` statusa.
- Gornja navigacija je na prikazanoj širini vrlo zgusnuta, a više stavki se prelama u dva reda. Potrebna je posebna provjera tablet i mobilnog menija.
- Sekundarni tekst, putanja i sitne verzalne oznake djeluju svijetlo i malo; prije izmjene treba provjeriti kontrast i čitljivost na stvarnom mobilnom uređaju.
- Uvodna rečenica `Za unos su dovoljni groblje i osnovni podaci...` može se jezički precizirati u `Za unos su dovoljni osnovni podaci o groblju i grobu...`.
- Uputstvu još nedostaju planirane originalne fotografije i snimci ekrana, ali tekstualna struktura je spremna da ih primi.

## Preporučeni naredni pregled

1. Fotografisanje spomenika i natpisa, gornji i reprezentativni donji dio stranice.
2. Donji dio uputstva za unos groba, uključujući završne akcije.
3. Centar i jedno uputstvo na mobilnoj širini radi provjere navigacije, kartica, sadržaja i veličine teksta.
4. Prikaz korisnika u grupi `Urednici` i/ili `Stručnjaci` radi provjere dodatnih kartica.

## Promjene

- Izvršen je samo vizuelni i izvorni pregled.
- Kreiran je ovaj izvještaj.
- Aplikacijski kod, CSS, predlošci, baza, korisničke uloge i produkcija nisu mijenjani.

## Razlozi za odluke

- Desktop snimci potvrđuju osnovni dizajn, ali nisu dovoljni za zaključak o responzivnosti.
- Sitne vizuelne izmjene treba raditi tek nakon mobilnog snimka kako se ne bi nepotrebno narušio postojeći dizajn sistem.

## Povezani izvještaji

- [00116 — zaštićeni Centar za uputstva i Google SMTP](00116_protected_guide_center_google_smtp.md)
- [00117 — pregled prioriteta i obima mobilne aplikacije](00117_review_project_priorities_and_mobile_scope.md)
