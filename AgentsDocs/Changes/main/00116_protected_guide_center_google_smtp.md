# Protected guide center and Google SMTP setup

- **Prompt execution date and time:** 2026-11-15 14:29:43 +01:00 (Europe/Sarajevo)
- **Original prompt:**

  > Prihvatam model. Možeš nastaviti sa Centrom za uputstva. Administratorski email neka za sada bude [REDACTED — stored only in the local ignored `.env`] i google SMTP

  The address is intentionally redacted from this Git-tracked report to avoid publishing personal contact information. The original user instruction is preserved in the private conversation and applied only to the local ignored environment file.

## Task

Implement the approved authenticated and role-aware guidance center, prepare local Google SMTP settings without storing a password, and verify access rules and regressions.

## Changes made

- Added an authenticated guidance center and a navigation link visible only to signed-in users.
- Added general guides for grave entry and field photography.
- Added a guide restricted to `Urednici` and an advanced classification guide restricted to `Stručnjaci`.
- Enforced group checks in Django views so direct URLs return `403` when the role is missing.
- Preserved the accepted rule that staff and superuser status do not imply editor or expert knowledge.
- Added a responsive guide-specific stylesheet and seven role/access regression tests.
- Added local ignored Google SMTP settings for host, port, TLS, sender, administrator address, and a ten-second timeout. The password remains empty.
- Documented the access decision, Google SMTP requirements, changelog entry, and follow-up tasks.

## Verification

- Initial targeted test found that migration data already provided `Urednici`; test setup was corrected to use `get_or_create`.
- Targeted registration and guide tests: 11 passed.
- Full suite: 43 passed with no Django system-check issues.

## Reasons for implementation decisions

- Access is enforced server-side because hiding links does not protect a direct URL.
- Separate general, editor, and expert guidance matches the existing role model and avoids presenting advanced interpretation as ordinary data entry.
- HTML guidance is responsive, searchable, and easier to update than a public Word download.
- Google SMTP uses STARTTLS on port 587; a separate App Password is required so the normal Google account password is never stored in the application environment.
- Personal email and password values must not enter Git-tracked documentation.

## Related reports

- [Registration notification and guide review](00115_registration_notification_and_guide_review.md)
- Follow-up deployment and production mail verification report: not yet created.
