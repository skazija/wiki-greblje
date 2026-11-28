# Registration notification and guide review

- **Prompt execution date and time:** 2026-11-15 13:57:28 +01:00 (Europe/Sarajevo)
- **Original prompt:**

  > Pozdrav prijatelju. Nismo se odavno "čuli". Primjetio sam da u slučaju da se neko registruje na stranicu administrator ne dobija nikakvu obavijest. Da li bi mogli to promijeniti? Osim toga radili smo na dokumentu :Kataloški obrazac za unos u bazu podataka. Trebalo bi ga doraditi i pripremiti kao uputu za nove korisnike. Dokument sam prebacio u folder docs. Nisam ga završio jer još nisam pripremio odgovarajuće fotografije. Možeš li i taj dokumet pregledati i vidjeti šta se može uraditi. E sad bi trebalo donijeti i odluku na koji način da omogućimo pristup registrovanim korisnicima tom uputstvu i eventualnim dodatnim domenentima.

## Task

Implement a safe administrator notification for successful user registrations, review the supplied Word guidance drafts, and recommend an access model for registered-user documentation.

## Changes made

- Added `accounts.notifications.notify_admins_about_new_registration()` and called it after a valid user is saved.
- Added environment-driven administrator and SMTP settings without storing real addresses or credentials in the repository.
- Ensured that a mail failure is logged but never blocks registration or automatic login.
- Added four registration-notification tests covering success, invalid registration, missing administrator configuration, and SMTP failure.
- Updated the deployment guide, changelog, TODO, and `AGENTS.md` document index.
- Read both supplied DOCX files structurally and reviewed their complete text. The original documents were not edited.
- Confirmed that the catalog draft has no images, tables, title or heading styles; it combines an example record with advanced typological interpretation that does not match the public entry form step for step.
- Confirmed that the photography draft has no images or heading styles and still contains conversational wording that is not suitable for a published user guide.
- Attempted the required packaged document render. The bundled runtime contains Poppler but no LibreOffice executable, and Windows Computer Use was not approved for Word. No original document or user Word window was changed.

## Verification

- `python manage.py test accounts --keepdb --noinput`: 4 tests passed.
- `python manage.py test --keepdb --noinput`: 36 tests passed; Django system check reported no issues.
- `git diff --check`: passed before the documentation updates and must be repeated before handoff.

## Reasons for implementation decisions

- Django `ADMINS` and SMTP environment settings provide a standard notification path without hard-coding a personal address or mail password.
- Registration remains the primary user action, so an external mail outage must not prevent account creation.
- General instructions and expert classification guidance serve different roles and should not be combined into one beginner document.
- Protected, role-aware application views are safer than placing downloadable documents under public `static` or `media` URLs.
- The source DOCX files were preserved because the user identified missing photographs and asked first for review and a decision on access.

## Related reports

- [Laptop Git identity and publication](00114_local_git_identity_and_publish.md)
- Follow-up implementation report for the protected guidance center: not yet created.
