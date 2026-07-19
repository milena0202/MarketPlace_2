from django_filters.rest_framework import FilterSet
from .models import Product, Category

class ProductFilter(FilterSet):
    class Meta:
        model = Product
        fields = {
            'product_name': ['exact'],
            'article_number': ['exact'],
            'is_official': ['exact'],
            'created_date': ['gt', 'lt'],
        }

class CategoryFilter(FilterSet):
    class Meta:
        model = Category
        fields = {
            'category_name': ['exact']
        }