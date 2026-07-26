from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views
from .views import ProductListView, ProductDetailView

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Products
    path('products/', ProductListView.as_view(), name='product_list'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),

    # Auth
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    # Password Reset — Django built-in views
    path('forgot-password/',
         auth_views.PasswordResetView.as_view(
             template_name='store/forgot_password.html',
             email_template_name='store/password_reset_email.html',
             subject_template_name='store/password_reset_subject.txt',
             success_url='/forgot-password/done/'
         ),
         name='forgot_password'),

    path('forgot-password/done/',
         auth_views.PasswordResetDoneView.as_view(
             template_name='store/password_reset_done.html'
         ),
         name='password_reset_done'),

    path('reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(
             template_name='store/password_reset_confirm.html',
             success_url='/reset/done/'
         ),
         name='password_reset_confirm'),

    path('reset/done/',
         auth_views.PasswordResetCompleteView.as_view(
             template_name='store/password_reset_complete.html'
         ),
         name='password_reset_complete'),

    # Profile
    path('profile/', views.profile, name='profile'),

    # Cart
    path('cart/', views.cart, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/update/<int:item_id>/', views.update_cart, name='update_cart'),

    # Orders
    path('checkout/', views.checkout, name='checkout'),
    path('order-confirmation/<int:order_id>/', views.order_confirmation, name='order_confirmation'),
    path('orders/', views.order_history, name='order_history'),
    path('card-details/', views.card_details, name='card_details'),


    # Wishlist
    path('wishlist/', views.wishlist, name='wishlist'),
    path('wishlist/toggle/<int:product_id>/', views.toggle_wishlist, name='toggle_wishlist'),

    # User History
    path('history/', views.user_history, name='user_history'),

    # Extra pages
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]