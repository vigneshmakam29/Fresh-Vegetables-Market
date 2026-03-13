from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('farmer', 'Farmer'),
        ('buyer', 'Buyer'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='buyer')
    location = models.CharField(max_length=255, blank=True, null=True)

    def is_farmer(self):
        return self.role == 'farmer'
    
    def is_buyer(self):
        return self.role == 'buyer'
