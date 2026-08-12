from django.urls import path
from . import views

urlpatterns = [
    path('', views.daily_prices, name='home'),
    path('about/', views.about, name='about'),
    path('daily-prices/', views.daily_prices, name='daily_prices'),
    path('market/', views.market, name='market'),
    path('checkout/<int:veg_id>/', views.checkout, name='checkout'),
    path('farmer/dashboard/', views.farmer_dashboard, name='farmer_dashboard'),
    path('farmer/edit/<int:veg_id>/', views.edit_vegetable, name='edit_vegetable'),
    path('buyer/dashboard/', views.buyer_dashboard, name='buyer_dashboard'),
]
