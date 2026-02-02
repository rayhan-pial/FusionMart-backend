from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True


class Category(BaseModel):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)
    image = models.ImageField(upload_to="categories/", null=True, blank=True)

    def __str__(self):
        return self.name


class SubCategory(BaseModel):
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="subcategories"
    )
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140)
    image = models.ImageField(upload_to="subcategories/", null=True, blank=True)

    class Meta:
        unique_together = ("category", "slug")

    def __str__(self):
        return f"{self.category.name} > {self.name}"


class ProductTag(BaseModel):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=60, unique=True)

    def __str__(self):
        return self.name


class Product(BaseModel):
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=280, unique=True)
    description = models.TextField(blank=True)
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="products"
    )
    sub_category = models.ForeignKey(
        SubCategory,
        on_delete=models.PROTECT,
        related_name="products",
        null=True,
        blank=True,
    )
    tags = models.ManyToManyField(ProductTag, blank=True, related_name="products")

    price = models.DecimalField(max_digits=12, decimal_places=2)
    discount_price = models.DecimalField(
        max_digits=12, decimal_places=2, null=True, blank=True
    )

    quantity = models.IntegerField(default=0)  # global stock if no variants
    is_trending = models.BooleanField(default=False)
    is_preorder = models.BooleanField(default=False)

    start_date = models.DateTimeField(
        null=True, blank=True
    )  # when product becomes visible
    end_date = models.DateTimeField(null=True, blank=True)  # optional expiry/sale end

    meta = models.JSONField(default=dict, blank=True)  # SEO meta tags, keywords, etc.

    @property
    def final_price(self):
        """Returns the price after discount if available"""
        if self.discount_price and self.discount_price > 0:
            return self.discount_price
        return self.price

    @property
    def current_price(self):
        return self.discount_price if self.discount_price is not None else self.price

    def __str__(self):
        return self.name


class ProductImage(BaseModel):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="products/")
    alt_text = models.CharField(max_length=255, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.product.name} image #{self.order}"


class Review(BaseModel):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="reviews"
    )
    name = models.CharField(max_length=120)  # customer's display name
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField(blank=True)
    is_approved = models.BooleanField(default=False)  # moderation

    def __str__(self):
        return f"{self.product.name} review by {self.name}"


class Order(BaseModel):
    ORDER_STATUS = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("processing", "Processing"),
        ("shipped", "Shipped"),
        ("delivered", "Delivered"),
        ("cancelled", "Cancelled"),
        ("refunded", "Refunded"),
    ]

    order_number = models.CharField(
        max_length=50, unique=True, blank=True
    )  # will use uudid4
    customer_name = models.CharField(max_length=255)
    customer_phone = models.CharField(max_length=20)

    customer_address = models.TextField()

    city = models.CharField(max_length=120)
    postal_code = models.CharField(max_length=30, blank=True)

    notes = models.TextField(blank=True)

    total_amount = models.DecimalField(
        max_digits=12, decimal_places=2
    )  # total after discount, shipping, coupon
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    status = models.CharField(max_length=20, choices=ORDER_STATUS, default="pending")

    def __str__(self):
        return f"Order #{self.id} by {self.customer_name}"


class OrderItem(BaseModel):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(
        Product, on_delete=models.SET_NULL, null=True
    )  # keep link if product exists

    # snapshot fields (copy at time of order creation)
    product_name = models.CharField(max_length=255)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    unit_discount_price = models.DecimalField(
        max_digits=12, decimal_places=2, null=True, blank=True
    )
    quantity = models.PositiveIntegerField(default=1)
    line_total = models.DecimalField(
        max_digits=12, decimal_places=2
    )  # quantity * final_price  unit price

    def save(self, *args, **kwargs):
        # ensure line_total consistency if not set
        if not self.line_total:
            final_price = (
                self.unit_discount_price
                if self.unit_discount_price is not None
                else self.unit_price
            )
            self.line_total = final_price * self.quantity
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product_name} x{self.quantity} (Order {self.order.id})"
