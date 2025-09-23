from django.shortcuts import render
from catalog.models import Category, Product, Collection

def index(request):
    categories = Category.objects.filter(parent__isnull=True)
    popular = Collection.objects.filter(slug='popular').first()  # или .get(slug='popular')
    super_offer = Collection.objects.filter(slug='super-offers').first()
    context = {
        'categories': categories,
        'popular': popular,
        'super_offer': super_offer
    }
    return render(request, 'home/index.html', context)
