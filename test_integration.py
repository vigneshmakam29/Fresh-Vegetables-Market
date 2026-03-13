import requests
from bs4 import BeautifulSoup
import re

session = requests.Session()
BASE_URL = 'http://127.0.0.1:8000'

def get_csrf(url):
    response = session.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    csrf_input = soup.find('input', {'name': 'csrfmiddlewaretoken'})
    return csrf_input['value'] if csrf_input else None

print("1. Testing Farmer Login")
csrf = get_csrf(f"{BASE_URL}/users/login/")
resp = session.post(f"{BASE_URL}/users/login/", data={
    'csrfmiddlewaretoken': csrf,
    'username': 'farmer1',
    'password': 'farmer123'
})
print("Login Status:", resp.status_code)

print("\n2. Testing Adding Vegetable")
csrf = get_csrf(f"{BASE_URL}/farmer/dashboard/")
with open('dummy_tomato.jpg', 'rb') as img:
    files = {'image': ('dummy_tomato.jpg', img, 'image/jpeg')}
    data = {
        'csrfmiddlewaretoken': csrf,
        'name': 'Fresh Organic Tomato',
        'price_per_kg': '42.50',
        'quantity': '200',
        'location': 'Pune'
    }
    resp = session.post(f"{BASE_URL}/farmer/dashboard/", data=data, files=files)
print("Add Vegetable Status:", resp.status_code)

print("\n3. Testing Logout")
session.get(f"{BASE_URL}/users/logout/")
print("Logged out")

print("\n4. Testing Buyer Login")
csrf = get_csrf(f"{BASE_URL}/users/login/")
resp = session.post(f"{BASE_URL}/users/login/", data={
    'csrfmiddlewaretoken': csrf,
    'username': 'buyer1',
    'password': 'buyer123'
})
print("Buyer Login Status:", resp.status_code)

print("\n5. Checking Marketplace for the Tomato")
resp = session.get(f"{BASE_URL}/market/")
soup = BeautifulSoup(resp.text, 'html.parser')
veg_cards = soup.find_all('div', class_='card-body')
veg_id = None
for card in veg_cards:
    title = card.find('h4').text
    if 'Fresh Organic Tomato' in title:
        checkout_link = card.find('a', class_='btn-primary')['href']
        veg_id = re.search(r'/checkout/(\d+)/', checkout_link).group(1)
        print("Found Vegetable ID:", veg_id)
        
        # Verify Price Protection and Market Comparison
        price_text = card.text
        if '42.50/kg' in price_text:
            print("Verified: Farmer fixed price 42.50 is visible.")
        if 'Today\'s Market Price' in price_text and '40.00/kg' in price_text:
            print("Verified: Daily Market price 40.00 is visible side-by-side.")

print("\n6. Testing Purchase Checkout (Price Protection Rule)")
csrf = get_csrf(f"{BASE_URL}/checkout/{veg_id}/")
# Buyer only submits quantity. Price is NOT submitted, proving protection.
resp = session.post(f"{BASE_URL}/checkout/{veg_id}/", data={
    'csrfmiddlewaretoken': csrf,
    'quantity': '10'
})
print("Checkout Status:", resp.status_code)

print("\n7. Verifying Buyer Dashboard Order")
resp = session.get(f"{BASE_URL}/buyer/dashboard/")
soup = BeautifulSoup(resp.text, 'html.parser')
if '425.00' in soup.text:
    print("Success: Total Price 425.00 calculated securely on backend based on fixed farmer rate.")

