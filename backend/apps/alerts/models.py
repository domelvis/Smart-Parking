from django.db import models
from django.contrib.auth import get_user_model

from apps.accounts.models import Company
from apps.parking.models import Camera, ParkingLot

User = get_user_model()


class SystemEvent(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='system_events')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    lot = models.ForeignKey(ParkingLot, on_delete=models.SET_NULL, null=True, blank=True)
    event_type = models.CharField(max_length=100)
    payload = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']


class Alert(models.Model):
    class AlertType(models.TextChoices):
        OCCUPANCY = 'Lotacao', 'Lotacao'
        SUSPECT = 'VeiculoSuspeito', 'Veiculo suspeito'
        OVERTIME = 'TempoExcedido', 'Tempo excedido'
        CAMERA = 'FalhaCamera', 'Falha camera'

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='alerts')
    lot = models.ForeignKey(ParkingLot, on_delete=models.SET_NULL, null=True, blank=True)
    camera = models.ForeignKey(Camera, on_delete=models.SET_NULL, null=True, blank=True)
    alert_type = models.CharField(max_length=30, choices=AlertType.choices)
    title = models.CharField(max_length=150)
    message = models.TextField()
    severity = models.CharField(
        max_length=10,
        choices=(('baixa', 'Baixa'), ('media', 'Media'), ('alta', 'Alta'), ('critica', 'Critica')),
        default='media',
    )
    resolved = models.BooleanField(default=False)
    webhook_sent = models.BooleanField(default=False)
    telegram_sent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
