from django.contrib import admin

from .models import PlateDetection, Vehicle


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('plate', 'company', 'vehicle_type', 'brand', 'model', 'color', 'is_suspect')
    list_filter = ('company', 'vehicle_type', 'is_suspect')
    search_fields = ('plate', 'brand', 'model')


@admin.register(PlateDetection)
class PlateDetectionAdmin(admin.ModelAdmin):
    list_display = ('plate', 'company', 'lot', 'space', 'entry_at', 'exit_at', 'calculated_fee')
