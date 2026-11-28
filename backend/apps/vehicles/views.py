from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.accounts.permissions import TenantRolePermission
from .models import PlateDetection, Vehicle
from .serializers import PlateDetectionSerializer, VehicleSerializer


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


class VehicleViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = Vehicle.objects.select_related('company')
    serializer_class = VehicleSerializer
    permission_classes = [TenantRolePermission]
    search_fields = ('plate', 'brand', 'model', 'color')
    ordering_fields = ('plate', 'created_at')


class PlateDetectionViewSet(TenantViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = PlateDetection.objects.select_related('company', 'lot', 'vehicle', 'space')
    serializer_class = PlateDetectionSerializer
    permission_classes = [TenantRolePermission]
    filterset_fields = ('lot', 'plate', 'exit_at')
    search_fields = ('plate',)
    ordering_fields = ('entry_at', 'calculated_fee')

    @action(detail=True, methods=['post'])
    def close(self, request, pk=None):
        detection = self.get_object()
        if detection.exit_at:
            return Response(PlateDetectionSerializer(detection).data)
        fee = detection.close_session(__import__('django.utils.timezone', fromlist=['timezone']).timezone.now())
        return Response({'id': detection.id, 'calculated_fee': str(fee), 'duration_seconds': detection.duration_seconds})
