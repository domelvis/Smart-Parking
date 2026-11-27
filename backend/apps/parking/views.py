from rest_framework import generics
from .models import ParkingLot, ParkingSpot
from .serializers import ParkingLotSerializer, ParkingSpotSerializer

class ParkingLotListView(generics.ListCreateAPIView):
    queryset = ParkingLot.objects.all()
    serializer_class = ParkingLotSerializer

class ParkingSpotListView(generics.ListCreateAPIView):
    queryset = ParkingSpot.objects.all()
    serializer_class = ParkingSpotSerializer
