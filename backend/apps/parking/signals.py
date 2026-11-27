from django.db.models.signals import post_save
from django.dispatch import receiver
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from .models import ParkingSpot

@receiver(post_save, sender=ParkingSpot)
def broadcast_spot_update(sender, instance, **kwargs):
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        'parking_updates',
        {
            'type': 'parking_update',
            'data': {
                'spot_id': instance.id,
                'lot_id': instance.lot_id,
                'code': instance.code,
                'status': instance.status,
            },
        },
    )
