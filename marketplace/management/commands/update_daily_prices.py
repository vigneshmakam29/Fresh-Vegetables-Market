from django.core.management.base import BaseCommand
from marketplace.services import auto_update_daily_market_prices

class Command(BaseCommand):
    help = 'Automatically updates daily vegetable average market prices without manual input.'

    def handle(self, *args, **options):
        auto_update_daily_market_prices(force=True)
        self.stdout.write(self.style.SUCCESS('Successfully auto-updated daily market prices!'))
