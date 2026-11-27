from django.core.management.base import BaseCommand
from apps.parking.models import ParkingLot, ParkingSpot

class Command(BaseCommand):
    help = 'Popula o banco com um estacionamento de exemplo'

    def handle(self, *args, **kwargs):
        lot, created = ParkingLot.objects.get_or_create(
            name='Estacionamento Centro',
            defaults={
                'address': 'Rua Principal, 100',
                'total_spots': 10,
                'latitude': -23.5505,
                'longitude': -46.6333,
            },
        )

        if created:
            for i in range(1, 11):
                ParkingSpot.objects.create(
                    lot=lot,
                    code=f'A{i:02d}',
                    status='free',
                )
            self.stdout.write(self.style.SUCCESS('Estacionamento de exemplo criado com 10 vagas.'))
        else:
            self.stdout.write(self.style.WARNING('Estacionamento de exemplo já existe.'))
