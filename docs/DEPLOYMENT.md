# Deployment — Wiki Greblje (DELL)

**Ažurirano: 23.10.2026.** Ovo je kontrolna lista, ne komanda za automatsko izvršavanje.

## Okruženje
- Lokalni razvoj: `C:/wiki-groblje` (Windows/Git Bash).
- Produkcija: `/opt/wiki-greblje` (DELL/Linux), Python virtualno okruženje `venv`.
- Django + PostgreSQL 16/PostGIS, Gunicorn servis `wiki-greblje.service`; domena `wikigreblje.ba`.
- Produkcijski `config/settings.py` ima lokalne HTTPS/host/CSRF postavke. `.env` sadrži tajne i DB parametre: **ne objavljivati**.

## Siguran postupak
1. Lokalno: `python manage.py check`, testovi, `git diff --check`, pregled promjena i commit.
2. Push na GitHub `main` (ili radna grana → pregled/merge u `main`); provjeriti hash commita.
3. DELL: `git status --short`, `git log -1 --oneline`, provjeriti servis i aktivnu bazu.
4. Prije migracija napraviti **svjež backup aktivnog PostgreSQL/PostGIS-a** i provjeriti uspjeh `pg_dump` i sadržaj arhive. Kopirati produkcijski `settings.py` izvan repozitorija. Ne oslanjati se na stari `db.sqlite3`.
5. Sačuvati lokalne izmjene `config/settings.py` (npr. ciljanim `git stash push -- config/settings.py`), `git pull --ff-only origin main`, zatim pažljivo vratiti stash. U slučaju konflikta stati.
6. `./venv/bin/python manage.py check`, `showmigrations`, `migrate --plan` i pregled očekivanih operacija.
7. `./venv/bin/python manage.py migrate` tek nakon potvrđenog backupa i plana.
8. `./venv/bin/python manage.py collectstatic --noinput`.
9. `sudo systemctl restart wiki-greblje.service`; `sudo systemctl status wiki-greblje.service --no-pager -l`; po potrebi pregledati logove.
10. Provjeriti HTTP odgovore, javne stranice, prijavu, prava urednika i tok predlaganja/odobravanja. Zabilježiti rezultat.

## Obavijest administratoru o registraciji

Nakon uspješne registracije aplikacija šalje e-poruku adresi postavljenoj kroz `ADMIN_NOTIFICATION_EMAIL`. Poruka sadrži korisničko ime i direktan link na korisnika u Django administraciji. Ne sadrži lozinku. Nedostupan mail server ne smije prekinuti registraciju korisnika; greška se zapisuje u aplikacijski log.

Produkcijski `.env` treba sadržavati postavke koje odgovaraju odabranom SMTP servisu:

```text
ADMIN_NOTIFICATION_EMAIL=adresa-administratora
DEFAULT_FROM_EMAIL=adresa-posiljaoca
SERVER_EMAIL=adresa-posiljaoca
EMAIL_HOST=smtp-server
EMAIL_PORT=587
EMAIL_HOST_USER=smtp-korisnik
EMAIL_HOST_PASSWORD=smtp-lozinka
EMAIL_USE_TLS=True
EMAIL_USE_SSL=False
EMAIL_TIMEOUT=10
```

Po potrebi se može postaviti i `EMAIL_BACKEND`; zadana vrijednost koristi Django SMTP backend. SMTP lozinka i stvarne adrese ne smiju se unositi u Git, izvještaje ili razgovor. Nakon deploymenta treba napraviti kontrolisanu probnu registraciju i potvrditi prijem poruke, sadržaj linka i uredan zapis u logu ako slanje ne uspije.

Za odabrani Google SMTP koriste se `smtp.gmail.com`, port `587`, `EMAIL_USE_TLS=True` i `EMAIL_USE_SSL=False`. `EMAIL_HOST_USER`, `DEFAULT_FROM_EMAIL`, `SERVER_EMAIL` i administratorska adresa postavljaju se na odabrani Gmail račun. `EMAIL_HOST_PASSWORD` mora biti zaseban Google App Password, ne obična lozinka računa. Google račun mora imati uključenu potvrdu u dva koraka da bi se App Password mogao kreirati. Preporučeni `EMAIL_TIMEOUT=10` ograničava čekanje registracijskog zahtjeva ako SMTP nije dostupan.

## Deployment 20. decembra 2026.

- DELL je fast-forward postupkom prešao sa `181956c` na `afa8a6c`; lokalni produkcijski `config/settings.py` sačuvan je ciljanim stashom i vraćen bez konflikta.
- Prije promjene napravljen je novi PostgreSQL custom-format backup, kopije produkcijskog `.env` i `settings.py`, a arhiva baze potvrđena je pomoću `pg_restore --list` i SHA-256 sažetka.
- Django `check` je prošao, a `migrate --plan` nije pokazao migracijske operacije, pa migracije nisu pokretane.
- Produkcijski `.env` dopunjen je samo potrebnim Gmail SMTP postavkama; stvarne adrese i App Password nisu uneseni u Git ili izvještaje.
- Kontrolna poruka poslana direktno iz Dell Django okruženja stvarno je primljena prije restarta servisa.
- `collectstatic` je kopirao jednu novu statičku datoteku, servis `wiki-greblje.service` je restartovan i ostao aktivan, lokalni HTTP je vratio očekivano HTTPS preusmjerenje, a javni HTTPS status `200`.
- Nakon aktivacije kontrolisana registracija novog korisnika uspješno je proizvela i dostavila administratorsku obavijest. Time je potvrđen cijeli produkcijski tok registracije i e-pošte.
- Stari stash-evi, poznati lokalni `settings.py` diff i nepoznati SQLite backup nisu brisani.

## Važna iskustva iz oktobra 2026.
- `pg_dump` za cijelu bazu pod korisnikom `wiki_user` prijavio je `permission denied for schema tiger`; nastao je **nepotpun dump** koji se ne smije tretirati kao backup.
- Ponovljeni `pg_dump -Fc -n public` uspješno je kreirao arhivu i `pg_restore -l` prikazao aplikacijske tabele. **Ograničenje:** to je backup sheme `public`, ne kompletne baze niti provjeren test povrata. Prije ozbiljnih promjena poželjno je osigurati i provjeriti cjelovit postupak oporavka.
- Za commit `2f94d59` migracije `0026` i `0027` primijenjene su; uredničke dozvole i `collectstatic` potvrđeni. Korisnički produkcijski test još nije dokumentovan kao završen.
- Commit `09dc911` prenesen je na DELL 23.10.2026. nakon punog PostgreSQL custom-format backupa i kopije produkcijskih postavki. Nije bilo novih migracijskih operacija; `collectstatic`, restart, HTTPS početna stranica i javna pretraga su potvrđeni.
- Poslovni DNS je tokom tog deploymenta vraćao `0.0.0.0` za `github.com`. Korišten je samo jednokratni `http.curloptResolve` nakon DNS-over-HTTPS i TLS provjere; SSL provjera nije isključena i sistemski DNS nije trajno mijenjan.
- Produkcijski `DEBUG=True` evidentiran je kao zasebna sigurnosna stavka za naknadnu promjenu.
- Stari stash-evi i nepoznate lokalne datoteke ne brišu se bez pregleda.

## Tipični problemi
- Pogrešna Python/venv putanja ili `.env`.
- `collectstatic` preskočen, browser cache.
- Promjene ostale na drugoj Git grani.
- Neprimijenjene migracije, neosvježen Gunicorn.
- Greške dozvola pri backupu, ili backup pogrešne baze.
