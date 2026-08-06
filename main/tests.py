from django.test import TestCase
from django.urls import reverse

class WelcomeViewTests(TestCase):
    def test_welcome_page_status_code(self):
        """
        The welcome page should return a 200 OK status code.
        """
        response = self.client.get(reverse('main:welcome'))
        self.assertEqual(response.status_code, 200)

    def test_welcome_page_template(self):
        """
        The welcome page should use the correct template.
        """
        response = self.client.get(reverse('main:welcome'))
        self.assertTemplateUsed(response, 'main/welcome.html')

    def test_welcome_page_contains_bootstrap(self):
        """
        The welcome page should contain Bootstrap 5.3 stylesheet link.
        """
        response = self.client.get(reverse('main:welcome'))
        self.assertContains(response, 'bootstrap@5.3.3')
        self.assertContains(response, 'Bem-vindo')
