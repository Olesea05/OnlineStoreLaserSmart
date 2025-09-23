from django.shortcuts import render, get_object_or_404
from .models import Category, Product

def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = category.products.filter(available=True)  # только доступные
    context = {
        'category': category,
        'products': products
    }
    return render(request, 'catalog/category_detail.html', context)

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'catalog/product_detail.html', {'product': product})