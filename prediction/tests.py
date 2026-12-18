import sys
if __name__ == "__main__":
    print("ERROR: This file cannot be run directly. Please run 'python manage.py test prediction' instead.")
    sys.exit(1)

from django.test import TestCase, Client
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from accounts.models import User
from .models import Prediction
import os

class PredictionTests(TestCase):
    def setUp(self):
        # Create a user
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client = Client()
        self.client.login(username='testuser', password='password')

    def test_prediction_model(self):
        """Test that the Prediction model saves correctly"""
        pred = Prediction.objects.create(
            user=self.user,
            prediction_result="Healthy",
            confidence_score=0.95
        )
        self.assertEqual(pred.user.username, 'testuser')
        self.assertEqual(pred.prediction_result, 'Healthy')

    def test_prediction_view_get(self):
        """Test that the prediction page loads"""
        response = self.client.get(reverse('predict'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Upload Respiratory Sound")

    def test_prediction_logic_mock(self):
        """Test the mock prediction logic (ml_model.py)"""
        from .ml_model import predict_audio, DBNModel
        
        # Test DBN Mock
        dbn = DBNModel()
        result = dbn.predict(None)
        self.assertIn(result, ["COPD", "Healthy"])
