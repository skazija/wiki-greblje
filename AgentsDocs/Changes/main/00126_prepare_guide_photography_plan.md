# Plan fotografija za sva uputstva

- **Datum i vrijeme izvršenja:** 2026-11-28 16:37:57 +01:00 (Europe/Sarajevo)
- **Git grana:** `main`

## Originalni prompt

> OK, slažem se. Samo bi te zamolio da mi pripremiš listu fotografija koje trebam pripremiti  sa opisom šta treba da sadrže, za sva uputstva. Tako da mogu polahko pripremati fotorgafije.

## Opis zadatka

Pripremiti trajnu i praktičnu listu terenskih fotografija i snimaka ekrana
potrebnih za sva postojeća uputstva, tako da se materijal može prikupljati
postepeno. U sklopu ranije odobrenog nastavka trebalo je primijeniti i tri
dogovorene tekstualne dorade u Centru za uputstva.

## Izvršene promjene

- Kreiran je `docs/PLAN_FOTOGRAFIJA_ZA_UPUTSTVA.md`.
- Plan sadrži prioritete `P1–P3` i jednoznačne oznake materijala:
  - `F01–F15` za zajedničku terensku seriju;
  - `U01–U10` za uputstvo za unos groba;
  - `P01–P05` za uputstvo o fotografisanju;
  - `E01–E06` za uredničko uputstvo;
  - `S01–S07` za stručno uputstvo;
  - `C01` kao neobavezni uvodni kadar Centra.
- Za svaki materijal navedeni su sadržaj kadra, prioritet i namjena, uz pravila
  o autorskim pravima, privatnosti, anonimizaciji, sigurnom radu na spomeniku,
  tehničkom formatu i čuvanju originala.
- Definisan je preporučeni prvi paket kako bi se najvažniji materijal mogao
  pripremiti prije ostatka.
- Novi plan je povezan iz `AGENTS.md` i `docs/TODO.md`, a promjena je zabilježena
  u `docs/CHANGELOG.md`.
- U Centru je naslov `Stručna i urednička uputstva` zamijenjen naslovom
  `Uputstva prema ulozi`, a oznake kartica sada glase `Za urednike` i
  `Za stručnjake`.
- Uvod u uputstvo za unos groba sada jasno kaže da su dovoljni osnovni podaci
  o groblju i grobu koje korisnik može pouzdano dokumentovati.

## Razlozi za odluke

- Jedna označena serija istog spomenika smanjuje broj odlazaka na teren i
  omogućava dosljedan prikaz odnosa cjeline, profila, natpisa i detalja.
- Prioriteti sprečavaju da nedostatak manje važnih slika odgodi prvu korisnu
  dopunu vodiča.
- Odvojene oznake terenskih fotografija i snimaka interfejsa olakšavaju
  imenovanje, praćenje i kasnije pisanje alternativnog teksta.
- Uključena su sigurnosna i privatnosna pravila da priprema uputstva ne dovede
  do oštećenja spomenika ili objave nepotrebnih ličnih podataka.
- Tekstualne dorade jasnije razlikuju pristup prema dodijeljenoj ulozi i
  smanjuju osjećaj da korisnik mora imati potpune podatke prije unosa.

## Provjere

- `python manage.py test --keepdb --noinput`: **43 testa prošla**.
- Django system check: **bez problema**.
- `git diff --check`: bez grešaka.
- U prijavljenoj lokalnoj sesiji preglednika potvrđeni su novi naslov
  `Uputstva prema ulozi`, oznaka `Za urednike` i novi uvod u uputstvu za unos.

## Povezani izvještaji

- [00115 — registration notification and guide review](00115_registration_notification_and_guide_review.md)
- [00116 — protected guide center and Google SMTP](00116_protected_guide_center_google_smtp.md)
- [00125 — review all guides for editor and mobile](00125_review_all_guides_for_editor_mobile.md)
