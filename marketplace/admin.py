from django.contrib import admin
from .models import Vegetable, MarketPrice, Order

@admin.register(Vegetable)
class VegetableAdmin(admin.ModelAdmin):
    list_display = ('name', 'farmer', 'price_per_kg', 'quantity', 'location', 'created_at')
    search_fields = ('name', 'farmer__username', 'location')
    list_filter = ('location', 'created_at')

@admin.register(MarketPrice)
class MarketPriceAdmin(admin.ModelAdmin):
    list_display = ('vegetable_name', 'daily_price', 'updated_at')
    search_fields = ('vegetable_name',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'buyer', 'vegetable', 'quantity', 'total_price', 'order_status', 'payment_status')
    list_filter = ('order_status', 'payment_status')
    search_fields = ('buyer__username', 'vegetable__name')
