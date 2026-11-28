from django.urls import path
from .views import OccupancyStatsView
from apps.parking.views import DashboardView
from rest_framework.routers import DefaultRouter
from django.urls import path

urlpatterns = [
    path('occupancy/', OccupancyStatsView.as_view(), name='occupancy-stats'),
    path('', OccupancyStatsView.as_view(), name='analytics-root'),
]
