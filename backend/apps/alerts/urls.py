from rest_framework.routers import DefaultRouter

from .views import AlertViewSet, SystemEventViewSet

router = DefaultRouter()
router.register('alerts', AlertViewSet, basename='alert')
router.register('events', SystemEventViewSet, basename='system-event')

urlpatterns = router.urls
