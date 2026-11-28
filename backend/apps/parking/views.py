from django.utils import timezone
from rest_framework import generics, status, viewsets
from rest_framework.decorators import action
from django.db import models
from rest_framework.response import Response

from apps.accounts.permissions import TenantRolePermission
from apps.payments.models import CashFlow
from apps.vehicles.models import PlateDetection
from .models import Camera, Gate, ParkingLot, ParkingSpace, ParkingSpot
from .serializers import (
    CameraSerializer,
    GateSerializer,
    ParkingLotSerializer,
    ParkingSpaceSerializer,
    ParkingSpotSerializer,
)

class ParkingLotListView(generics.ListCreateAPIView):
    queryset = ParkingLot.objects.all()
    serializer_class = ParkingLotSerializer

class ParkingSpotListView(generics.ListCreateAPIView):
    queryset = ParkingSpot.objects.all()
    serializer_class = ParkingSpotSerializer


class TenantViewSetMixin:
    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.user
        if user.is_superuser:
            return queryset
        if user.company_id:
            return queryset.filter(company_id=user.company_id)
        return queryset.none()

    def perform_create(self, serializer):
        serializer.save(company=self.request.user.company)


class ParkingLotViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = ParkingLot.objects.prefetch_related('spots', 'new_spaces')
    serializer_class = ParkingLotSerializer
    permission_classes = [TenantRolePermission]


class ParkingSpaceViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = ParkingSpace.objects.select_related('lot', 'company')
    serializer_class = ParkingSpaceSerializer
    permission_classes = [TenantRolePermission]
    filterset_fields = ('lot', 'status', 'space_type')
    search_fields = ('code', 'occupied_by')
    ordering_fields = ('code', 'status', 'updated_at')

    @action(detail=True, methods=['post'])
    def liberar(self, request, pk=None):
        space = self.get_object()
        space.status = ParkingSpace.Status.FREE
        space.occupied_by = ''
        space.occupied_since = None
        space.save(update_fields=['status', 'occupied_by', 'occupied_since', 'updated_at'])
        return Response(ParkingSpaceSerializer(space).data)


class CameraViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = Camera.objects.select_related('lot', 'company')
    serializer_class = CameraSerializer
    permission_classes = [TenantRolePermission]
    filterset_fields = ('lot', 'status', 'enabled')


class GateViewSet(TenantViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = Gate.objects.select_related('lot', 'company')
    serializer_class = GateSerializer
    permission_classes = [TenantRolePermission]


class GateTriggerView(viewsets.ViewSet):
    permission_classes = [TenantRolePermission]

    def create(self, request):
        device_key = str(request.data.get('device_key', '')).strip()
        action_name = str(request.data.get('action', 'open')).strip()
        gate = Gate.objects.filter(device_key=device_key).first()
        if gate is None:
            return Response({'detail': 'Cancela nao encontrada.'}, status=status.HTTP_404_NOT_FOUND)
        if request.user.company_id and gate.company_id != request.user.company_id:
            return Response({'detail': 'Acesso negado.'}, status=status.HTTP_403_FORBIDDEN)
        gate.is_open = action_name.lower() in {'open', 'abrir'}
        gate.save(update_fields=['is_open', 'updated_at'])
        return Response(GateSerializer(gate).data)


class DashboardView(viewsets.ViewSet):
    permission_classes = [TenantRolePermission]

    def list(self, request):
        user = request.user
        if user.is_superuser:
            spaces = ParkingSpace.objects.all()
            detections = PlateDetection.objects.all()
            revenue = CashFlow.objects.filter(entry_type='Receita')
        elif user.company_id:
            spaces = ParkingSpace.objects.filter(company_id=user.company_id)
            detections = PlateDetection.objects.filter(company_id=user.company_id)
            revenue = CashFlow.objects.filter(company_id=user.company_id, entry_type='Receita')
        else:
            spaces = ParkingSpace.objects.none()
            detections = PlateDetection.objects.none()
            revenue = CashFlow.objects.none()

        total = spaces.count()
        occupied = spaces.filter(status=ParkingSpace.Status.OCCUPIED).count()
        free = spaces.filter(status=ParkingSpace.Status.FREE).count()
        reserved = spaces.filter(status=ParkingSpace.Status.RESERVED).count()
        today = timezone.now().date()
        today_revenue = sum(
            (float(item.amount) for item in revenue.filter(occurred_at__date=today)),
            0.0,
        )
        active_sessions = detections.filter(exit_at__isnull=True).count()
        duration = detections.exclude(duration_seconds=0).aggregate(
            average=models.Avg('duration_seconds')
        )['average'] or 0
        return Response({
            'total': total,
            'livres': free,
            'ocupadas': occupied,
            'reservadas': reserved,
            'taxa_ocupacao': round((occupied / total) * 100, 1) if total else 0,
            'receita_hoje': today_revenue,
            'tempo_medio_segundos': round(duration),
            'entradas_ativas': active_sessions,
            'saidas_hoje': detections.filter(exit_at__date=today).count(),
        })
