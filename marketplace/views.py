from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Vegetable, MarketPrice, MarketPriceHistory, Order
from .forms import VegetableForm, OrderForm
from .services import auto_update_daily_market_prices

def home(request):
    auto_update_daily_market_prices()
    return render(request, 'marketplace/home.html')

def about(request):
    return render(request, 'marketplace/about.html')

def daily_prices(request):
    # Automatically update daily market prices without requiring permission
    auto_update_daily_market_prices()
    prices = MarketPrice.objects.all().order_by('vegetable_name')
    history = MarketPriceHistory.objects.all().order_by('-date', 'vegetable_name')[:70]
    
    # Organize history by vegetable for easy comparison
    veg_history = {}
    for h in history:
        if h.vegetable_name not in veg_history:
            veg_history[h.vegetable_name] = []
        veg_history[h.vegetable_name].append(h)
        
    return render(request, 'marketplace/daily_prices.html', {
        'prices': prices,
        'veg_history': veg_history
    })

def market(request):
    auto_update_daily_market_prices()
    location_query = request.GET.get('location', '')
    category_query = request.GET.get('category', '')
    
    vegetables = Vegetable.objects.all()
    
    if location_query:
        vegetables = vegetables.filter(location__icontains=location_query)
        
    if category_query:
        vegetables = vegetables.filter(category=category_query)
        
    # Get Market Prices map
    market_prices_map = {mp.vegetable_name.lower(): mp for mp in MarketPrice.objects.all()}
    
    for veg in vegetables:
        mp_obj = market_prices_map.get(veg.name.lower(), None)
        veg.market_price_obj = mp_obj
        veg.market_price = mp_obj.daily_price if mp_obj else None
        
    categories = [choice[0] for choice in Vegetable.CATEGORY_CHOICES if choice[0] != 'Vegetables']
        
    return render(request, 'marketplace/market.html', {
        'vegetables': vegetables, 
        'location_query': location_query,
        'category_query': category_query,
        'categories': categories
    })

@login_required
def checkout(request, veg_id):
    vegetable = get_object_or_404(Vegetable, id=veg_id)
    if not request.user.is_buyer():
        messages.error(request, "Only buyers can purchase vegetables.")
        return redirect('market')
        
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            quantity = form.cleaned_data['quantity']
            if quantity > vegetable.quantity:
                messages.error(request, f"Only {vegetable.quantity} kg available.")
            else:
                # Buyers cannot set price below farmer's price
                # Price is fixed from backend
                total_price = quantity * vegetable.price_per_kg
                order = form.save(commit=False)
                order.buyer = request.user
                order.vegetable = vegetable
                order.total_price = total_price
                order.save()
                
                # Deduct quantity
                vegetable.quantity -= quantity
                vegetable.save()
                
                messages.success(request, "Order placed successfully! Please complete payment.")
                return redirect('buyer_dashboard')
    else:
        form = OrderForm()
        
    return render(request, 'marketplace/checkout.html', {'vegetable': vegetable, 'form': form})

@login_required
def farmer_dashboard(request):
    if not request.user.is_farmer():
        return redirect('home')
        
    vegetables = Vegetable.objects.filter(farmer=request.user)
    orders = Order.objects.filter(vegetable__farmer=request.user).order_by('-created_at')
    
    earnings = sum(order.total_price for order in orders if order.payment_status)
    
    if request.method == 'POST':
        form = VegetableForm(request.POST, request.FILES)
        if form.is_valid():
            veg = form.save(commit=False)
            veg.farmer = request.user
            veg.save()
            messages.success(request, "Vegetable added successfully!")
            return redirect('farmer_dashboard')
    else:
        form = VegetableForm()
        
    return render(request, 'marketplace/farmer_dashboard.html', {
        'vegetables': vegetables,
        'orders': orders,
        'form': form,
        'earnings': earnings
    })

@login_required
def edit_vegetable(request, veg_id):
    vegetable = get_object_or_404(Vegetable, id=veg_id, farmer=request.user)
    if request.method == 'POST':
        form = VegetableForm(request.POST, request.FILES, instance=vegetable)
        if form.is_valid():
            form.save()
            messages.success(request, "Vegetable updated successfully!")
            return redirect('farmer_dashboard')
    else:
        form = VegetableForm(instance=vegetable)
    return render(request, 'marketplace/edit_vegetable.html', {'form': form, 'vegetable': vegetable})

@login_required
def buyer_dashboard(request):
    if not request.user.is_buyer():
        return redirect('home')
        
    orders = Order.objects.filter(buyer=request.user).order_by('-created_at')
    
    if request.method == 'POST' and 'pay_order' in request.POST:
        order_id = request.POST.get('order_id')
        order = get_object_or_404(Order, id=order_id, buyer=request.user)
        order.payment_status = True
        order.order_status = 'completed'
        order.save()
        messages.success(request, f"Payment successful for Order #{order.id}.")
        return redirect('buyer_dashboard')
        
    return render(request, 'marketplace/buyer_dashboard.html', {'orders': orders})
