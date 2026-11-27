from rest_framework import serializers
from .models import ParkingLot, ParkingSpot

class ParkingSpotSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParkingSpot
        fields = '__all__'

class ParkingLotSerializer(serializers.ModelSerializer):
    spots = ParkingSpotSerializer(many=True, read_only=True)

    class Meta:
        model = ParkingLot
        fields = '__all__'
