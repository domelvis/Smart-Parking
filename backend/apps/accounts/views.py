from django.contrib.auth import get_user_model
from rest_framework import permissions, viewsets

from .models import Company
from .serializers import CompanySerializer, UserSerializer

User = get_user_model()


class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    permission_classes = [permissions.IsAdminUser]


class UserViewSet(viewsets.ModelViewSet):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAdminUser]

    def get_queryset(self):
        queryset = User.objects.select_related('company')
        if self.request.user.is_superuser:
            return queryset
        if self.request.user.company_id:
            return queryset.filter(company_id=self.request.user.company_id)
        return queryset.none()
