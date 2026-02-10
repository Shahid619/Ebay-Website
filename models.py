from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class registrants(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    country = models.CharField(max_length=50 , blank=True)
    phone = models.CharField(max_length=15 ,blank=True)

    def __str__(self):
        return f' {self.user}'