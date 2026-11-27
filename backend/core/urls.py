from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/parking/', include('apps.parking.urls')),
    path('api/analytics/', include('apps.analytics.urls')),
]
