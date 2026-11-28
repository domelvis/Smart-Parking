from rest_framework import viewsets

from apps.accounts.permissions import TenantRolePermission
from .models import CashFlow, Payment, Plan, Reservation, Subscription
from .serializers import (
    CashFlowSerializer,
    PaymentSerializer,
    PlanSerializer,
    ReservationSerializer,
    SubscriptionSerializer,
)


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


class PlanViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = Plan.objects.all()
    permission_classes = [TenantRolePermission]
    serializer_class = PlanSerializer


class ReservationViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = Reservation.objects.select_related('lot', 'space', 'user')
    permission_classes = [TenantRolePermission]
    serializer_class = ReservationSerializer


class PaymentViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = Payment.objects.select_related('reservation', 'user')
    permission_classes = [TenantRolePermission]
    serializer_class = PaymentSerializer


class SubscriptionViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = Subscription.objects.select_related('plan', 'user', 'vehicle')
    permission_classes = [TenantRolePermission]
    serializer_class = SubscriptionSerializer


class CashFlowViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = CashFlow.objects.all()
    permission_classes = [TenantRolePermission]
    serializer_class = CashFlowSerializer
