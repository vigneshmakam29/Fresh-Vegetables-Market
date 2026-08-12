import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmermarketplace.settings')
django.setup()

from users.models import User
from django.contrib.auth import authenticate

passwords = {
    'admin': 'admin123',
    'farmer1': 'farmer123',
    'buyer1': 'buyer123'
}

for username, pwd in passwords.items():
    u, _ = User.objects.get_or_create(username=username)
    u.set_password(pwd)
    if username == 'admin':
        u.is_superuser = True
        u.is_staff = True
        u.role = 'admin'
    elif username == 'farmer1':
        u.role = 'farmer'
    elif username == 'buyer1':
        u.role = 'buyer'
    u.save()
    
    auth_user = authenticate(username=username, password=pwd)
    print(f"User: {username:<8} | Password: {pwd:<10} | Auth Success: {auth_user is not None}")
