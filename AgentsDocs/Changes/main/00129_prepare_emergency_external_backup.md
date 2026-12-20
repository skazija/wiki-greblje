# Priprema sigurnosne kopije na eksterni Maxtor disk

- Vrijeme izvršenja: 2026-12-18 18:41:05 +01:00 (Europe/Sarajevo)
- Grana: `main`

## Originalni prompt

> eto pripremio sam maxtor sa skoro 300GB.

## Zadatak

Provjeriti raspoloživi Maxtor disk i pripremiti sigurnu prvu fazu kopiranja
Wiki Greblje, Joomla i ranijih lokalnih kopija nakon problema s podizanjem
Windowsa.

## Izvršene promjene

- Potvrđeno je da `G:` ima 296,34 GiB slobodnog prostora i očekivani
  `Maxtor_M3.ico` identifikacijski marker.
- Evidentirane su glavne putanje i veličine: tekući Wiki repozitorij,
  `D:\www`, ranija Wiki kopija i dvije Ubuntu slike.
- Kreirana je lokalna, Git-ignorirana skripta
  `backups/Backup-Desktop-Files-To-G.ps1`.
- Skripta kopira bez `/MIR` i bez brisanja odredišnih datoteka, vodi zasebne
  robocopy logove, kreira JSON manifest i prekida rad na robocopy kodu 8 ili
  većem.
- Poznate osjetljive datoteke (`.env` i dvije Joomla root konfiguracije)
  izostavljene su iz obične kopije. Baze još nisu obuhvaćene.

## Razlozi odluka

- Eksterni disk nije potvrđeno šifriran, pa se tajne i dumpovi baza ne smiju
  ostaviti u običnom stablu datoteka.
- Kopiranje je odvojeno od kasnije faze šifriranog paketa kako bi se prvo
  sačuvale velike, neosjetljive datoteke i Ubuntu slike.
- Marker i minimalni slobodni prostor smanjuju rizik da skripta piše na
  pogrešan disk ako Windows promijeni slovo uređaja.

## Povezani izvještaji

Nema povezanih ranijih izvještaja u repozitoriju za ovu operaciju.
