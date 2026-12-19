from django.urls import path

from . import views

app_name = "inventory"

urlpatterns = [
    path("", views.item_list, name="list"),
    path("<int:pk>/move/", views.move_stock, name="move"),
]
