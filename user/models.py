from django.db import models
from django.contrib.auth.models import AbstractUser


class PortfolioUser(AbstractUser):
    image = models.ImageField(upload_to='users/', null=True, blank=True)
    phone = models.CharField(max_length=13, null=True, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    bio = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.username
