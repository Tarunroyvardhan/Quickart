from django.contrib import admin

# Register your models here.
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import (
    User, Category, Store, Product, ProductReview,
    Cart, CartItem, Order, OrderItem, Wishlist, ContactMessage
)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Extra Info', {
            'fields': ('phone', 'address', 'city', 'postal_code', 'profile_photo', 'id_document')
        }),
    )

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display  = ('name', 'category', 'price', 'stock', 'store')
    list_filter   = ('category', 'store')
    search_fields = ('name', 'description')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display  = ('id', 'user', 'status', 'total_amount', 'created_at')
    list_filter   = ('status',)
    search_fields = ('user__username',)

admin.site.register(Category)
admin.site.register(Store)
admin.site.register(ProductReview)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(OrderItem)
admin.site.register(Wishlist)
admin.site.register(ContactMessage)