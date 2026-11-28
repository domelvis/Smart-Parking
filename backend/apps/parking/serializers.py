from rest_framework import serializers
from .models import Camera, Gate, ParkingLot, ParkingSpace, ParkingSpot

class ParkingSpotSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParkingSpot
        fields = '__all__'

class ParkingLotSerializer(serializers.ModelSerializer):
    spots = ParkingSpotSerializer(many=True, read_only=True)

    class Meta:
        model = ParkingLot
        fields = '__all__'
        read_only_fields = ('company',)


class ParkingSpaceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParkingSpace
        fields = '__all__'
        read_only_fields = ('company', 'occupied_since', 'updated_at')


class CameraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Camera
        fields = '__all__'
        read_only_fields = ('company', 'last_seen', 'created_at')


class GateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gate
        fields = '__all__'
        read_only_fields = ('company', 'updated_at')
