from django.db import models

class ParkingLot(models.Model):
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
