from django.db import models
from django.conf import settings

class Vegetable(models.Model):
    CATEGORY_CHOICES = (
        ('Root Vegetables', 'Root Vegetables'),
        ('Leafy Vegetables', 'Leafy Vegetables'),
        ('Gourds', 'Gourds'),
        ('Cruciferous Vegetables', 'Cruciferous Vegetables'),
        ('Pods', 'Pods'),
        ('Grains', 'Grains'),
        ('Fruit Vegetables', 'Fruit Vegetables'),
        ('Vegetables', 'Other Vegetables'),
    )

    farmer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, limit_choices_to={'role': 'farmer'})
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='vegetables/')
    price_per_kg = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.DecimalField(max_digits=10, decimal_places=2, help_text="Quantity in kg")
    location = models.CharField(max_length=255)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Vegetables')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class MarketPrice(models.Model):
    vegetable_name = models.CharField(max_length=255)
    daily_price = models.DecimalField(max_digits=10, decimal_places=2)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.vegetable_name} - {self.daily_price}"

class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )
    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, limit_choices_to={'role': 'buyer'})
    vegetable = models.ForeignKey(Vegetable, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    order_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_status = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} by {self.buyer.username}"
