from rest_framework.views import APIView
from rest_framework.response import Response
from apps.parking.models import ParkingLot, ParkingSpot

class OccupancyStatsView(APIView):
    def get(self, request):
        lots = ParkingLot.objects.all()
        data = []
        for lot in lots:
            spots = lot.spots.all()
            total = spots.count()
            occupied = spots.filter(status='occupied').count()
            free = spots.filter(status='free').count()
            reserved = spots.filter(status='reserved').count()
            data.append({
                'lot_id': lot.id,
                'lot_name': lot.name,
                'total': total,
                'occupied': occupied,
                'free': free,
                'reserved': reserved,
                'occupancy_rate': round((occupied / total) * 100, 1) if total > 0 else 0,
            })
        return Response(data)
