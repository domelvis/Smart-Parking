from rest_framework import serializers

from .models import Alert, SystemEvent


class SystemEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = SystemEvent
        fields = '__all__'
        read_only_fields = ('company', 'created_at')


class AlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alert
        fields = '__all__'
        read_only_fields = ('company', 'telegram_sent', 'webhook_sent', 'created_at')
