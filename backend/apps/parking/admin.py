from django.contrib import admin
from .models import Camera, Gate, ParkingLot, ParkingSpace, ParkingSpot

@admin.register(ParkingLot)
class ParkingLotAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'total_spots', 'created_at')

@admin.register(ParkingSpot)
class ParkingSpotAdmin(admin.ModelAdmin):
    list_display = ('lot', 'code', 'status', 'updated_at')
    list_filter = ('status', 'lot')


@admin.register(ParkingSpace)
class ParkingSpaceAdmin(admin.ModelAdmin):
    list_display = ('lot', 'code', 'company', 'space_type', 'status', 'occupied_by', 'updated_at')
    list_filter = ('company', 'lot', 'space_type', 'status')
    search_fields = ('code', 'occupied_by')


@admin.register(Camera)
class CameraAdmin(admin.ModelAdmin):
    list_display = ('name', 'company', 'lot', 'status', 'enabled', 'last_seen')
    list_filter = ('company', 'status', 'enabled')


@admin.register(Gate)
class GateAdmin(admin.ModelAdmin):
    list_display = ('name', 'company', 'lot', 'gate_type', 'is_open', 'updated_at')
