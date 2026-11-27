from django.urls import path
from .views import OccupancyStatsView

urlpatterns = [
    path('occupancy/', OccupancyStatsView.as_view(), name='occupancy-stats'),
]
