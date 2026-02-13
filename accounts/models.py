from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model with optional phone field."""

    phone = models.CharField(max_length=20, blank=True, default="")

    class Meta:
        db_table = "users"

    def __str__(self):
        return self.username
