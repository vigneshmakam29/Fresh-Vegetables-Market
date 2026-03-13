from django import forms
from .models import Vegetable, Order

class VegetableForm(forms.ModelForm):
    class Meta:
        model = Vegetable
        fields = ['name', 'category', 'image', 'price_per_kg', 'quantity', 'location']

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['quantity']
