from django.test import TestCase, Client
from django.urls import reverse
from .models import User

class AccountTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='password')

    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "COPD Prediction System")

    def test_login_page(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_dashboard_redirect(self):
        # Dashboard requires login
        response = self.client.get(reverse('dashboard'))
        self.assertNotEqual(response.status_code, 200) # Should redirect
