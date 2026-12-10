from django.core.management.base import BaseCommand
from shop.models import Item


class Command(BaseCommand):

    help = 'Display expensive and cheap items'

    def handle(self, *args, **kwargs):

        expensive = Item.objects.expensive_items()
        cheap = Item.objects.cheap_items()

        self.stdout.write('\n--- EXPENSIVE ITEMS ---')

        for item in expensive:
            self.stdout.write(f'{item.name} - {item.price} GEL')

        self.stdout.write('\n--- CHEAP ITEMS ---')

        for item in cheap:
            self.stdout.write(f'{item.name} - {item.price} GEL')