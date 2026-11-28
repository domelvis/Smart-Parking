from rest_framework.views import APIView
from rest_framework.response import Response
from apps.parking.models import ParkingLot, ParkingSpace

class OccupancyStatsView(APIView):
    def get(self, request):
        lots = ParkingLot.objects.all()
        if request.user.is_authenticated and request.user.company_id:
            lots = lots.filter(company_id=request.user.company_id)
        elif request.user.is_authenticated and not request.user.is_superuser:
            lots = lots.none()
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
