# Django E-commerce Shop

An online shop built with Django. The user interface is in Persian.

## Features
- Sign up, log in, edit profile and password
- Categories, product search and sale prices
- Session-based cart, saved for logged-in users
- Checkout and order records (demo only, no real payment)
- Shipping dashboard for the admin

## Tech
Python, Django, SQLite, HTML, CSS, JavaScript

## Run (Windows)
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata products
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000
