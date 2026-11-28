from rest_framework import serializers

from .models import PlateDetection, Vehicle


class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = '__all__'
        read_only_fields = ('company', 'created_at')


class PlateDetectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlateDetection
        fields = '__all__'
        read_only_fields = ('company', 'duration_seconds', 'calculated_fee', 'created_at')
