from django.db import models
from accounts.models import User

class Prediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    audio_file = models.FileField(upload_to='audio_uploads/')
    prediction_result = models.CharField(max_length=50) # 'COPD' or 'Healthy'
    confidence_score = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.prediction_result} - {self.created_at}"
