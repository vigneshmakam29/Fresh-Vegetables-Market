import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmermarketplace.settings')
django.setup()

from marketplace.models import Vegetable

category_mapping = {
    "Potato": "Root Vegetables",
    "Carrot": "Root Vegetables",
    "Radish": "Root Vegetables",
    "Beetroot": "Root Vegetables",
    "Sweet Potato": "Root Vegetables",
    
    "Spinach": "Leafy Vegetables",
    "Cabbage": "Leafy Vegetables",
    
    "Bitter Gourd": "Gourds",
    "Bottle Gourd": "Gourds",
    "Pumpkin": "Gourds",
    
    "Cauliflower": "Cruciferous Vegetables",
    "Broccoli": "Cruciferous Vegetables",
    
    "Green Peas": "Pods",
    "Lady Finger": "Pods",
    
    "Corn": "Grains",
    
    "Tomato": "Fruit Vegetables",
    "Brinjal": "Fruit Vegetables",
    "Capsicum": "Fruit Vegetables",
    "Cucumber": "Fruit Vegetables",
}

def update_categories():
    vegetables = Vegetable.objects.all()
    updated_count = 0
    for veg in vegetables:
        if veg.name in category_mapping:
            veg.category = category_mapping[veg.name]
            veg.save()
            updated_count += 1
            print(f"Updated {veg.name} ({veg.id}) -> {veg.category}")
    print(f"Total vegetables updated: {updated_count}")

if __name__ == '__main__':
    update_categories()
