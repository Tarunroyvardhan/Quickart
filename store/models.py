from django.db import models
from django.contrib.auth.models import AbstractUser


# ─── Custom User ───────────────────────────────────────────────
class User(AbstractUser):
    phone         = models.CharField(max_length=20, blank=True)
    address       = models.TextField(blank=True)
    city          = models.CharField(max_length=100, blank=True)
    postal_code   = models.CharField(max_length=20, blank=True)
    profile_photo = models.ImageField(upload_to='profiles/', blank=True, null=True)
    id_document   = models.FileField(upload_to='documents/', blank=True, null=True)

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='store_users',
        blank=True
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='store_users',
        blank=True
    )

    def __str__(self):
        return self.username


# ─── Category ──────────────────────────────────────────────────
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, blank=True, null=True)
    image = models.ImageField(upload_to='category_images/', blank=True, null=True)

    def __str__(self):
        return self.name


# ─── Store ─────────────────────────────────────────────────────
class Store(models.Model):
    name          = models.CharField(max_length=200)
    location      = models.CharField(max_length=300)
    delivery_time = models.CharField(max_length=50, default='15-30 min')

    def __str__(self):
        return self.name


# ─── Product ───────────────────────────────────────────────────
class Product(models.Model):
    name        = models.CharField(max_length=200)
    description = models.TextField()
    price       = models.DecimalField(max_digits=8, decimal_places=2)
    image       = models.ImageField(upload_to='products/', blank=True, null=True)
    stock       = models.PositiveIntegerField(default=0)
    category    = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name='products'
    )
    store       = models.ForeignKey(
        Store, on_delete=models.CASCADE, related_name='products'
    )
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    @property
    def average_rating(self):
        reviews = self.reviews.all()
        if reviews:
            return round(sum(r.rating for r in reviews) / len(reviews), 1)
        return 0


# ─── Product Review ────────────────────────────────────────────
class ProductReview(models.Model):
    product    = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name='reviews'
    )
    user       = models.ForeignKey(
        User, on_delete=models.CASCADE
    )
    rating     = models.PositiveIntegerField(default=5)
    comment    = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username} - {self.product.name}'


# ─── Cart ──────────────────────────────────────────────────────
class Cart(models.Model):
    user        = models.ForeignKey(
        User, on_delete=models.CASCADE, null=True, blank=True
    )
    session_key = models.CharField(max_length=100, blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Cart - {self.user or self.session_key}'

    @property
    def total(self):
        return sum(item.subtotal for item in self.items.all())

    @property
    def item_count(self):
        return sum(item.quantity for item in self.items.all())


# ─── Cart Item ─────────────────────────────────────────────────
class CartItem(models.Model):
    cart     = models.ForeignKey(
        Cart, on_delete=models.CASCADE, related_name='items'
    )
    product  = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f'{self.quantity} x {self.product.name}'

    @property
    def subtotal(self):
        return self.product.price * self.quantity


# ─── Order ─────────────────────────────────────────────────────
class Order(models.Model):
    STATUS_CHOICES = [
        ('pending',   'Pending'),
        ('shipped',   'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    PAYMENT_CHOICES = [
        ('card', 'Credit/Debit Card'),
        ('cash', 'Cash on Delivery'),
    ]

    user           = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='orders'
    )
    status         = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default='pending'
    )
    payment_method = models.CharField(
        max_length=10, choices=PAYMENT_CHOICES, default='cash'
    )
    full_name      = models.CharField(max_length=200)
    phone          = models.CharField(max_length=20)
    address        = models.TextField()
    city           = models.CharField(max_length=100)
    postal_code    = models.CharField(max_length=20)
    address_proof  = models.FileField(
        upload_to='address_proofs/', blank=True, null=True
    )
    total_amount   = models.DecimalField(max_digits=10, decimal_places=2)
    created_at     = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Order #{self.id} - {self.user.username}'


# ─── Order Item ────────────────────────────────────────────────
class OrderItem(models.Model):
    order    = models.ForeignKey(
        Order, on_delete=models.CASCADE, related_name='items'
    )
    product  = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price    = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f'{self.quantity} x {self.product.name}'

    @property
    def subtotal(self):
        return self.price * self.quantity


# ─── Wishlist ──────────────────────────────────────────────────
class Wishlist(models.Model):
    user     = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='wishlist'
    )
    product  = models.ForeignKey(Product, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')

    def __str__(self):
        return f'{self.user.username} - {self.product.name}'


# ─── Contact Message ───────────────────────────────────────────
class ContactMessage(models.Model):
    name       = models.CharField(max_length=200)
    email      = models.EmailField()
    message    = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Message from {self.name}'