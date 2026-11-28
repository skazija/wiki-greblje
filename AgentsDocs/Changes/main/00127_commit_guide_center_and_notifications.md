# Priprema commita Centra za uputstva i obavijesti o registraciji

- **Datum i vrijeme izvršenja:** 2026-11-28 16:48:43 +01:00 (Europe/Sarajevo)
- **Git grana:** `main`

## Originalni prompt

> Hoćeš li odraditi i Commit a da sutra onda prebacimo stanje na Dell i laptop? Znaš da smo i na laptopu napravili potpuno isto radno okruženje?

## Opis zadatka

Pregledati sve akumulirane projektne izmjene za Centar za uputstva i
administratorske obavijesti o registraciji te ih objediniti u jedan lokalni
Git commit. Push nije dio ovog zadatka; usklađivanje Della i laptopa planirano
je za naredni nastavak rada.

## Izvršene promjene

- Pregledani su Git status, praćene izmjene i sve nove datoteke.
- Potvrđeno je da je `.env` ignorisan i da nije dio commita.
- Provjereno je da izmijenjeni kod koristi varijable okruženja umjesto
  doslovno upisanih SMTP lozinki ili API ključeva.
- Za commit su pripremljeni:
  - obavijest administratorima o novoj registraciji i pripadajući testovi;
  - zaštićeni Centar za uputstva, četiri vodiča, stilovi i testovi;
  - izvorni Word dokumenti korisničkih uputstava;
  - plan fotografija za sva uputstva;
  - ažurirana projektna i operativna dokumentacija;
  - izvještaji `00115–00127` koji čuvaju tok rada.
- Lokalne tajne, baze, media, backup i razvojno okruženje nisu dodani u Git.
- Automatski staging je zaustavljen prije bilo kakve Git izmjene jer trenutna
  Codex sesija ima samo pravo čitanja nad `.git` direktorijem; Git nije mogao
  kreirati `.git/index.lock`. Nijedna datoteka nije ostala staged i commit nije
  napravljen.

## Razlozi za odluke

- Jedan commit predstavlja zaokruženu funkcionalnu cjelinu: registracijske
  obavijesti i dokumentacijsku podršku registrovanim korisnicima.
- Izvorni Word dokumenti ostaju u repozitoriju kao uređivački izvori budućih
  dopuna vodiča.
- `.env` mora ostati lokalna datoteka jer sadrži SMTP i druge tajne koje se ne
  prenose preko GitHuba; svaki uređaj zadržava vlastitu lokalnu konfiguraciju.
- Planiran je commit bez pusha kako bi se objava i povlačenje na druga dva
  uređaja obavili zajedno u narednom kontrolisanom koraku.

## Provjere

- `python manage.py test --keepdb --noinput`: **43 testa prošla**.
- Django system check: **bez problema**.
- Vizuelno su potvrđeni Centar za uputstva i izmijenjeni uvod u unos groba.
- `git diff --check`: bez grešaka.
- Staging/commit nije bilo moguće izvršiti iz ove sesije jer je `.git` dostupan
  samo za čitanje; potreban je jedan lokalni Git korak izvan sandboxa.

## Povezani izvještaji

- [00116 — protected guide center and Google SMTP](00116_protected_guide_center_google_smtp.md)
- [00121 — confirm desktop SMTP delivery](00121_confirm_desktop_smtp_delivery.md)
- [00125 — review all guides for editor and mobile](00125_review_all_guides_for_editor_mobile.md)
- [00126 — prepare guide photography plan](00126_prepare_guide_photography_plan.md)
