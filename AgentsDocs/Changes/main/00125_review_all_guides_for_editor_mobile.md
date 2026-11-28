# Mobilni pregled svih uputstava dostupnih uredniku

- Datum i vrijeme izvršenja: 2026-11-28 16:30:45 +01:00 (Europe/Sarajevo)
- Git grana: `main`

## Originalni prompt

> ok, šta sad?

## Zadatak

Nakon uspostavljenog pristupa built-in pregledniku završiti vizuelni i funkcionalni pregled svih uputstava dostupnih korisniku `skazija` na mobilnoj/uskoj širini i odrediti najmanji naredni paket dorada.

## Rezultat pregleda

### Fotografisanje spomenika i natpisa

- Naslov, uvod, sigurnosne smjernice, obavezni kadrovi, koso osvjetljenje i obrada datoteka prikazuju se bez horizontalnog preljeva.
- Numerisana i nenumerisana lista ostaju čitljive na uskoj širini.
- Primjeri naziva datoteka vizuelno su odvojeni od ostatka teksta.
- Sadržaj je jasan i dovoljno oprezan prema spomeniku; planirane originalne fotografije ostaju glavno buduće poboljšanje.

### Unos groba

- Sadržaj uputstva se na mobilnoj širini pravilno premješta iz bočne kolone iznad teksta.
- Sve cjeline su prisutne i čitljive: priprema, izbor groblja, fotografije, lokacija, osoba, natpis/stanje i slanje.
- Završne akcije `Otvori obrazac za unos` i `Moji grobovi` staju u isti red bez preljeva.
- Uvodna rečenica `Za unos su dovoljni groblje i osnovni podaci...` ostaje jedina jasna jezička dorada.

### Urednička provjera

- Uputstvo je dostupno korisniku iz grupe `Urednici` i prikazuje se pravilno na mobilnoj širini.
- Redoslijed provjere i granice uredničke procjene su jasni i bez preljeva.
- Stručna klasifikacija je pravilno upućena grupi `Stručnjaci`.
- Za sada nije potreban dodatni CTA prema administraciji; postojeća navigacija već sadrži administratorsku vezu.

## Preporučeni najmanji patch

1. Naslov odjeljka `Stručna i urednička uputstva` promijeniti u neutralno `Uputstva prema ulozi`.
2. Oznaku `Uloga Urednici` promijeniti u `Za urednike`, a odgovarajuću stručnu oznaku u `Za stručnjake`.
3. Uvod u uputstvo za unos precizirati u `Za unos su dovoljni osnovni podaci o groblju i grobu koje možete pouzdano dokumentovati.`
4. Nakon izmjena ponoviti 43 testa i vizuelni smoke test.

## Promjene

- Izvršen je samo pregled kroz prijavljenu built-in browser sesiju.
- Built-in browser je vraćen na Centar za uputstva.
- Kreiran je ovaj izvještaj.
- Kod, CSS, predlošci, baza, uloge i produkcija nisu mijenjani.

## Razlozi za odluke

- Postojeći responzivni dizajn radi i ne opravdava veću CSS izmjenu.
- Tekstualne dorade uklanjaju nedosljednosti bez promjene prava pristupa ili strukture vodiča.
- Fotografije treba dodati tek kada budu odabrani originalni i provjereni materijali.

## Povezani izvještaji

- [00124 — provjera built-in preglednika i mobilnog Centra](00124_verify_builtin_browser_and_mobile_guides.md)
- [00123 — vizuelni pregled Centra za uputstva za urednika](00123_visual_review_editor_guide_center.md)
- [00122 — vizuelni pregled Centra za uputstva na desktopu](00122_visual_review_guide_center_desktop.md)
