from django.urls import path
from .views import product_list

urlpatterns = [
    # Define your URL patterns here
    path('list/', product_list, name='product_list'),
]

