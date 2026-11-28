# Pregled stanja, prioriteta i obima mobilne aplikacije

- Datum i vrijeme izvršenja: 2026-11-27 16:31:36 +01:00 (Europe/Sarajevo)
- Git grana: `main`

## Originalni prompt

> pozdrav prijatelju. Obaveze su me udaljile od tebe :(   Možeš li pregledati trenutno stanje ovog našeg projekta i predložiti šta je najpreće da natavimo raditi. I još da te pitam, koliko bi nam trebalo da napravimo mobilnu aplikaciju koja bi imala ovakvu ili bolju funkcionalnost od ovog našeg projekta?

## Zadatak

Pregledati trenutno Git, dokumentacijsko, testno i arhitektonsko stanje projekta; predložiti redoslijed narednih poslova; procijeniti obim i trajanje izrade mobilne aplikacije koja koristi postojeći sistem.

## Utvrđeno stanje

- Grana `main` prati `origin/main`, a objavljeni HEAD je `873fbaf` (`Document laptop development environment setup`).
- U radnom direktoriju postoji još neobjavljen paket za obavijest administratoru o registraciji i zaštićeni Centar za uputstva, zajedno s izvještajima `00115` i `00116` i dva izvorna Word dokumenta.
- `git diff --check` prolazi.
- `manage.py check` prolazi bez prijavljenih problema.
- Django pronalazi 43 testa. Prvi poziv bez `--keepdb` zaustavljen je jer razvojna PostgreSQL uloga nema dozvolu za kreiranje nove testne baze. Naknadna provjera postojeće testne baze naredbom `manage.py test --keepdb --noinput` uspješno je izvršila svih 43 testa za 21,203 sekunde.
- Produkcijski `DEBUG=True`, pouzdan povrat backupa, kompletan produkcijski tok moderacije, zaštita direktnih URL-ova fotografija na čekanju i provjera stvarnog SMTP slanja još su otvorene stavke.
- Django REST Framework i CORS biblioteka postoje u zavisnostima, ali projekat nema stabilan, verzionisan API za mobilni klijent. Postoje samo ciljane JSON pomoćne rute.
- Postojeći Django/PostgreSQL/PostGIS sistem može ostati zajednički backend za web i mobilnu aplikaciju.

## Preporučeni redoslijed

1. Zatvoriti postojeći neobjavljeni paket: vizuelno provjeriti Centar za uputstva i potvrditi stvarno Gmail SMTP slanje. Postojeća testna baza i svih 43 testa potvrđeni su naknadnom provjerom.
2. Commitovati i poslati provjeren paket, zatim ga kontrolisano prenijeti u produkciju uz backup i smoke test.
3. Odmah nakon toga zatvoriti produkcijske sigurnosne i operativne dugove: `DEBUG=False`, provjeren restore backupa, cijeli tok moderacije i politika privatnosti fotografija na čekanju.
4. Dopuniti Centar za uputstva originalnim fotografijama i snimcima ekrana.
5. Prije mobilnog interfejsa definisati verzionisani API, autentikaciju, dozvole, upload fotografija i ugovor za sinhronizaciju.

## Procjena mobilne aplikacije

Preporuka je zadržati postojeći backend i napraviti jedan cross-platform klijent za Android i iOS. Okvirna procjena za jednog iskusnog programera uz AI pomoć je:

- mobilno prilagođena PWA i osnovna instalacija: 2–4 sedmice;
- online MVP s prijavom, pregledom/pretragom, kartom, unosom i fotografijama: 10–16 sedmica;
- pouzdana aplikacija jednake ili bolje funkcionalnosti, s offline terenskim radom, redom za sinhronizaciju, OCR-om, moderacijom, testiranjem uređaja i objavom u prodavnicama: približno 4–7 mjeseci;
- dodatne napredne funkcije poput push obavijesti, porodičnih stabala i složenije offline konfliktne sinhronizacije proširuju procjenu prema 6–9 mjeseci.

Procjena pretpostavlja da se postojeća baza, poslovna pravila i moderacijski model ponovo koriste, a ne prepisuju.

## Promjene napravljene za ovaj prompt

- Izvršen je read-only pregled Git stanja, dokumentacije, URL strukture, zavisnosti i testne konfiguracije.
- Pokrenut je `manage.py check`; nije mijenjao bazu niti podatke.
- Prvi pokušaj testova zaustavljen je na nedostatku PostgreSQL dozvole za kreiranje nove testne baze. Ponovljena provjera s `--keepdb --noinput` iskoristila je postojeću testnu bazu i završila sa 43/43 prolazna testa. Testna baza je sačuvana.
- Kreiran je samo ovaj izvještaj. Aplikacijski kod, konfiguracija, baza i produkcija nisu mijenjani; nije napravljen commit ni push.

## Razlozi za odluke

- Neobjavljene i nedovoljno završno provjerene promjene predstavljaju veći neposredni rizik od nedostatka nove funkcionalnosti.
- Mobilni klijent bez stabilnog API ugovora bi duplicirao poslovnu logiku i otežao sigurnost, testiranje i sinhronizaciju.
- Postojeći PostGIS, moderacija, korisničke uloge, fotografije i OCR predstavljaju vrijedno backend jezgro koje treba sačuvati.

## Povezani izvještaji

- [00115 — obavijest o registraciji i pregled uputstva](00115_registration_notification_and_guide_review.md)
- [00116 — zaštićeni Centar za uputstva i Google SMTP](00116_protected_guide_center_google_smtp.md)
