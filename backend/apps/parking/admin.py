from django.contrib import admin
from .models import ParkingLot, ParkingSpot

@admin.register(ParkingLot)
class ParkingLotAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'total_spots', 'created_at')

@admin.register(ParkingSpot)
class ParkingSpotAdmin(admin.ModelAdmin):
    list_display = ('lot', 'code', 'status', 'updated_at')
    list_filter = ('status', 'lot')
