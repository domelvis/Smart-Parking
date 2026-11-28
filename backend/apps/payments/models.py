from django.db import models
from django.utils import timezone
import secrets

from apps.accounts.models import Company, User
from apps.parking.models import ParkingLot, ParkingSpace
from apps.vehicles.models import Vehicle


class Plan(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='plans')
    name = models.CharField(max_length=100)
    monthly_price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.name


class Subscription(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='subscriptions')
    plan = models.ForeignKey(Plan, on_delete=models.PROTECT, related_name='subscriptions')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='subscriptions')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.SET_NULL, null=True, blank=True)
    starts_at = models.DateField()
    ends_at = models.DateField()
    active = models.BooleanField(default=True)


class Reservation(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='reservations')
    lot = models.ForeignKey(ParkingLot, on_delete=models.CASCADE, related_name='reservations')
    space = models.ForeignKey(ParkingSpace, on_delete=models.CASCADE, related_name='reservations')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations')
    qr_token = models.CharField(max_length=64, unique=True)
    reserved_at = models.DateTimeField(default=timezone.now)
    expires_at = models.DateTimeField()
    status = models.CharField(
        max_length=20,
        choices=(
            ('Pendente', 'Pendente'),
            ('Ativa', 'Ativa'),
            ('Expirada', 'Expirada'),
            ('Cancelada', 'Cancelada'),
        ),
        default='Pendente',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.qr_token:
            self.qr_token = secrets.token_urlsafe(32)
        super().save(*args, **kwargs)


class Payment(models.Model):
    class Method(models.TextChoices):
        PIX = 'PIX', 'PIX'
        CARD = 'Cartao', 'Cartao'
        MERCADO_PAGO = 'MercadoPago', 'Mercado Pago'
        STRIPE = 'Stripe', 'Stripe'

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='payments')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='payments')
    reservation = models.ForeignKey(Reservation, on_delete=models.SET_NULL, null=True, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=20, choices=Method.choices)
    provider_id = models.CharField(max_length=150, blank=True)
    status = models.CharField(
        max_length=20,
        choices=(
            ('Pendente', 'Pendente'),
            ('Pago', 'Pago'),
            ('Falhou', 'Falhou'),
            ('Estornado', 'Estornado'),
        ),
        default='Pendente',
    )
    paid_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class CashFlow(models.Model):
    class EntryType(models.TextChoices):
        INCOME = 'Receita', 'Receita'
        EXPENSE = 'Despesa', 'Despesa'

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='cash_flows')
    entry_type = models.CharField(max_length=10, choices=EntryType.choices)
    category = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=255, blank=True)
    occurred_at = models.DateTimeField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
