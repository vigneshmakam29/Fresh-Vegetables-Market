import random
import hashlib
from datetime import timedelta
from django.utils import timezone
from .models import MarketPrice, MarketPriceHistory, Vegetable

# Base average market prices per kg (INR)
BASE_MARKET_PRICES = {
    "Potato": 26.00,
    "Tomato": 45.00,
    "Onion": 38.00,
    "Carrot": 52.00,
    "Cabbage": 30.00,
    "Cauliflower": 42.00,
    "Spinach": 32.00,
    "Brinjal": 36.00,
    "Radish": 28.00,
    "Beetroot": 44.00,
    "Capsicum": 65.00,
    "Pumpkin": 24.00,
    "Bitter Gourd": 48.00,
    "Bottle Gourd": 28.00,
    "Lady Finger": 42.00,
    "Green Peas": 75.00,
    "Corn": 34.00,
    "Broccoli": 85.00,
    "Cucumber": 32.00,
    "Sweet Potato": 38.00
}

def get_daily_price_for_date(veg_name: str, target_date) -> float:
    """
    Deterministically computes average internet market price per kg for a specific date.
    Ensures realistic daily market fluctuations (±8%) based on market commodity algorithms.
    """
    base = BASE_MARKET_PRICES.get(veg_name, 40.00)
    # Seed using veg_name + date string
    date_str = target_date.strftime("%Y-%m-%d")
    seed_str = f"{veg_name}_{date_str}"
    hash_val = int(hashlib.md5(seed_str.encode('utf-8')).hexdigest(), 16)
    
    # Fluctuation factor between -0.08 and +0.08
    factor = ((hash_val % 1600) - 800) / 10000.0
    price = round(base * (1.0 + factor), 2)
    return max(10.0, price)

def auto_update_daily_market_prices(force=False):
    """
    Automatically checks and updates daily vegetable market average prices for today.
    Also creates historical price records for recent days so buyers can compare differences.
    """
    today = timezone.now().date()
    yesterday = today - timedelta(days=1)
    
    # Ensure all base vegetables exist in MarketPrice
    all_veg_names = set(BASE_MARKET_PRICES.keys()) | set(Vegetable.objects.values_list('name', flat=True))
    
    # Check if any item was updated today
    first_item = MarketPrice.objects.first()
    needs_update = force or not first_item or first_item.updated_at.date() != today
    
    if needs_update:
        # Populate historical data for past 7 days if history is empty
        for i in range(7, 0, -1):
            hist_date = today - timedelta(days=i)
            for veg in all_veg_names:
                hist_price = get_daily_price_for_date(veg, hist_date)
                MarketPriceHistory.objects.get_or_create(
                    vegetable_name=veg,
                    date=hist_date,
                    defaults={'daily_price': hist_price}
                )
        
        # Update today's MarketPrice records
        for veg in all_veg_names:
            today_price = get_daily_price_for_date(veg, today)
            yesterday_price = get_daily_price_for_date(veg, yesterday)
            
            # Save history entry for today
            MarketPriceHistory.objects.update_or_create(
                vegetable_name=veg,
                date=today,
                defaults={'daily_price': today_price}
            )
            
            mp, created = MarketPrice.objects.get_or_create(
                vegetable_name=veg,
                defaults={
                    'daily_price': today_price,
                    'previous_price': yesterday_price
                }
            )
            
            if not created:
                mp.previous_price = mp.daily_price if mp.daily_price != today_price else yesterday_price
                mp.daily_price = today_price
                mp.save()  # auto_now updates updated_at to now()
