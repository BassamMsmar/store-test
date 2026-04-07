from django.shortcuts import render

from products.models import Product

# Create your views here.

def product_list(request):
    # Logic to retrieve products from the database
    product_list = Product.objects.all()
    
    return render(request, 'products/product_list.html', {'product_list': product_list})
