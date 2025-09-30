from rest_framework import serializers
from .models import Category, Product, Collection

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'parent', 'children', 'created_at']


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)  # Вложенный сериализатор для категории
    collections = serializers.StringRelatedField(many=True, read_only=True)  # С какими подборками связан

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'slug', 'description', 'price',
            'available', 'stock', 'image', 'category',
            'collections', 'created_at', 'updated_at'
        ]


class CollectionSerializer(serializers.ModelSerializer):
    products = ProductSerializer(many=True, read_only=True)  # Вложенные продукты

    class Meta:
        model = Collection
        fields = ['id', 'name', 'slug', 'products']