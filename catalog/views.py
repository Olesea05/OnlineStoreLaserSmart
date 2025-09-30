from django.shortcuts import render, get_object_or_404
from .models import Category, Product, Collection
from rest_framework.viewsets import ModelViewSet
from catalog.serializers import CategorySerializer, ProductSerializer, CollectionSerializer
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filter_backends = [
        SearchFilter,
        DjangoFilterBackend,
        OrderingFilter,
    ]
    search_fields = ['name']
    filterset_fields = ['parent']
    ordering_fields = [
        'parent',
    ]


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [
        SearchFilter,
        DjangoFilterBackend,
        OrderingFilter,
    ]
    search_fields = ['name', 'description']
    filterset_fields = ['category', 'available', 'price']
    ordering_fields = [
        'category',
        'available',
        'price'
    ]

class CollectionViewSet(ModelViewSet):
    queryset = Collection.objects.all()
    serializer_class = CollectionSerializer
    filter_backends = [
        SearchFilter,
        DjangoFilterBackend,
        OrderingFilter,
    ]
    search_fields = ['name']
    filterset_fields = ['products']
    ordering_fields = [
        'products',
    ]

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