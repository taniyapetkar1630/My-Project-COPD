from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    area = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)

class Feedback(models.Model):
    user = models.CharField(max_length=100)
    message = models.TextField()
