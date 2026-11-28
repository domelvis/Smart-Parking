from django.contrib.auth.models import AbstractUser
from django.db import models


class Company(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=150, unique=True)
    document = models.CharField(max_length=30, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self) -> str:
        return self.name


class Role(models.TextChoices):
    ADMIN = 'Admin', 'Administrador'
    OPERADOR = 'Operador', 'Operador'
    SEGURANCA = 'Seguranca', 'Seguranca'
    CLIENTE = 'Cliente', 'Cliente'


class User(AbstractUser):
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='users',
        null=True,
        blank=True,
    )
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CLIENTE,
    )
    phone = models.CharField(max_length=30, blank=True)

    def __str__(self) -> str:
        return self.email or self.username
