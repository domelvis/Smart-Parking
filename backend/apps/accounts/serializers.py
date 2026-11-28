from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import Company

User = get_user_model()


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ('id', 'name', 'slug', 'document', 'is_active', 'created_at')
        read_only_fields = ('created_at',)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            'id', 'username', 'email', 'first_name', 'last_name',
            'company', 'role', 'phone', 'is_active',
        )
        read_only_fields = ('id',)
