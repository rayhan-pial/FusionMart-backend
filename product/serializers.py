from rest_framework.serializers import (
    ImageField,
    ModelSerializer,
    PrimaryKeyRelatedField,
)

from product.models import Category, Product, ProductImage, ProductTag, SubCategory


class CategorySerializer(ModelSerializer):

    class Meta:
        model = Category
        fields = "__all__"


class SubCategorySerializer(ModelSerializer):

    class Meta:
        model = SubCategory
        fields = "__all__"


class ProductTagSerializer(ModelSerializer):

    class Meta:
        model = ProductTag
        fields = "__all__"


class ProductImageSerializer(ModelSerializer):

    class Meta:
        model = ProductImage
        fields = "__all__"


class ProductSerializer(ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    category = CategorySerializer(read_only=True)
    sub_category = SubCategorySerializer(read_only=True)
    tags = ProductTagSerializer(many=True,read_only=True)

    category_id = PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source="category", write_only=True
    )
    sub_category_id = PrimaryKeyRelatedField(
        queryset=SubCategory.objects.all(),
        source="sub_category",
        write_only=True,
        required=False,
        allow_null=True,
    )
    tags_ids = PrimaryKeyRelatedField(
        queryset=ProductTag.objects.all(),
        many=True,
        source="tags",
        write_only=True,
        required=False,
    )



    class Meta:
        model = Product
        fields = "__all__"