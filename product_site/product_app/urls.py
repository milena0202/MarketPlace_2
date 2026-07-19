from django.urls import path, include
from .views import CategoryViewSet, ProductViewSet, ProductImageViewSet
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'category', CategoryViewSet, basename='category')
router.register(r'product', ProductViewSet, basename='product')
router.register(r'product_image', ProductImageViewSet, basename='product_image')


urlpatterns = [
    path('', include(router.urls)),
]