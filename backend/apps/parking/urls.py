from django.urls import path
from . import views

urlpatterns = [
    path('lots/', views.ParkingLotListView.as_view(), name='parking-lots'),
    path('spots/', views.ParkingSpotListView.as_view(), name='parking-spots'),
]
