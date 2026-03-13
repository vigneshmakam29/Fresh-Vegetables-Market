import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmermarketplace.settings')
django.setup()

from users.models import User
from marketplace.models import MarketPrice, Vegetable

def create_data():
    if not User.objects.filter(username='admin').exists():
        admin = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        admin.role = 'admin'
        admin.save()
        print("Superuser created")
        
    if not User.objects.filter(username='farmer1').exists():
        farmer = User.objects.create_user('farmer1', 'farmer@example.com', 'farmer123', role='farmer', location='Pune')
        print("Farmer created")
        
    if not User.objects.filter(username='buyer1').exists():
        buyer = User.objects.create_user('buyer1', 'buyer@example.com', 'buyer123', role='buyer', location='Pune')
        print("Buyer created")
        
    if not MarketPrice.objects.filter(vegetable_name='Tomato').exists():
        MarketPrice.objects.create(vegetable_name='Tomato', daily_price=40.00)
        MarketPrice.objects.create(vegetable_name='Potato', daily_price=25.00)
        print("Market prices added")
        
if __name__ == '__main__':
    create_data()
