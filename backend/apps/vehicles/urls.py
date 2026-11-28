from rest_framework.routers import DefaultRouter

from .views import PlateDetectionViewSet, VehicleViewSet

router = DefaultRouter()
router.register('', VehicleViewSet, basename='vehicle')
router.register('history', PlateDetectionViewSet, basename='plate-detection')

urlpatterns = router.urls
