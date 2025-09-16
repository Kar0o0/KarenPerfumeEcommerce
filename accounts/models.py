from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    username = None
    phone_number = models.CharField(max_length=11, unique=True, verbose_name="شماره تماس")
    full_name = models.CharField(max_length=120, verbose_name="نام کامل")
    email = models.EmailField(blank=True, null=True, verbose_name="ایمیل")
    postal_code = models.CharField(max_length=10, blank=True, null=True, verbose_name="کد پستی")

    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = ['full_name', ]

    def __str__(self):
        return self.full_name


class RegistrationCondotions(models.Model):
    header = models.CharField(max_length=120, verbose_name="عنوان")
    body = models.TextField(verbose_name="متن")