from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    User model
    """

    username = None
    email = models.EmailField(max_length=40, unique=True, verbose_name="Email")
    telegram_id = models.CharField(
        max_length=200, verbose_name="Telegram ID", null=True
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
