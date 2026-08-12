from django.utils import timezone
from .services import auto_update_daily_market_prices

class AutoDailyPriceMiddleware:
    """
    Middleware that automatically ensures daily market prices are updated 
    every day without needing any manual user permission or admin trigger.
    """
    _last_checked_date = None

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        today = timezone.now().date()
        if AutoDailyPriceMiddleware._last_checked_date != today:
            try:
                auto_update_daily_market_prices()
                AutoDailyPriceMiddleware._last_checked_date = today
            except Exception as e:
                pass
        return self.get_response(request)
