from django.db import models
from apps.accounts.models import Company

class ParkingLot(models.Model):
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='parking_lots',
        null=True,
        blank=True,
    )
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    total_spots = models.IntegerField(default=0)
    latitude = models.FloatField()
    longitude = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class ParkingSpot(models.Model):
    STATUS_CHOICES = [
        ('free', 'Livre'),
        ('occupied', 'Ocupada'),
        ('reserved', 'Reservada'),
    ]

    lot = models.ForeignKey(ParkingLot, on_delete=models.CASCADE, related_name='spots')
    code = models.CharField(max_length=10)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='free')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.lot.name} - {self.code}'


class ParkingSpace(models.Model):
    class SpaceType(models.TextChoices):
        COMMON = 'Comum', 'Comum'
        ELDERLY = 'Idoso', 'Idoso'
        PCD = 'PCD', 'PCD'
        ELECTRIC = 'Eletrico', 'Eletrico'
        VIP = 'VIP', 'VIP'
        MOTORCYCLE = 'Moto', 'Moto'
        TRUCK = 'Caminhao', 'Caminhao'
        BUS = 'Onibus', 'Onibus'

    class Status(models.TextChoices):
        FREE = 'Livre', 'Livre'
        OCCUPIED = 'Ocupada', 'Ocupada'
        RESERVED = 'Reservada', 'Reservada'

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='parking_spaces',
    )
    lot = models.ForeignKey(
        ParkingLot,
        on_delete=models.CASCADE,
        related_name='new_spaces',
    )
    code = models.CharField(max_length=20)
    space_type = models.CharField(max_length=20, choices=SpaceType.choices, default=SpaceType.COMMON)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.FREE)
    roi = models.JSONField(default=list, blank=True)
    hourly_rate = models.DecimalField(max_digits=8, decimal_places=2, default=5)
    occupied_by = models.CharField(max_length=20, blank=True)
    occupied_since = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['lot_id', 'code']
        unique_together = ('lot', 'code')

    def __str__(self) -> str:
        return f'{self.lot.name} - {self.code}'


class Camera(models.Model):
    class Status(models.TextChoices):
        ONLINE = 'online', 'Online'
        OFFLINE = 'offline', 'Offline'

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='cameras')
    lot = models.ForeignKey(ParkingLot, on_delete=models.CASCADE, related_name='cameras')
    name = models.CharField(max_length=100)
    rtsp_url = models.CharField(max_length=500)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.OFFLINE)
    last_seen = models.DateTimeField(null=True, blank=True)
    enabled = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name


class Gate(models.Model):
    class GateType(models.TextChoices):
        ESP32 = 'ESP32', 'ESP32'
        RFID = 'RFID', 'RFID'
        ULTRASONIC = 'Ultrassom', 'Ultrassom'

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='gates')
    lot = models.ForeignKey(ParkingLot, on_delete=models.CASCADE, related_name='gates')
    name = models.CharField(max_length=100)
    gate_type = models.CharField(max_length=20, choices=GateType.choices)
    device_key = models.CharField(max_length=100, unique=True)
    is_open = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name
