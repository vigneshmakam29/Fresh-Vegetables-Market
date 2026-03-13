# Farmer Vegetable Marketplace Setup Instructions

## Requirements
- Python 3.8+
- Django 4.0+
- Pillow (for image uploads)

## Setup Steps

1. **Activate your environment** (Optional if using global python):
   If you use venv, activate it first.

2. **Install Requirements**:
   Open a terminal in the `farmermarketplace` folder and run:
   ```bash
   python -m pip install django Pillow
   ```
   *Note: On Windows, you might need to use `python` or `py` or `python3`.*

3. **Database Migrations**:
   Run the following commands to create the database schemas.
   ```bash
   python manage.py makemigrations users
   python manage.py makemigrations marketplace
   python manage.py migrate
   ```

4. **Create a Superuser (Admin)**:
   This admin can update daily market prices and manage all users.
   ```bash
   python manage.py createsuperuser
   ```

5. **Start the Development Server**:
   ```bash
   python manage.py runserver
   ```

6. **Access the platform**:
   - Open your browser and navigate to `http://127.0.0.1:8000/`
   - **Marketplace**: Browse as public or register as `buyer` to purchase.
   - **Farmer flow**: Register as `farmer` and access your dashboard to add vegetables enforcing strict pricing.
   - **Admin Panel**: Visit `http://127.0.0.1:8000/admin/` to set "Daily Market Prices" which will show up to compare against farmer prices.

## Core Feature Validation
- **Price Protection**: The system prevents buyers from editing the price input field. The backend securely calculates checkout only using `vegetable.price_per_kg`.
- **Transparency**: Daily Market Prices are compared side-by-side on the public market catalog enabling fair deals based on current conditions.
