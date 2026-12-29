# Task 1 – Simple E-commerce Store

A basic e-commerce website built with HTML, CSS, JavaScript-ready templates, Python and Django.

## Features
- Product listing and product detail pages
- Shopping cart with add and remove
- Checkout and order processing
- Order and order-item database records
- Stock validation and stock reduction after order placement
- User registration, login and logout

## Tech stack
- Python 3.10+
- Django 5.x
- SQLite
- HTML5 and CSS3

## Setup
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations store
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/shop/ .
Admin dashboard: http://127.0.0.1:8000/admin/ .

## Add products
Sign in to the admin dashboard and add Product records with name, description, price, optional image URL and stock quantity.

## Main URLs
- `/shop/` – product listing
- `/shop/product/<id>/` – product details
- `/shop/cart/` – shopping cart
- `/shop/checkout/` – checkout
- `/shop/register/` – customer registration

## Note
Checkout creates a demo order; no real payment gateway is connected. Before deployment, set `DEBUG=False`, use a secure secret key, configure allowed hosts and HTTPS.
