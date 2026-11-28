import logging

from django.conf import settings
from django.core.mail import mail_admins
from django.urls import reverse


logger = logging.getLogger(__name__)


def notify_admins_about_new_registration(*, user, request):
    """Notify configured site administrators without blocking registration."""
    if not settings.ADMINS:
        return

    admin_url = request.build_absolute_uri(
        reverse("admin:auth_user_change", args=[user.pk])
    )
    message = (
        "Na stranici Wiki Greblje registrovan je novi korisnik.\n\n"
        f"Korisničko ime: {user.get_username()}\n"
        f"Administracija korisnika: {admin_url}\n"
    )

    try:
        mail_admins(
            subject="Novi korisnik na stranici Wiki Greblje",
            message=message,
            fail_silently=False,
        )
    except Exception:
        logger.exception(
            "Slanje obavijesti o registraciji korisnika %s nije uspjelo.",
            user.pk,
        )
