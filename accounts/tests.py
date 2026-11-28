from unittest.mock import patch

from django.contrib.auth.models import User
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse


@override_settings(
    ADMINS=[("Wiki Greblje administrator", "admin@example.com")],
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    EMAIL_SUBJECT_PREFIX="[Wiki Greblje] ",
    SERVER_EMAIL="noreply@example.com",
)
class RegistrationNotificationTests(TestCase):
    def registration_data(self, **overrides):
        data = {
            "username": "novi_korisnik",
            "password1": "sigurna-test-lozinka-2026",
            "password2": "sigurna-test-lozinka-2026",
        }
        data.update(overrides)
        return data

    def test_successful_registration_notifies_admin(self):
        response = self.client.post(
            reverse("register"),
            self.registration_data(),
        )

        user = User.objects.get(username="novi_korisnik")
        self.assertRedirects(response, "/")
        self.assertEqual(
            self.client.session.get("_auth_user_id"),
            str(user.pk),
        )
        self.assertEqual(len(mail.outbox), 1)
        notification = mail.outbox[0]
        self.assertEqual(notification.to, ["admin@example.com"])
        self.assertIn("Novi korisnik", notification.subject)
        self.assertIn("Korisničko ime: novi_korisnik", notification.body)
        self.assertIn(
            f"/admin/auth/user/{user.pk}/change/",
            notification.body,
        )
        self.assertNotIn("sigurna-test-lozinka-2026", notification.body)

    def test_invalid_registration_does_not_notify_admin(self):
        response = self.client.post(
            reverse("register"),
            self.registration_data(password2="druga-lozinka"),
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="novi_korisnik").exists())
        self.assertEqual(len(mail.outbox), 0)

    @override_settings(ADMINS=[])
    def test_registration_without_configured_admin_email_succeeds(self):
        response = self.client.post(
            reverse("register"),
            self.registration_data(),
        )

        self.assertRedirects(response, "/")
        self.assertTrue(User.objects.filter(username="novi_korisnik").exists())
        self.assertEqual(len(mail.outbox), 0)

    @patch(
        "accounts.notifications.mail_admins",
        side_effect=OSError("SMTP nije dostupan"),
    )
    def test_email_failure_does_not_block_registration(self, mocked_mail_admins):
        with self.assertLogs("accounts.notifications", level="ERROR"):
            response = self.client.post(
                reverse("register"),
                self.registration_data(),
            )

        self.assertRedirects(response, "/")
        self.assertTrue(User.objects.filter(username="novi_korisnik").exists())
        mocked_mail_admins.assert_called_once()
