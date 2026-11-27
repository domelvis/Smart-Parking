from django.urls import re_path
from apps.parking.consumers import ParkingConsumer

websocket_urlpatterns = [
    re_path(r'ws/parking/$', ParkingConsumer.as_asgi()),
]
