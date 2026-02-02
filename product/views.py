from drf_spectacular.utils import extend_schema
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.permissions import AllowAny
from rest_framework.status import (
    HTTP_200_OK,
    HTTP_201_CREATED,
    HTTP_400_BAD_REQUEST,
    HTTP_401_UNAUTHORIZED,
    HTTP_404_NOT_FOUND,
    HTTP_409_CONFLICT,
)
from rest_framework.viewsets import ModelViewSet

from base.services.serializers import ErrorResponseSerializer
from base.services.viewsets import BaseModelViewSet
from product.models import Category, Product, ProductTag, SubCategory
from product.serializers import (
    CategorySerializer,
    ProductSerializer,
    ProductTagSerializer,
    SubCategorySerializer,
)


class CategoryViewSet(BaseModelViewSet):
    """
    Category API model viewset to handle create, update, delete of
    Categories
    """

    model = Category
    serializer_class = CategorySerializer
    permission_classes = (AllowAny,)
    http_method_names = ["post", "get", "patch", "delete"]
    pagination_class = LimitOffsetPagination

    def get_queryset(self):
        return Category.objects.filter(is_active=True)

    @extend_schema(
        summary="Returns list of categories",
        description=(
            "Retrieve a list of categories"
        ),
        request=None,
        responses={
            HTTP_200_OK: CategorySerializer(many=True),
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def list(self, request, *args, **kwargs):
        """Retrieve a list of categories"""

        return super().list(request, *args, **kwargs)

    @extend_schema(
        summary="Create a new category",
        description="Create a new category with the provided details.",
        request=CategorySerializer,
        responses={
            HTTP_201_CREATED: CategorySerializer,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def create(self, request, *args, **kwargs):
        """Create a new category"""
        response = super().create(request, *args, **kwargs)

        return response

    @extend_schema(
        summary="Update an existing category",
        description="Update an existing category with the provided details.",
        request=CategorySerializer,
        responses={
            HTTP_200_OK: CategorySerializer,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def partial_update(self, request, *args, **kwargs):
        """Update an existing category"""
        response = super().partial_update(request, *args, **kwargs)

        return response

    @extend_schema(
        summary="Delete a category",
        description="Delete a category by its ID.",
        request=None,
        responses={
            HTTP_200_OK: None,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def destroy(self, request, *args, **kwargs):
        """Delete a category"""
        response = super().destroy(request, *args, **kwargs)

        return response


class SubCategoryViewSet(BaseModelViewSet):
    """
    SubCategory API model viewset to handle create, update, delete of
    SubCategories
    """

    model = SubCategory
    serializer_class = SubCategorySerializer
    permission_classes = (AllowAny,)
    http_method_names = ["post", "get", "patch", "delete"]
    pagination_class = LimitOffsetPagination
    queryset = SubCategory.objects.all()

    @extend_schema(
        summary="Returns list of subcategories",
        description=(
            "Retrieve a list of subcategories"
        ),
        request=None,
        responses={
            HTTP_200_OK: SubCategorySerializer(many=True),
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def list(self, request, *args, **kwargs):
        """Retrieve a list of subcategories"""

        return super().list(request, *args, **kwargs)

    @extend_schema(
        summary="Create a new subcategory",
        description="Create a new subcategory with the provided details.",
        request=SubCategorySerializer,
        responses={
            HTTP_201_CREATED: SubCategorySerializer,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def create(self, request, *args, **kwargs):
        """Create a new subcategory"""
        response = super().create(request, *args, **kwargs)

        return response

    @extend_schema(
        summary="Update an existing subcategory",
        description="Update an existing subcategory with the provided details.",
        request=SubCategorySerializer,
        responses={
            HTTP_200_OK: SubCategorySerializer,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def partial_update(self, request, *args, **kwargs):
        """Update an existing subcategory"""
        response = super().partial_update(request, *args, **kwargs)

        return response

    @extend_schema(
        summary="Delete a subcategory",
        description="Delete a subcategory by its ID.",
        request=None,
        responses={
            HTTP_200_OK: None,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def destroy(self, request, *args, **kwargs):
        """Delete a subcategory"""
        response = super().destroy(request, *args, **kwargs)

        return response


class ProductTagViewSet(BaseModelViewSet):
    """
    ProductTag API model viewset to handle create, update, delete of
    ProductTags
    """

    model = ProductTag
    serializer_class = ProductTagSerializer
    permission_classes = (AllowAny,)
    http_method_names = ["post", "get", "patch", "delete"]
    pagination_class = LimitOffsetPagination
    queryset = ProductTag.objects.all()

    @extend_schema(
        summary="Returns list of product tags",
        description=(
            "Retrieve a list of product tags"
        ),
        request=None,
        responses={
            HTTP_200_OK: ProductTagSerializer(many=True),
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def list(self, request, *args, **kwargs):
        """Retrieve a list of product tags"""

        return super().list(request, *args, **kwargs)

    @extend_schema(
        summary="Create a new product tag",
        description="Create a new product tag with the provided details.",
        request=ProductTagSerializer,
        responses={
            HTTP_201_CREATED: ProductTagSerializer,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def create(self, request, *args, **kwargs):
        """Create a new product tag"""
        response = super().create(request, *args, **kwargs)

        return response

    @extend_schema(
        summary="Update an existing product tag",
        description="Update an existing product tag with the provided details.",
        request=ProductTagSerializer,
        responses={
            HTTP_200_OK: ProductTagSerializer,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def partial_update(self, request, *args, **kwargs):
        """Update an existing product tag"""
        response = super().partial_update(request, *args, **kwargs)

        return response

    @extend_schema(
        summary="Delete a product tag",
        description="Delete a product tag by its ID.",
        request=None,
        responses={
            HTTP_200_OK: None,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def destroy(self, request, *args, **kwargs):
        """Delete a product tag"""
        response = super().destroy(request, *args, **kwargs)

        return response


class ProductViewSet(ModelViewSet):
    """
    Product API model viewset to handle create, update, delete of
    Products
    """

    model = Product
    serializer_class = ProductSerializer
    permission_classes = (AllowAny,)
    http_method_names = ["post", "get", "patch", "delete"]
    pagination_class = LimitOffsetPagination
    queryset = Product.objects.select_related("category", "sub_category").prefetch_related("tags", "images")

    @extend_schema(
        summary="Returns list of products",
        description=(
            "Retrieve a list of products"
        ),
        request=None,
        responses={
            HTTP_200_OK: ProductSerializer(many=True),
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def list(self, request, *args, **kwargs):
        """Retrieve a list of products"""

        return super().list(request, *args, **kwargs)

    @extend_schema(
        summary="Create a new product",
        description="Create a new product with the provided details.",
        request=ProductSerializer,
        responses={
            HTTP_201_CREATED: ProductSerializer,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def create(self, request, *args, **kwargs):
        """Create a new product"""
        response = super().create(request, *args, **kwargs)

        return response

    @extend_schema(
        summary="Update an existing product",
        description="Update an existing product with the provided details.",
        request=ProductSerializer,
        responses={
            HTTP_200_OK: ProductSerializer,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def partial_update(self, request, *args, **kwargs):
        """Update an existing product"""
        response = super().partial_update(request, *args, **kwargs)

        return response

    @extend_schema(
        summary="Delete a product",
        description="Delete a product by its ID.",
        request=None,
        responses={
            HTTP_200_OK: None,
            HTTP_400_BAD_REQUEST: ErrorResponseSerializer,
            HTTP_404_NOT_FOUND: ErrorResponseSerializer,
            HTTP_401_UNAUTHORIZED: ErrorResponseSerializer,
            HTTP_409_CONFLICT: ErrorResponseSerializer,
        },
    )
    def destroy(self, request, *args, **kwargs):
        """Delete a product"""
        response = super().destroy(request, *args, **kwargs)

        return response