from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    phone = models.CharField(max_length=15)
    is_deleted = models.BooleanField(default=False)
    is_private = models.BooleanField(default=False)
    created_at = models.DateField(auto_now_add=True)

