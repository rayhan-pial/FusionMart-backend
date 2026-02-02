from django.urls import include, path
from rest_framework import routers

from product.views import (
    CategoryViewSet,
    ProductTagViewSet,
    ProductViewSet,
    SubCategoryViewSet,
)

# Initialize the router
router = routers.DefaultRouter()

router.register(r"categories", CategoryViewSet, basename="categories")
router.register(r"subcategories", SubCategoryViewSet, basename="subcategories")
router.register(r"product-tags", ProductTagViewSet, basename="product-tags")
router.register(r"products", ProductViewSet, basename="products")


urlpatterns = [
    path("", include(router.urls)),
]
