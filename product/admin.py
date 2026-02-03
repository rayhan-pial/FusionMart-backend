from django.contrib import admin

from product.models import (
    Category,
    Order,
    OrderItem,
    Product,
    ProductImage,
    ProductTag,
    Review,
    SubCategory,
)

# Register your models here.


admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(ProductTag)
admin.site.register(Product)
admin.site.register(ProductImage)
admin.site.register(Review)
admin.site.register(Order)
admin.site.register(OrderItem)
