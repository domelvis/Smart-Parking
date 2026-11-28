from decimal import Decimal

from django.db import models
from apps.accounts.models import Company
from apps.parking.models import ParkingLot, ParkingSpace


class Vehicle(models.Model):
    class VehicleType(models.TextChoices):
        CAR = 'Carro', 'Carro'
        MOTORCYCLE = 'Moto', 'Moto'
        TRUCK = 'Caminhao', 'Caminhao'
        BUS = 'Onibus', 'Onibus'

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='vehicles')
    plate = models.CharField(max_length=10)
    vehicle_type = models.CharField(max_length=20, choices=VehicleType.choices, default=VehicleType.CAR)
    brand = models.CharField(max_length=50, blank=True)
    model = models.CharField(max_length=50, blank=True)
    color = models.CharField(max_length=30, blank=True)
    is_suspect = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('company', 'plate')
        ordering = ['plate']

    def __str__(self) -> str:
        return self.plate


class PlateDetection(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='plate_detections')
    lot = models.ForeignKey(ParkingLot, on_delete=models.CASCADE, related_name='plate_detections')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.SET_NULL, null=True, blank=True, related_name='detections')
    space = models.ForeignKey(ParkingSpace, on_delete=models.SET_NULL, null=True, blank=True, related_name='detections')
    plate = models.CharField(max_length=10)
    crop_image = models.ImageField(upload_to='plate-crops/', null=True, blank=True)
    entry_at = models.DateTimeField()
    exit_at = models.DateTimeField(null=True, blank=True)
    duration_seconds = models.PositiveIntegerField(default=0)
    calculated_fee = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0'))
    confidence = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-entry_at']

    def close_session(self, exit_at) -> Decimal:
        self.exit_at = exit_at
        seconds = max(0, int((exit_at - self.entry_at).total_seconds()))
        self.duration_seconds = seconds
        hourly_rate = self.space.hourly_rate if self.space else Decimal('5')
        hours = Decimal(seconds) / Decimal(3600)
        self.calculated_fee = (hours * hourly_rate).quantize(Decimal('0.01'))
        self.save(update_fields=['exit_at', 'duration_seconds', 'calculated_fee'])
        return self.calculated_fee
