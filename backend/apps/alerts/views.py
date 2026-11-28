from django.utils import timezone
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.accounts.permissions import TenantRolePermission
from .models import Alert, SystemEvent
from .serializers import AlertSerializer, SystemEventSerializer
from .services import dispatch_alert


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
        alert = serializer.save(company=self.request.user.company)
        if isinstance(alert, Alert):
            dispatch_alert(alert)


class AlertViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = Alert.objects.select_related('company', 'lot', 'camera')
    serializer_class = AlertSerializer
    permission_classes = [TenantRolePermission]

    @action(detail=True, methods=['post'])
    def resolve(self, request, pk=None):
        alert = self.get_object()
        alert.resolved = True
        alert.resolved_at = timezone.now()
        alert.save(update_fields=['resolved', 'resolved_at'])
        return Response(AlertSerializer(alert).data)


class SystemEventViewSet(TenantViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = SystemEvent.objects.select_related('company', 'lot', 'user')
    serializer_class = SystemEventSerializer
    permission_classes = [TenantRolePermission]
