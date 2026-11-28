import os

import requests
from django.utils import timezone

from .models import Alert


def dispatch_alert(alert: Alert) -> Alert:
    telegram_url = os.environ.get('TELEGRAM_BOT_URL', '')
    webhook_url = os.environ.get('ALERT_WEBHOOK_URL', '')

    if telegram_url:
        response = requests.post(
            telegram_url,
            json={'text': f'[{alert.severity}] {alert.title}: {alert.message}'},
            timeout=5,
        )
        alert.telegram_sent = response.ok

    if webhook_url:
        response = requests.post(
            webhook_url,
            json={
                'title': alert.title,
                'message': alert.message,
                'severity': alert.severity,
                'created_at': alert.created_at.isoformat(),
            },
            timeout=5,
        )
        alert.webhook_sent = response.ok

    alert.save(update_fields=['telegram_sent', 'webhook_sent'])
    return alert
