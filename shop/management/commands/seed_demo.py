from django.core.management.base import BaseCommand

from shop.models import Basket, Bike, Frame, Seat, Tire


class Command(BaseCommand):
    help = 'Create demo spare parts and bikes for a quick local run.'

    def handle(self, *args, **options):
        if Bike.objects.exists():
            self.stdout.write('Demo data already present, nothing to do.')
            return

        frames = {color: Frame.objects.create(color=color, quantity=5) for color in ('red', 'black', 'white')}
        seats = {color: Seat.objects.create(color=color, quantity=5) for color in ('black', 'brown')}
        tires = {kind: Tire.objects.create(type=kind, quantity=10) for kind in ('road', 'mountain')}
        basket = Basket.objects.create(quantity=3)

        Bike.objects.create(
            name='City Cruiser',
            description='Comfortable bike for daily rides with a basket.',
            has_basket=True,
            frame=frames['white'],
            tire=tires['road'],
            seat=seats['brown'],
        )
        Bike.objects.create(
            name='Forest Trail',
            description='Mountain bike with a sturdy frame for off-road trips.',
            has_basket=False,
            frame=frames['black'],
            tire=tires['mountain'],
            seat=seats['black'],
        )
        Bike.objects.create(
            name='Red Rocket',
            description='Light road bike for speed lovers.',
            has_basket=False,
            frame=frames['red'],
            tire=tires['road'],
            seat=seats['black'],
        )
        self.stdout.write(self.style.SUCCESS(f'Created {Bike.objects.count()} demo bikes; baskets in stock: {basket.quantity}.'))
