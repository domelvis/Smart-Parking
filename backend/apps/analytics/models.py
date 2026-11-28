from django.db import models

from apps.accounts.models import Company
from apps.parking.models import ParkingLot


class OccupancyMetric(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='occupancy_metrics')
    lot = models.ForeignKey(ParkingLot, on_delete=models.CASCADE, related_name='occupancy_metrics')
    measured_at = models.DateTimeField()
    total_spaces = models.PositiveIntegerField()
    occupied_spaces = models.PositiveIntegerField()
    reserved_spaces = models.PositiveIntegerField()
    free_spaces = models.PositiveIntegerField()
    occupancy_rate = models.FloatField()

    class Meta:
        ordering = ['-measured_at']
        unique_together = ('lot', 'measured_at')
