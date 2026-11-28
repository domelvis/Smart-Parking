from rest_framework.routers import DefaultRouter

from .views import CashFlowViewSet, PaymentViewSet, PlanViewSet, ReservationViewSet, SubscriptionViewSet

router = DefaultRouter()
router.register('plans', PlanViewSet, basename='plan')
router.register('reservations', ReservationViewSet, basename='reservation')
router.register('payments', PaymentViewSet, basename='payment')
router.register('subscriptions', SubscriptionViewSet, basename='subscription')
router.register('cash-flow', CashFlowViewSet, basename='cash-flow')

urlpatterns = router.urls
