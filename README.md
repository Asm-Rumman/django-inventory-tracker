# Django Inventory Tracker

Django inventory tracker with stock in/out movements and low-stock alerts.

## Features
- Items with SKU, quantity and a reorder level
- Stock in and stock out movements saved as a history
- Stock can never go negative: an out movement larger than the stock is rejected
- Low-stock rows highlighted, plus a "low stock only" filter

## How to use
These are the app files. Drop them into a Django project (tested with Django 6.1 on Python 3.13):

~~~
django-admin startproject mysite && cd mysite
python manage.py startapp inventory
# copy models.py, views.py, urls.py, admin.py and the templates/ folder from this repo into inventory/
~~~

In mysite/settings.py add "inventory" to INSTALLED_APPS. In mysite/urls.py add:

~~~
path("inventory/", include("inventory.urls")),
~~~

~~~
python manage.py makemigrations inventory
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
~~~

Open http://127.0.0.1:8000/inventory/ and add data in the admin at http://127.0.0.1:8000/admin/.
