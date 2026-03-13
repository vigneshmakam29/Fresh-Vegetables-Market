import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmermarketplace.settings')
django.setup()

from users.models import User
from marketplace.models import MarketPrice, Vegetable

vegetables = [
    "Potato", "Tomato", "Onion", "Carrot", "Cabbage", "Cauliflower", 
    "Spinach", "Brinjal", "Radish", "Beetroot", "Capsicum", "Pumpkin", 
    "Bitter Gourd", "Bottle Gourd", "Lady Finger", "Green Peas", 
    "Corn", "Broccoli", "Cucumber", "Sweet Potato"
]

def add_data():
    farmer = User.objects.filter(username='farmer1').first()
    if not farmer:
        print("Error: farmer1 not found in database.")
        return

    for veg in vegetables:
        # Generate random realistic prices
        market_price = round(random.uniform(20.0, 80.0), 2)
        # Farmer sets a price slightly different from the market
        farmer_price = round(market_price + random.uniform(-5.0, 10.0), 2)
        
        # 1. Add/Update Market Price
        MarketPrice.objects.update_or_create(
            vegetable_name=veg,
            defaults={'daily_price': market_price}
        )
        
        # 2. Add Vegetable for the farmer in the marketplace
        if not Vegetable.objects.filter(name=veg, farmer=farmer).exists():
            Vegetable.objects.create(
                farmer=farmer,
                name=veg,
                price_per_kg=farmer_price,
                quantity=random.randint(50, 300),
                location='Pune'
            )
            
    print(f"Successfully added {len(vegetables)} vegetables to the Daily Market Prices and Farmer's Inventory!")

if __name__ == '__main__':
    add_data()
