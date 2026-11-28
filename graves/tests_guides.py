from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse


class GuideCenterAccessTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="korisnik_uputstava",
            password="sigurna-test-lozinka-2026",
        )
        self.editor_group, _ = Group.objects.get_or_create(name="Urednici")
        self.expert_group, _ = Group.objects.get_or_create(name="Stručnjaci")

    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(reverse("graves:guide_center"))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('graves:guide_center')}",
        )

    def test_authenticated_user_sees_general_guides_only(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("graves:guide_center"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Unos groba u bazu")
        self.assertContains(response, "Fotografisanje spomenika i natpisa")
        self.assertNotContains(response, "Urednička provjera zapisa")
        self.assertNotContains(response, "Stručna klasifikacija spomenika")

    def test_general_guides_require_login(self):
        for route_name in (
            "graves:grave_entry_guide",
            "graves:photography_guide",
        ):
            with self.subTest(route_name=route_name):
                response = self.client.get(reverse(route_name))
                self.assertEqual(response.status_code, 302)

    def test_editor_can_access_editor_guide_only(self):
        self.user.groups.add(self.editor_group)
        self.client.force_login(self.user)

        center = self.client.get(reverse("graves:guide_center"))
        editor = self.client.get(reverse("graves:editor_guide"))
        expert = self.client.get(reverse("graves:expert_classification_guide"))

        self.assertContains(center, "Urednička provjera zapisa")
        self.assertNotContains(center, "Stručna klasifikacija spomenika")
        self.assertEqual(editor.status_code, 200)
        self.assertEqual(expert.status_code, 403)

    def test_expert_can_access_expert_guide_only(self):
        self.user.groups.add(self.expert_group)
        self.client.force_login(self.user)

        center = self.client.get(reverse("graves:guide_center"))
        editor = self.client.get(reverse("graves:editor_guide"))
        expert = self.client.get(reverse("graves:expert_classification_guide"))

        self.assertNotContains(center, "Urednička provjera zapisa")
        self.assertContains(center, "Stručna klasifikacija spomenika")
        self.assertEqual(editor.status_code, 403)
        self.assertEqual(expert.status_code, 200)

    def test_user_in_both_groups_sees_both_role_guides(self):
        self.user.groups.add(self.editor_group, self.expert_group)
        self.client.force_login(self.user)

        response = self.client.get(reverse("graves:guide_center"))

        self.assertContains(response, "Urednička provjera zapisa")
        self.assertContains(response, "Stručna klasifikacija spomenika")

    def test_superuser_without_groups_does_not_get_role_guides(self):
        self.user.is_staff = True
        self.user.is_superuser = True
        self.user.save(update_fields=["is_staff", "is_superuser"])
        self.client.force_login(self.user)

        center = self.client.get(reverse("graves:guide_center"))
        editor = self.client.get(reverse("graves:editor_guide"))
        expert = self.client.get(reverse("graves:expert_classification_guide"))

        self.assertNotContains(center, "Urednička provjera zapisa")
        self.assertNotContains(center, "Stručna klasifikacija spomenika")
        self.assertEqual(editor.status_code, 403)
        self.assertEqual(expert.status_code, 403)
