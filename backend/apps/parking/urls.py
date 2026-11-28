from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

urlpatterns = [
    path('lots/', views.ParkingLotListView.as_view(), name='parking-lots'),
    path('spots/', views.ParkingSpotListView.as_view(), name='parking-spots'),
]

router = DefaultRouter()
router.register('lots', views.ParkingLotViewSet, basename='parking-lot')
router.register('vagas', views.ParkingSpaceViewSet, basename='parking-space')
router.register('cameras', views.CameraViewSet, basename='camera')
router.register('gates', views.GateViewSet, basename='gate')
router.register('dashboard', views.DashboardView, basename='dashboard')
urlpatterns += router.urls
